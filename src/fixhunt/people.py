"""Find projects through people: the contributors of one project and where else their pull requests get merged."""

from __future__ import annotations

import re
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

from .github import Client, GitHubError

LOGIN = re.compile(r"^@?([A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38})$")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

MERGED_PRS_QUERY = """
query($q: String!, $n: Int!) {
  rateLimit { cost remaining resetAt }
  search(query: $q, type: ISSUE, first: $n) {
    nodes {
      ... on PullRequest {
        repository { nameWithOwner stargazerCount isArchived isFork isPrivate hasIssuesEnabled owner { login } }
      }
    }
  }
}
"""


def is_seed(value: str) -> bool:
    """A seed is OWNER/NAME (a repository) or @login (a person)."""
    return bool(REPO.match(value)) or (value.startswith("@") and bool(LOGIN.match(value)))


def is_bot(user: dict) -> bool:
    login = (user.get("login") or "").lower()
    return user.get("type") == "Bot" or login.endswith("[bot]")


def contributors(client: Client, repo: str, people: int) -> List[str]:
    """The top contributors of a repository by commits, without bots."""
    found = []
    for user in client.rest(f"/repos/{repo}/contributors?per_page=100") or []:
        if user.get("type") == "User" and not is_bot(user):
            found.append(user["login"])
        if len(found) >= people:
            break
    return found


def merged_repos(client: Client, login: str, since: str, per_person: int = 50) -> List[dict]:
    """Repositories of other people where this person had a pull request merged since the date."""
    query = f"is:pr is:merged author:{login} -user:{login} merged:>={since} archived:false"
    data, errors = client.graphql(MERGED_PRS_QUERY, {"q": query, "n": per_person})
    if errors and not data.get("search"):
        raise GitHubError(errors[0].get("message", "search failed"))
    repos: Dict[str, dict] = {}
    for node in (data.get("search") or {}).get("nodes") or []:
        repo = (node or {}).get("repository")
        if repo and repo.get("nameWithOwner"):
            repos.setdefault(repo["nameWithOwner"], repo)
    return list(repos.values())


def usable(repo: dict, min_stars: int) -> bool:
    """Public, active projects with an issue tracker. Private ones never go into a report."""
    return (
        not repo.get("isPrivate", True)
        and not repo.get("isArchived")
        and not repo.get("isFork")
        and repo.get("hasIssuesEnabled", True)
        and (repo.get("stargazerCount") or 0) >= min_stars
    )


def find_through_people(
    client: Client,
    seeds: Iterable[str],
    people: int = 10,
    limit: int = 20,
    min_stars: int = 50,
    days: int = 365,
    now: Optional[datetime] = None,
    progress: Optional[Callable[[str], None]] = None,
) -> Tuple[List[str], Dict[str, List[str]]]:
    """Projects where the contributors of the seeds also get pull requests merged.

    A seed is OWNER/NAME, or @login to start from the projects that person contributed to.
    Projects are ranked by how many different people lead to them, then by stars.
    Returns the project names and, for each one, the people who lead to it.
    """
    since = ((now or datetime.now(timezone.utc)) - timedelta(days=days)).strftime("%Y-%m-%d")
    say = progress or (lambda _message: None)

    start_people: Set[str] = set()
    repos: List[str] = []
    for seed in seeds:
        match = LOGIN.match(seed) if seed.startswith("@") else None
        if match:
            login = match.group(1)
            start_people.add(login.lower())
            say(f"projects {login} contributed to")
            repos += [r["nameWithOwner"] for r in merged_repos(client, login, since) if not r.get("isPrivate", True)]
        else:
            repos.append(seed)
    repos = list(dict.fromkeys(repos))

    followed: Dict[str, str] = {}
    for repo in repos:
        say(f"contributors of {repo}")
        try:
            logins = contributors(client, repo, people)
        except GitHubError:
            continue
        for login in logins:
            if login.lower() not in start_people:
                followed.setdefault(login.lower(), login)

    skip = {r.lower() for r in repos}
    via: Dict[str, Set[str]] = defaultdict(set)
    stars: Dict[str, int] = {}
    for login in followed.values():
        say(f"pull requests of {login}")
        try:
            found = merged_repos(client, login, since)
        except GitHubError:
            continue
        for repo in found:
            name = repo["nameWithOwner"]
            if name.lower() in skip or repo.get("owner", {}).get("login", "").lower() in start_people:
                continue
            if usable(repo, min_stars):
                via[name].add(login)
                stars[name] = repo.get("stargazerCount") or 0

    ranked = sorted(via, key=lambda name: (-len(via[name]), -stars[name], name.lower()))[: max(1, limit)]
    return ranked, {name: sorted(via[name], key=str.lower) for name in ranked}
