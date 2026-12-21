"""GitHub: policy files, contributor health and open issues in one GraphQL call."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple

from .. import curated
from ..github import Client, GitHubError, blob_to_raw, fetch_page
from ..issues import MAINTAINERS, is_bot, new_issue
from ..policy import classify, html_to_text, is_policy_file, policy_links

EXTERNAL = {"CONTRIBUTOR", "FIRST_TIME_CONTRIBUTOR", "FIRST_TIMER", "NONE"}

TREE = "... on Tree { entries { name type path } }"

ISSUE_FIELDS = """
fragment issueFields on Issue {
  number title url createdAt updatedAt locked body authorAssociation
  author { __typename login }
  %(issue_type)s
  labels(first: 20) { nodes { name } }
  assignees(first: 5) { totalCount }
  comments(last: 15) {
    totalCount
    nodes { authorAssociation createdAt body author { __typename login } }
  }
  closedByPullRequestsReferences(first: 5, includeClosedPrs: true) {
    nodes { __typename number url state isDraft author { login } repository { nameWithOwner } }
  }
  timelineItems(last: 25, itemTypes: [CROSS_REFERENCED_EVENT, CONNECTED_EVENT, REFERENCED_EVENT]) {
    nodes {
      __typename
      ... on ReferencedEvent {
        isCrossRepository
        commit { abbreviatedOid url committedDate }
      }
      ... on CrossReferencedEvent {
        source { __typename ... on PullRequest { number url state isDraft author { login } repository { nameWithOwner } } }
      }
      ... on ConnectedEvent {
        subject { __typename ... on PullRequest { number url state isDraft author { login } repository { nameWithOwner } } }
      }
    }
  }
}
"""

REPO_QUERY = """
query($owner: String!, $name: String!, $issues: Int!, $prs: String!) {
  rateLimit { cost remaining resetAt }
  repository(owner: $owner, name: $name) {
    nameWithOwner url description stargazerCount isArchived pushedAt hasIssuesEnabled
    primaryLanguage { name }
    defaultBranchRef { name }
    root: object(expression: "HEAD:") { %(tree)s }
    dotgithub: object(expression: "HEAD:.github") { %(tree)s }
    docs: object(expression: "HEAD:docs") { %(tree)s }
    templates: object(expression: "HEAD:.github/PULL_REQUEST_TEMPLATE") { %(tree)s }
    templates2: object(expression: "HEAD:.github/pull_request_template") { %(tree)s }
    issues(first: $issues, states: OPEN, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes { ...issueFields }
    }
  }
  community: repository(owner: $owner, name: ".github") {
    root: object(expression: "HEAD:") { %(tree)s }
    dotgithub: object(expression: "HEAD:.github") { %(tree)s }
    docs: object(expression: "HEAD:docs") { %(tree)s }
  }
  prs: search(query: $prs, type: ISSUE, first: 100) {
    issueCount
    nodes { ... on PullRequest { authorAssociation author { __typename login } } }
  }
}
"""

POLICY_QUERY = """
query($owner: String!, $name: String!) {
  rateLimit { cost remaining resetAt }
  repository(owner: $owner, name: $name) {
    nameWithOwner
    defaultBranchRef { name }
    root: object(expression: "HEAD:") { %(tree)s }
    dotgithub: object(expression: "HEAD:.github") { %(tree)s }
    docs: object(expression: "HEAD:docs") { %(tree)s }
    templates: object(expression: "HEAD:.github/PULL_REQUEST_TEMPLATE") { %(tree)s }
    templates2: object(expression: "HEAD:.github/pull_request_template") { %(tree)s }
  }
  community: repository(owner: $owner, name: ".github") {
    root: object(expression: "HEAD:") { %(tree)s }
    dotgithub: object(expression: "HEAD:.github") { %(tree)s }
    docs: object(expression: "HEAD:docs") { %(tree)s }
  }
}
""" % {"tree": TREE}

SEARCH_QUERY = """
query($q: String!, $n: Int!) {
  rateLimit { cost remaining resetAt }
  search(query: $q, type: REPOSITORY, first: $n) {
    nodes { ... on Repository { nameWithOwner isArchived hasIssuesEnabled } }
  }
}
"""


def build_repo_query(issue_type: bool = True) -> str:
    fields = ISSUE_FIELDS % {"issue_type": "issueType { name }" if issue_type else ""}
    return REPO_QUERY % {"tree": TREE} + fields


def search_repos(client: Client, query: str, limit: int = 20) -> List[str]:
    data, errors = client.graphql(SEARCH_QUERY, {"q": query, "n": max(1, min(limit, 100))})
    if errors and not data.get("search"):
        raise GitHubError(errors[0].get("message", "search failed"))
    names = []
    for node in (data.get("search") or {}).get("nodes") or []:
        if node and not node.get("isArchived") and node.get("hasIssuesEnabled", True):
            names.append(node["nameWithOwner"])
    return names


def _entries(tree: Optional[dict]) -> List[dict]:
    return [e for e in ((tree or {}).get("entries") or []) if e and e.get("type") == "blob"]


def _pick_files(repo_node: dict, community: Optional[dict]) -> Dict[str, List[str]]:
    """Choose which policy files to read in the repo and in the owner's .github repo."""
    own: List[str] = []
    for key in ("root", "dotgithub", "docs"):
        for entry in _entries(repo_node.get(key)):
            if is_policy_file(entry["name"]):
                own.append(entry["path"])
    for key in ("templates", "templates2"):
        for entry in _entries(repo_node.get(key)):
            if entry["name"].lower().endswith((".md", ".markdown", ".txt")):
                own.append(entry["path"])

    def has(kind: str, paths: List[str]) -> bool:
        return any(kind in p.lower() for p in paths)

    shared: List[str] = []
    if community:
        for key in ("root", "dotgithub", "docs"):
            for entry in _entries(community.get(key)):
                low = entry["name"].lower()
                if not is_policy_file(entry["name"]):
                    continue
                if "contributing" in low and has("contributing", own):
                    continue
                if "pull_request_template" in low and has("pull_request_template", own):
                    continue
                if low.startswith(("agents", "claude", "gemini", "copilot", ".")):
                    continue  # agent files only count for the repo that has them
                shared.append(entry["path"])
    return {"own": sorted(set(own))[:14], "shared": sorted(set(shared))[:6]}


