"""Gitea and Forgejo: codeberg.org and other instances."""

from __future__ import annotations

import re
import urllib.parse
from typing import Dict, List, Tuple

from ..http import Http
from ..issues import new_issue, parse_time
from .common import read_policy, record, since

DETAILS = 15
REF = re.compile(r"(?<![\w/])#(\d+)\b")


def to_issue(raw: dict) -> dict:
    return new_issue(
        number=raw.get("number"),
        title=raw.get("title") or "",
        url=raw.get("html_url") or "",
        created=raw.get("created_at") or "",
        updated=raw.get("updated_at") or "",
        locked=bool(raw.get("is_locked")),
        body=raw.get("body") or "",
        labels=[l.get("name") for l in raw.get("labels") or [] if l and l.get("name")],
        assigned=bool(raw.get("assignees") or raw.get("assignee")),
        comment_count=raw.get("comments") or 0,
    )


def from_timeline(events: List[dict], repo: str) -> Tuple[List[dict], List[dict]]:
    """Comments and pull request references from an issue timeline."""
    comments, prs = [], []
    seen = set()
    for event in events or []:
        if not event:
            continue
        kind = event.get("type")
        if kind == "comment":
            login = ((event.get("user") or {}).get("login") or "").lower()
            comments.append(
                {"by": None, "maintainer": False, "bot": login.endswith("bot"), "created": event.get("created_at"), "body": event.get("body") or ""}
            )
        elif kind in ("pull_ref", "issue_ref", "comment_ref"):
            ref = event.get("ref_issue") or {}
            pull = ref.get("pull_request")
            if not pull or not pull.get("html_url") or pull["html_url"] in seen:
                continue
            seen.add(pull["html_url"])
            state = "MERGED" if pull.get("merged") else "OPEN" if ref.get("state") == "open" else "CLOSED"
            other = ((ref.get("repository") or {}).get("full_name") or repo).lower()
            prs.append(
                {
                    "number": ref.get("number"),
                    "url": pull["html_url"],
                    "state": state,
                    "draft": bool(pull.get("draft")),
                    "same_repo": other == repo.lower(),
                    "what": "PR",
                }
            )
    return comments, prs


def open_pull_refs(pulls: List[dict]) -> Dict[int, List[dict]]:
    """Map issue numbers to the open pull requests that mention them."""
    found: Dict[int, List[dict]] = {}
    for pull in pulls or []:
        if not pull or pull.get("state") != "open":
            continue
        text = f"{pull.get('title') or ''}\n{pull.get('body') or ''}"
        for number in {int(n) for n in REF.findall(text)}:
            found.setdefault(number, []).append(
                {"number": pull.get("number"), "url": pull.get("html_url"), "state": "OPEN", "draft": bool(pull.get("draft")), "same_repo": True, "what": "PR"}
            )
    return found


def health(closed: List[dict], after: str) -> dict:
    start = parse_time(after)
    merged = [p for p in closed or [] if p and p.get("merged_at") and parse_time(p["merged_at"]) >= start]
    authors = {(p.get("user") or {}).get("id") for p in merged}
    return {"what": "PRs", "merged_prs_90d": len(merged), "outside_prs_90d": None, "authors": len(authors), "sampled": len(closed or [])}


def fetch(http: Http, target: dict, options: dict) -> Tuple[dict, List[dict], int]:
    host = target["host"]
    project = target["project"]
    owner, _, name = project.partition("/")
    api = f"https://{host}/api/v1/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(name)}"
    info = http.json(api)
    if not info:
        return record("gitea", host, project, f"https://{host}/{project}", error="repository not found"), [], 0
    full = info.get("full_name") or project
    rec = record(
        "gitea",
        host,
        full,
        info.get("html_url") or f"https://{host}/{project}",
        description=(info.get("description") or "").strip(),
        stars=info.get("stars_count"),
        language=info.get("language") or None,
        archived=bool(info.get("archived")),
        pushed=(info.get("updated_at") or "")[:10],
    )
    if info.get("has_issues") is False:
        rec["error"] = "issues are turned off or kept on another tracker"
        return rec, [], 0

    limit = max(1, min(50, options.get("max_issues", 40)))
    params = {"state": "open", "type": "issues", "limit": limit, "since": since(options)}
    if target.get("labels"):
        params["labels"] = ",".join(target["labels"])
    raw: List[dict] = []
    for page in (1, 2):
        batch = http.json(api + "/issues", dict(params, page=page)) or []
        raw.extend(r for r in batch if r and not r.get("pull_request"))
        if len(batch) < limit or len(raw) >= options.get("max_issues", 40):
            break
    raw.sort(key=lambda r: r.get("updated_at") or "", reverse=True)
    items = [to_issue(r) for r in raw[: options.get("max_issues", 40)]]

    pulls = http.json(api + "/pulls", {"state": "open", "limit": 50}) or []
    refs = open_pull_refs(pulls)
    for item in items:
        item["prs"] = list(refs.get(item["number"], []))
    for item in items[:DETAILS]:
        if not item["comment_count"]:
            continue
        events = http.json(f"{api}/issues/{item['number']}/timeline", {"limit": 50}) or []
        comments, prs = from_timeline(events, full)
        item["comments"] = comments
        known = {p["url"] for p in item["prs"]}
        item["prs"].extend(p for p in prs if p["url"] not in known)

    after = since(options, 90)
    closed = http.json(api + "/pulls", {"state": "closed", "sort": "recentupdate", "limit": 50}) or []
    rec["health"] = health(closed, after)

    branch = info.get("default_branch") or "main"

    def list_dir(path: str):
        url = api + "/contents" + (f"/{urllib.parse.quote(path)}" if path else "")
        entries = http.json(url, {"ref": branch}) or []
        if isinstance(entries, dict):
            entries = [entries]
        return [(e["name"], e["path"], e.get("type") == "file") for e in entries if isinstance(e, dict) and e.get("name")]

    def read_file(path: str):
        return http.get(f"{api}/raw/{urllib.parse.quote(path)}", {"ref": branch}, accept="*/*")

    def file_url(path: str) -> str:
        return f"{rec['url']}/src/branch/{branch}/{path}"

    if not info.get("empty"):
        rec["policy"] = read_policy(list_dir, read_file, file_url, "gitea", host, full, options.get("follow_links", True))
    return rec, items, info.get("open_issues_count") or len(items)
