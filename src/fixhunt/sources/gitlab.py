"""GitLab: gitlab.com and self hosted instances such as gitlab.gnome.org."""

from __future__ import annotations

import re
import urllib.parse
from typing import List, Tuple

from ..http import Http
from ..issues import new_issue
from .common import read_policy, record, since

BOT = re.compile(r"bot$|\[bot\]|-bot\b|^gitlab-", re.I)
STATES = {"opened": "OPEN", "merged": "MERGED", "closed": "CLOSED", "locked": "CLOSED"}
DETAILS = 15  # issues per project whose comments and merge requests are read


def to_issue(raw: dict) -> dict:
    return new_issue(
        number=raw.get("iid"),
        title=raw.get("title") or "",
        url=raw.get("web_url") or "",
        created=raw.get("created_at") or "",
        updated=raw.get("updated_at") or "",
        locked=bool(raw.get("discussion_locked")),
        body=raw.get("description") or "",
        labels=[str(l) for l in raw.get("labels") or []],
        assigned=bool(raw.get("assignees") or raw.get("assignee")),
        comment_count=raw.get("user_notes_count") or 0,
    )


def to_comments(notes: List[dict]) -> List[dict]:
    comments = []
    for note in notes or []:
        if not note or note.get("system"):
            continue
        author = (note.get("author") or {}).get("username") or ""
        comments.append(
            {"by": None, "maintainer": False, "bot": bool(BOT.search(author)), "created": note.get("created_at"), "body": note.get("body") or ""}
        )
    comments.sort(key=lambda c: c["created"] or "")
    return comments


def to_prs(merge_requests: List[dict], project_id) -> List[dict]:
    prs = []
    for mr in merge_requests or []:
        if not mr:
            continue
        prs.append(
            {
                "number": mr.get("iid"),
                "url": mr.get("web_url"),
                "state": STATES.get(mr.get("state"), "CLOSED"),
                "draft": bool(mr.get("draft") or mr.get("work_in_progress")),
                "same_repo": mr.get("project_id") == project_id,
                "what": "MR",
            }
        )
    return prs


def health(merged: List[dict]) -> dict:
    authors = {(m.get("author") or {}).get("id") for m in merged or [] if m}
    return {"what": "MRs", "merged_prs_90d": len(merged or []), "outside_prs_90d": None, "authors": len(authors), "sampled": len(merged or [])}


def fetch(http: Http, target: dict, options: dict) -> Tuple[dict, List[dict], int]:
    host = target["host"]
    project = target["project"]
    api = f"https://{host}/api/v4/projects/{urllib.parse.quote(project, safe='')}"
    info = http.json(api)
    if not info:
        return record("gitlab", host, project, f"https://{host}/{project}", error="project not found"), [], 0
    name = info.get("path_with_namespace") or project
    rec = record(
        "gitlab",
        host,
        name,
        info.get("web_url") or f"https://{host}/{project}",
        description=(info.get("description") or "").strip(),
        stars=info.get("star_count"),
        archived=bool(info.get("archived")),
        pushed=(info.get("last_activity_at") or "")[:10],
    )
    if info.get("issues_enabled") is False or info.get("issues_access_level") == "disabled":
        rec["error"] = "issues are turned off for this project"
        return rec, [], 0

    params = {
        "state": "opened",
        "order_by": "updated_at",
        "sort": "desc",
        "per_page": max(1, min(100, options.get("max_issues", 40))),
        "updated_after": since(options),
    }
    if target.get("labels"):
        params["labels"] = ",".join(target["labels"])
    raw = http.json(api + "/issues", params) or []
    items = [to_issue(r) for r in raw if r and not r.get("confidential")]

    # GitLab only shows comments to signed in users, so they are read only with a token for this host.
    read_notes = host.lower() in http.tokens
    if not read_notes and any(i["comment_count"] for i in items):
        rec["caveats"] = ["comments were not read (this GitLab shows them only with a token), so claims may be missed"]
    for item, r in list(zip(items, raw))[:DETAILS]:
        if item["comment_count"] and read_notes:
            notes = http.json(f"{api}/issues/{item['number']}/notes", {"sort": "desc", "order_by": "created_at", "per_page": 20})
            item["comments"] = to_comments(notes or [])
        if r.get("merge_requests_count"):
            related = http.json(f"{api}/issues/{item['number']}/related_merge_requests")
            item["prs"] = to_prs(related or [], info.get("id"))

    merged = http.json(api + "/merge_requests", {"state": "merged", "merged_after": since(options, 90), "per_page": 100})
    rec["health"] = health(merged or [])

    branch = info.get("default_branch") or "HEAD"

    def list_dir(path: str):
        entries = http.json(api + "/repository/tree", {"path": path, "ref": branch, "per_page": 100}) or []
        return [(e["name"], e["path"], e.get("type") == "blob") for e in entries if isinstance(e, dict)]

    def read_file(path: str):
        return http.get(f"{api}/repository/files/{urllib.parse.quote(path, safe='')}/raw", {"ref": branch}, accept="*/*")

    def file_url(path: str) -> str:
        return f"{rec['url']}/-/blob/{branch}/{path}"

    if not info.get("empty_repo") and info.get("repository_access_level", "enabled") != "disabled":
        rec["policy"] = read_policy(list_dir, read_file, file_url, "gitlab", host, name, options.get("follow_links", True))
    else:
        from .common import curated_policy

        rec["policy"] = curated_policy("gitlab", host, name)
    return rec, items, info.get("open_issues_count") or len(items)