def _read_files(client: Client, owner: str, name: str, picked: Dict[str, List[str]]) -> Dict[str, Optional[str]]:
    parts = []
    aliases: Dict[str, str] = {}
    if picked["own"]:
        fields = []
        for i, path in enumerate(picked["own"]):
            alias = f"f{i}"
            aliases[alias] = path
            fields.append(f"{alias}: object(expression: {json.dumps('HEAD:' + path)}) {{ ... on Blob {{ text isBinary byteSize }} }}")
        parts.append(f"repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{ {' '.join(fields)} }}")
    if picked["shared"]:
        fields = []
        for i, path in enumerate(picked["shared"]):
            alias = f"s{i}"
            aliases[alias] = path
            fields.append(f"{alias}: object(expression: {json.dumps('HEAD:' + path)}) {{ ... on Blob {{ text isBinary byteSize }} }}")
        parts.append(f"community: repository(owner: {json.dumps(owner)}, name: \".github\") {{ {' '.join(fields)} }}")
    if not parts:
        return {}
    data, _ = client.graphql("query { rateLimit { cost remaining resetAt } " + " ".join(parts) + " }")
    texts: Dict[str, Optional[str]] = {}
    for section, prefix in (("repository", "f"), ("community", "s")):
        node = data.get(section) or {}
        for alias, blob in node.items():
            if not alias.startswith(prefix) or alias not in aliases:
                continue
            if blob and not blob.get("isBinary") and (blob.get("byteSize") or 0) < 400_000:
                key = aliases[alias] if prefix == "f" else f"{owner}/.github/{aliases[alias]}"
                texts[key] = blob.get("text")
    return texts


def _follow_links(texts: Dict[str, Optional[str]], repo: str) -> Dict[str, str]:
    """Read contribution guides that live outside the repo, like a project website."""
    pages: Dict[str, str] = {}
    for path, text in list(texts.items()):
        if "contributing" not in path.lower() or not text:
            continue
        for url in policy_links(text):
            if len(pages) >= 2:
                return pages
            if url in pages or f"github.com/{repo}/".lower() in url.lower() and "contributing" in url.lower():
                continue
            raw = blob_to_raw(url)
            page = fetch_page(raw)
            if not page:
                continue
            if "<html" in page[:2000].lower() or "<body" in page.lower():
                page = html_to_text(page)
            pages[url] = page
    return pages


