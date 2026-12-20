"""Launchpad: bugs.launchpad.net projects such as OpenStack."""

from __future__ import annotations

import re
from typing import List, Tuple

from ..http import Http
from ..issues import new_issue
from .common import curated_policy, record, since

API = "https://api.launchpad.net/devel"
STATUS = {"New": "Unconfirmed", "Confirmed": "Confirmed", "Triaged": "Triaged", "In Progress": "In Progress"}
TITLE = re.compile(r'^Bug #\d+ in [^:]+: "(.*)"$', re.S)


def to_issue(task: dict, bug: dict) -> dict:
    number = bug.get("id")
    title = bug.get("title") or ""
    if not title:
        match = TITLE.match(task.get("title") or "")
        title = match.group(1) if match else task.get("title") or ""
    importance = task.get("importance") or ""
    labels = [t for t in bug.get("tags") or [] if t]
    if bug.get("duplicate_of_link"):
        labels.append("duplicate")
    kind = "feature" if importance == "Wishlist" else "bug"
    issue = new_issue(
        ref=f"bug {number}",
        number=number,
        title=title,
        url=task.get("web_link") or f"https://bugs.launchpad.net/bugs/{number}",
        created=bug.get("date_created") or task.get("date_created") or "",
        updated=bug.get("date_last_updated") or task.get("date_created") or "",
        body=bug.get("description") or "",
        labels=labels,
        kind=kind,
        kind_note="reported as a bug" if kind == "bug" else None,
        status=STATUS.get(task.get("status"), task.get("status")),
        assigned=bool(task.get("assignee_link")),
        comment_count=max(0, (bug.get("message_count") or 1) - 1),
    )
    if importance and importance not in ("Undecided", "Wishlist"):
        issue["notes"].append(f"importance {importance}")
    return issue


def fetch(http: Http, target: dict, options: dict) -> Tuple[dict, List[dict], int]:
    project = target["project"]
    rec = record("launchpad", "launchpad.net", project, f"https://bugs.launchpad.net/{project}")
    info = http.json(f"{API}/{project}")
    if not info:
        rec["error"] = "project not found"
        return rec, [], 0
    rec["description"] = (info.get("summary") or info.get("title") or "").strip()
    params = {
        "ws.op": "searchTasks",
        "status": ["New", "Confirmed", "Triaged", "In Progress"],
        "order_by": "-date_last_updated",
        "ws.size": max(1, min(75, options.get("max_issues", 40))),
        "modified_since": since(options),
    }
    if target.get("labels"):
        params["tags"] = list(target["labels"])
        params["tags_combinator"] = "Any"
    data = http.json(f"{API}/{project}", params) or {}
    items = []
    for task in data.get("entries") or []:
        if not task or not task.get("bug_link"):
            continue
        bug = http.json(task["bug_link"]) or {}
        items.append(to_issue(task, bug))
    rec["policy"] = curated_policy("launchpad", "launchpad.net", project)
    total = data.get("total_size")
    return rec, items, total if isinstance(total, int) else len(items)
