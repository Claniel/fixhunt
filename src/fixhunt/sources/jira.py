"""Jira: issues.apache.org/jira and other public instances.

Assignee names and e-mail addresses are only used to tell whether an issue is
taken and are never stored or shown.
"""

from __future__ import annotations

import re
import urllib.parse
from typing import List, Tuple

from ..http import Http
from ..issues import new_issue
from .common import curated_policy, record

FIELDS = "summary,description,labels,assignee,created,updated,issuetype,status,comment,project"
NEWCOMER_LABELS = ("newbie", "beginner", "beginners", "starter", "easy", "newbie++", "good-first-issue", "low-hanging-fruit")
BOT = re.compile(r"bot\b|githubbot|jenkins|hudson", re.I)
KEY = re.compile(r"^[A-Z][A-Z0-9_]+$")
NOT_BUGS = {"improvement", "new feature", "wish", "task", "story", "epic", "test", "documentation", "question"}


def build_jql(target: dict, days: int) -> str:
    if target.get("jql"):
        return target["jql"]
    parts = ["resolution = Unresolved", "issuetype = Bug", f"updated >= -{days}d"]
    if target.get("project"):
        parts.insert(0, f'project = "{target["project"]}"')
    if target.get("labels"):
        parts.append("labels in (" + ", ".join(f'"{l}"' for l in target["labels"]) + ")")
    return " AND ".join(parts) + " ORDER BY updated DESC"


def to_issue(raw: dict, base: str) -> dict:
    key = raw.get("key") or ""
    fields = raw.get("fields") or {}
    type_name = ((fields.get("issuetype") or {}).get("name") or "").lower()
    kind = "bug" if type_name == "bug" else "feature" if type_name in NOT_BUGS else None
    status = (fields.get("status") or {}).get("name") or ""
    labels = [l for l in fields.get("labels") or [] if l]
    block = fields.get("comment") or {}
    comments = []
    for c in block.get("comments") or []:
        author = c.get("author") or {}
        who = f"{author.get('name') or ''} {author.get('displayName') or ''}"
        comments.append({"by": None, "maintainer": False, "bot": bool(BOT.search(who)), "created": c.get("created"), "body": c.get("body") or ""})
    issue = new_issue(
        ref=key,
        number=int(key.rsplit("-", 1)[1]) if "-" in key and key.rsplit("-", 1)[1].isdigit() else None,
        title=fields.get("summary") or "",
        url=f"{base}/browse/{key}",
        created=_iso(fields.get("created")),
        updated=_iso(fields.get("updated")),
        body=fields.get("description") or "",
        labels=labels,
        kind=kind,
        kind_note="filed as a Bug" if kind == "bug" else None,
        status=status if status.lower() not in ("open", "reopened", "triage needed") else None,
        assigned=bool(fields.get("assignee")),
        comment_count=block.get("total", len(comments)),
        comments=comments,
    )
    if "pull-request-available" in (l.lower() for l in labels):
        issue["prs"].append({"number": None, "url": issue["url"], "state": "OPEN", "same_repo": True, "what": "PR"})
        issue["notes"].append("a pull request is linked (pull-request-available)")
    if status.lower() == "patch available":
        issue["prs"].append({"number": None, "url": issue["url"], "state": "OPEN", "same_repo": True, "what": "patch"})
        issue["status"] = None
    return issue


def _iso(value) -> str:
    """Jira writes 2026-12-01T10:00:00.000+0000; make it ISO 8601."""
    if not value:
        return ""
    value = re.sub(r"\.\d+", "", value)
    return re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", value)


def fetch(http: Http, target: dict, options: dict) -> Tuple[dict, List[dict], int]:
    host = target["host"]
    base = f"https://{host}"
    jql = build_jql(target, options.get("days", 365))
    project = target.get("project")
    name = target.get("name") or project or "JQL search"
    url = f"{base}/browse/{project}" if project and not target.get("jql") else f"{base}/issues/?{urllib.parse.urlencode({'jql': jql})}"
    rec = record("jira", host, name, url, description=f"Jira on {host}: {jql}")
    if project and not KEY.match(project):
        rec["error"] = f"{project!r} does not look like a Jira project key"
        return rec, [], 0
    data = http.json(
        f"{base}/rest/api/2/search",
        {"jql": jql, "maxResults": max(1, min(100, options.get("max_issues", 40))), "fields": FIELDS},
    )
    if data is None:
        rec["error"] = "Jira search not found"
        return rec, [], 0
    raw = data.get("issues") or []
    items = [to_issue(r, base) for r in raw if r]
    if raw:
        first = ((raw[0].get("fields") or {}).get("project") or {}).get("name")
        if first and project:
            rec["description"] = f"{first} on {host}"
    rec["policy"] = curated_policy("jira", host.split("/", 1)[0], project or "")
    return rec, items, data.get("total", len(items))