def _labels(issue: dict) -> List[str]:
    return [n["name"] for n in (issue.get("labels") or {}).get("nodes") or [] if n and n.get("name")]


def _linked_prs(issue: dict, repo: str) -> List[dict]:
    """Pull requests linked to the issue: the Development box and cross references."""
    prs: Dict[str, dict] = {}

    def add(pr: Optional[dict], how: str) -> None:
        if not pr or pr.get("__typename", "PullRequest") != "PullRequest" or not pr.get("url"):
            return
        other = ((pr.get("repository") or {}).get("nameWithOwner") or repo).lower()
        prs.setdefault(
            pr["url"],
            {
                "number": pr.get("number"),
                "url": pr["url"],
                "state": pr.get("state"),
                "draft": bool(pr.get("isDraft")),
                "author": (pr.get("author") or {}).get("login"),
                "same_repo": other == repo.lower(),
                "how": how,
            },
        )

    for pr in (issue.get("closedByPullRequestsReferences") or {}).get("nodes") or []:
        add(pr, "linked")
    for event in (issue.get("timelineItems") or {}).get("nodes") or []:
        if not event:
            continue
        if event.get("__typename") == "CrossReferencedEvent":
            add(event.get("source"), "mentioned")
        elif event.get("__typename") == "ConnectedEvent":
            add(event.get("subject"), "linked")
    return list(prs.values())


def _commits(issue: dict) -> List[dict]:
    """Commits in this repository whose message mentions the issue, on any branch."""
    commits: Dict[str, dict] = {}
    for event in (issue.get("timelineItems") or {}).get("nodes") or []:
        if not event or event.get("__typename") != "ReferencedEvent" or event.get("isCrossRepository"):
            continue
        commit = event.get("commit") or {}
        if commit.get("url"):
            commits.setdefault(commit["url"], {"sha": commit.get("abbreviatedOid"), "url": commit["url"],
                                               "date": commit.get("committedDate")})
    return list(commits.values())


def to_issue(node: dict, repo: str) -> dict:
    """Turn a GraphQL issue node into the shared issue shape."""
    issue_type = ((node.get("issueType") or {}).get("name") or "").lower()
    kind = "bug" if issue_type == "bug" else "feature" if issue_type in ("feature", "enhancement") else None
    comments = []
    for c in (node.get("comments") or {}).get("nodes") or []:
        if not c:
            continue
        comments.append(
            {
                "by": (c.get("author") or {}).get("login"),
                "maintainer": c.get("authorAssociation") in MAINTAINERS,
                "bot": is_bot(c.get("author")),
                "created": c.get("createdAt"),
                "body": c.get("body") or "",
            }
        )
    prs = []
    for pr in _linked_prs(node, repo):
        pr["what"] = "PR"
        prs.append(pr)
    return new_issue(
        number=node.get("number"),
        title=node.get("title") or "",
        url=node.get("url") or "",
        created=node.get("createdAt") or "",
        updated=node.get("updatedAt") or "",
        locked=bool(node.get("locked")),
        body=node.get("body") or "",
        labels=_labels(node),
        kind=kind,
        kind_note="issue type is Bug" if kind == "bug" else None,
        assigned=bool((node.get("assignees") or {}).get("totalCount")),
        comment_count=(node.get("comments") or {}).get("totalCount", len(comments)),
        comments=comments,
        prs=prs,
        commits=_commits(node),
    )


