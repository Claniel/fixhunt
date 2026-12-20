"""Bugzilla REST: bugzilla.mozilla.org, bugs.kde.org and other instances.

E-mail addresses come back in some fields. They are only used to tell whether
a bug is assigned and are never stored or shown.
"""

from __future__ import annotations

import re
import urllib.parse
from typing import Dict, List, Tuple

from ..http import Http
from ..issues import new_issue
from .common import curated_policy, record, since

FIELDS = (
    "id,summary,status,keywords,whiteboard,assigned_to,creation_time,last_change_time,mentors,"
    "severity,type,component,product,see_also,is_open"
)
# Default assignees that mean nobody has taken the bug.
UNASSIGNED = re.compile(
    r"^(?:nobody|unassigned|triage|.*bugs?[-_.]null|.*-bugs|.*-devel|.*-maint(?:ainers?)?|.*-default|.*-triage)@", re.I
)
STATUS = {
    "UNCONFIRMED": "Unconfirmed",
    "REPORTED": "Unconfirmed",
    "NEW": "Confirmed",
    "CONFIRMED": "Confirmed",
    "REOPENED": "Confirmed",
    "ASSIGNED": "In Progress",
    "IN_PROGRESS": "In Progress",
}
REVIEW_LINK = re.compile(r"/merge_requests/\d+|/pull/\d+|phabricator|reviews\.|/D\d+$", re.I)
WHITEBOARD = re.compile(r"\[([^\]]+)\]")
BATCH = 10


def to_issue(bug: dict, base: str) -> dict:
    number = bug.get("id")
    labels = [k for k in bug.get("keywords") or [] if k]
    labels += [f"[{w}]" for w in WHITEBOARD.findall(bug.get("whiteboard") or "")]
    severity = (bug.get("severity") or "").lower()
    if severity == "crash":
        labels.append("crash")
    kind_raw = (bug.get("type") or "").lower()
    if kind_raw == "defect":
        kind, note = "bug", "filed as a defect"
    elif kind_raw in ("enhancement", "task"):
        kind, note = "feature", None
    elif severity in ("wishlist", "enhancement", "task"):
        kind, note = "feature", None
    else:
        kind, note = "bug", "filed as a bug"
    assignee = bug.get("assigned_to") or ""
    status = STATUS.get((bug.get("status") or "").upper(), bug.get("status"))
    issue = new_issue(
        ref=f"bug {number}",
        number=number,
        title=bug.get("summary") or "",
        url=f"{base}/show_bug.cgi?id={number}",
        created=bug.get("creation_time") or "",
        updated=bug.get("last_change_time") or "",
        labels=labels,
        kind=kind,
        kind_note=note,
        status=status,
        assigned=bool(assignee) and not UNASSIGNED.match(assignee),
        comment_count=bug.get("comment_count") or 0,
        mentored=bool(bug.get("mentors")),
    )
    if issue["mentored"]:
        issue["notes"].append("has a mentor")
    links = [l for l in bug.get("see_also") or [] if REVIEW_LINK.search(l or "")]
    if links:
        issue["prs"].append({"number": None, "url": links[0], "state": "OPEN", "same_repo": True, "what": "patch"})
        issue["notes"].append("a patch or merge request is linked, check if it is still open")
    return issue


def add_comments(issue: dict, comments: List[dict]) -> None:
    comments = sorted(comments or [], key=lambda c: c.get("count") or 0)
    if comments and (comments[0].get("count") or 0) == 0:
        issue["body"] = comments[0].get("text") or ""
        comments = comments[1:]
    issue["comments"] = [
        {"by": None, "maintainer": False, "bot": False, "created": c.get("creation_time"), "body": c.get("text") or ""}
        for c in comments
    ]
    issue["comment_count"] = len(issue["comments"])


def add_attachments(issue: dict, attachments: List[dict]) -> None:
    live = [a for a in attachments or [] if not a.get("is_obsolete")]
    review = [a for a in live if a.get("content_type") == "text/x-phabricator-request"]
    patches = [a for a in live if a.get("is_patch")]
    if review or patches:
        what = "patch under review" if review else "patch"
        issue["prs"].append({"number": None, "url": issue["url"], "state": "OPEN", "same_repo": True, "what": "patch"})
        issue["notes"].append(f"has a {what} attached")


def _batched(http: Http, base: str, ids: List[int], kind: str, fields: str) -> Dict[str, list]:
    found: Dict[str, list] = {}
    for start in range(0, len(ids), BATCH):
        chunk = ids[start : start + BATCH]
        data = http.json(f"{base}/rest/bug/{chunk[0]}/{kind}", {"ids": chunk[1:], "include_fields": fields}) or {}
        for bug_id, value in (data.get("bugs") or {}).items():
            found[str(bug_id)] = value.get("comments", []) if isinstance(value, dict) else value
    return found


def fetch(http: Http, target: dict, options: dict) -> Tuple[dict, List[dict], int]:
    host = target["host"]
    base = f"https://{host}"
    product = target.get("product") or target.get("project")
    params: Dict[str, object] = {
        "resolution": "---",
        "limit": max(1, min(200, options.get("max_issues", 40))),
        "order": "changeddate DESC",
        "include_fields": FIELDS,
        "last_change_time": since(options),
    }
    query = {"resolution": "---"}
    if product:
        params["product"] = query["product"] = product
    if target.get("component"):
        params["component"] = query["component"] = target["component"]
    if target.get("keywords"):
        params["keywords"] = query["keywords"] = ",".join(target["keywords"])
        params["keywords_type"] = query["keywords_type"] = "anywords"
    name = product or "all products"
    if target.get("component"):
        name += f" / {target['component']}"
    name = target.get("name") or name
    rec = record(
        "bugzilla",
        host,
        name,
        f"{base}/buglist.cgi?{urllib.parse.urlencode(query)}",
        description=f"Bugzilla on {host}" + (f", keywords: {', '.join(target['keywords'])}" if target.get("keywords") else ""),
    )
    if not product and not target.get("keywords"):
        rec["error"] = "give a product (--product) or keywords for Bugzilla"
        return rec, [], 0
    data = http.json(f"{base}/rest/bug", params) or {}
    bugs = [b for b in data.get("bugs") or [] if b and b.get("is_open", True)]
    items = [to_issue(b, base) for b in bugs]
    ids = [i["number"] for i in items]
    if ids:
        comments = _batched(http, base, ids, "comment", "text,creation_time,count")
        attachments = _batched(http, base, ids, "attachment", "bug_id,is_obsolete,is_patch,content_type")
        for item in items:
            add_comments(item, comments.get(str(item["number"]), []))
            add_attachments(item, attachments.get(str(item["number"]), []))
    rec["policy"] = curated_policy("bugzilla", host, product or "")
    return rec, items, len(items)