def _policy(client: Client, repo: str, branch: str, node: dict, community: Optional[dict], follow_links: bool) -> dict:
    """Read the policy files a repository has and classify what they say about AI."""
    owner, _, name = repo.partition("/")
    picked = _pick_files(node, community)
    try:
        texts = _read_files(client, owner, name, picked)
    except GitHubError:
        texts = {}
    urls = {}
    for path in texts:
        if path.startswith(f"{owner}/.github/"):
            urls[path] = f"https://github.com/{owner}/.github/blob/HEAD/{path.split('/.github/', 1)[1]}"
        else:
            urls[path] = f"https://github.com/{repo}/blob/{branch}/{path}"
    for path in picked["own"]:
        texts.setdefault(path, "")
        urls.setdefault(path, f"https://github.com/{repo}/blob/{branch}/{path}")
    if follow_links:
        for url, page in _follow_links(texts, repo).items():
            texts[url] = page
            urls[url] = url
    return classify({k: v or "" for k, v in texts.items()}, urls, curated.find("github", "github.com", repo)).to_dict()


def repo_policy(client: Client, repo: str, follow_links: bool = True) -> dict:
    """The AI policy of one GitHub repository, without reading its issues."""
    owner, _, name = repo.partition("/")
    data, errors = client.graphql(POLICY_QUERY, {"owner": owner, "name": name})
    node = data.get("repository")
    if not node:
        message = next((e.get("message") for e in errors if (e.get("path") or [""])[0] == "repository"), None)
        raise GitHubError(message or "repository not found")
    branch = (node.get("defaultBranchRef") or {}).get("name") or "HEAD"
    return _policy(client, node.get("nameWithOwner") or repo, branch, node, data.get("community"), follow_links)


def fetch(client: Client, repo: str, options: dict) -> Tuple[dict, List[dict], int]:
    """Return (record, issues in the shared shape, open issue count)."""
    owner, _, name = repo.partition("/")
    now = options.get("now") or datetime.now(timezone.utc)
    since = (now - timedelta(days=90)).strftime("%Y-%m-%d")
    variables = {
        "owner": owner,
        "name": name,
        "issues": options.get("max_issues", 40),
        "prs": f"repo:{repo} is:pr is:merged merged:>={since} sort:created-desc",
    }
    record: dict = {"source": "github", "host": "github.com", "repo": repo, "url": f"https://github.com/{repo}", "error": None}

    data, errors, issue_type = None, [], True
    for attempt in range(3):
        try:
            data, errors = client.graphql(build_repo_query(issue_type), variables)
        except GitHubError as error:
            if attempt == 2:
                record["error"] = str(error)
                return record, [], 0
            variables["issues"] = max(10, variables["issues"] // 2)
            continue
        problems = [e for e in errors if (e.get("path") or [""])[0] != "community"]
        if any("issueType" in (e.get("message") or "") for e in problems):
            issue_type = False
            continue
        if any(e.get("type") in ("RESOURCE_LIMITS_EXCEEDED", "TIMEOUT") for e in problems) and attempt < 2:
            variables["issues"] = max(10, variables["issues"] // 2)
            continue
        break

    node = (data or {}).get("repository")
    if not node:
        message = next((e.get("message") for e in errors if (e.get("path") or [""])[0] == "repository"), None)
        record["error"] = message or "repository not found"
        return record, [], 0

    branch = (node.get("defaultBranchRef") or {}).get("name") or "HEAD"
    record.update(
        {
            "repo": node["nameWithOwner"],
            "url": node["url"],
            "description": node.get("description") or "",
            "stars": node.get("stargazerCount", 0),
            "language": (node.get("primaryLanguage") or {}).get("name"),
            "archived": bool(node.get("isArchived")),
            "pushed": (node.get("pushedAt") or "")[:10],
        }
    )
    repo = node["nameWithOwner"]

    # contributor health
    prs = (data or {}).get("prs") or {}
    nodes = [n for n in prs.get("nodes") or [] if n]
    outside = [n for n in nodes if n.get("authorAssociation") in EXTERNAL and not is_bot(n.get("author"))]
    record["health"] = {
        "what": "PRs",
        "merged_prs_90d": prs.get("issueCount", 0),
        "outside_prs_90d": len(outside),
        "outside_authors": len({(n.get("author") or {}).get("login") for n in outside}),
        "sampled": len(nodes),
    }

    record["policy"] = _policy(client, repo, branch, node, (data or {}).get("community"), options.get("follow_links", True))

    issues = node.get("issues") or {}
    items = [to_issue(n, repo) for n in issues.get("nodes") or [] if n]
    return record, items, issues.get("totalCount", 0)
