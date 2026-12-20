"""Score open issues by how good they are to pick up and fix.

Every source turns its issues into one plain dict shape (see ``new_issue``), so
the rules are the same everywhere and can be tested without a network.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Dict, List, Optional

MAINTAINERS = {"OWNER", "MEMBER", "COLLABORATOR"}

# "good-first-bug" is about difficulty, and "bugzilla" is where an issue came from.
BUG_LABEL = re.compile(
    r"(?<!first-)(?<!first )(?<!next-)(?<!second-)bug(?!zilla)|crash|regression|defect|broken|exception|glitch|dupe|exploit",
    re.I,
)
SKIP_LABEL = re.compile(
    r"wont[- ]?fix|won'?t fix|invalid|duplicate|can'?t reproduce|cannot reproduce|could not reproduce|"
    r"unable to reproduce|not a bug|works as intended|working as intended|as designed|by design|"
    r"not planned|stale|spam|abandoned|upstream|third[- ]party|external|blocked|on hold",
    re.I,
)
NOT_BUG_LABEL = re.compile(
    r"enhancement|feature|suggestion|question|discussion|idea|proposal|documentation|\bdocs?\b|"
    r"support|help request|improvement|request",
    re.I,
)
CONFIRMED_LABEL = re.compile(
    r"confirmed|accepted|approved|triaged|verified|reproduced|reproducible|\bvalid\b|ready|priority",
    re.I,
)
WELCOME_LABEL = re.compile(
    r"good first issue|help wanted|beginner|\beasy\b|first[- ]timers?|contributions? welcome|up for grabs|pr welcome",
    re.I,
)
WAITING_LABEL = re.compile(
    r"needs?[- ]?(?:more )?(?:info|information|feedback|repro|reproduction|response|details|logs)|"
    r"waiting|awaiting|incomplete",
    re.I,
)
UNCONFIRMED_LABEL = re.compile(r"unconfirmed|needs? triage|untriaged|pending|unverified", re.I)

BUG_TEMPLATE = re.compile(
    r"describe the bug|bug description|what behaviou?r is observed|expected behaviou?r|"
    r"actual behaviou?r|steps to reproduce|to reproduce|reproduction steps",
    re.I,
)
REPRO = re.compile(r"steps to reproduce|to reproduce|reproduction|how to reproduce|^\s*1[.)]\s+\S", re.I | re.M)
TRACE = re.compile(
    r"\w(?:Exception|Error)\b(?::|\s+in thread)|^\s*at [\w$.<>/]+\(|Caused by:|"
    r"Traceback \(most recent call last\)|^panic:|NullPointerException",
    re.M,
)
BUG_TITLE = re.compile(
    r"^\s*\[?bug\]?\b|\bbug\b|\bcrash|exception|\berror\b|\bNPE\b|doesn'?t work|not working|\bbroken\b|"
    r"\bfails?\b|\bfailing\b|\bwrong\b|\bincorrect\b",
    re.I,
)

CLAIM = re.compile(
    r"\b(?:i'?d like to|i would like to|i want to|i'?d love to|can i|could i|may i|let me|"
    r"i'?ll|i will|i'?m going to|i am going to|i'?m gonna)\s+"
    r"(?:work on|take|tackle|pick up|pick (?:this|it|this one|that) up|fix|handle|look into|attempt|give it a (?:go|shot)|"
    r"submit|open|make|send|create|implement)\b|"
    r"\bassign (?:this|it|me)\b|\b(?:i'?m|i am) (?:working on|on it|looking into)\b|"
    r"\bworking on (?:this|it|a fix|a pr|a patch)\b|\bpr (?:coming|incoming|soon)\b|\bi have a fix\b|"
    r"\bfor (?:picking|taking) (?:this|it) (?:up|on)\b|"
    r"\b(?:mind|okay|ok) if i (?:take|grab|tackle|work on|pick (?:this|it) up|fix)\b",
    re.I,
)
# The reporter saying in the issue itself that they will send the fix. Stricter
# than CLAIM, because a long bug report says "can I make it work" and similar.
AUTHOR_CLAIM = re.compile(
    r"\bi(?:'?d| would) like to (?:work on|fix|take|tackle|submit|open|send) (?:this|it|a fix|a pr|a pull request|a patch)\b|"
    r"\bi(?:'?d| would)(?: be)? (?:happy|glad|willing) to (?:work on|fix|submit|open|send|make|contribute|raise)\b|"
    r"\bi(?:'ve| have) (?:got )?a (?:\w+ ){0,2}(?:fix|patch)\b|"
    r"\bi (?:can|could|will|'ll) (?:open|submit|send|make|raise) a (?:pr|pull request|patch)\b|"
    r"\bi'?ll (?:open|submit|send|make|raise) a (?:pr|pull request|patch)\b|"
    r"\b(?:i'?m|i am) (?:working on|preparing) (?:a fix|a pr|a patch|this|it)\b",
    re.I,
)
WELCOME_TEXT = re.compile(
    r"pull requests? (?:are |is )?welcome|\bprs? (?:are )?welcome|"
    r"feel free to (?:open|submit|make|send|create) a (?:pr|pull request)|contributions? (?:are )?welcome|"
    r"happy to (?:accept|review|merge) a (?:pr|pull request|fix|patch)",
    re.I,
)
CONFIRM_TEXT = re.compile(
    r"\bi can (?:confirm|reproduce)\b|\bcan confirm\b|\bconfirmed\b|\breproduced\b|"
    r"\b(?:was |were )?able to reproduce\b|\bthis is a bug\b|\bvalid bug\b|\bsame (?:issue|problem|here)\b",
    re.I,
)
FIXED_TEXT = re.compile(
    r"\bfixed in\b|\bshould be fixed\b|\bthis is fixed\b|\balready fixed\b|\bhas been fixed\b|"
    r"\bresolved in\b|\bduplicate of\b|\bdupe of\b|\bfixed by\b|\bfixed with\b",
    re.I,
)

TAKEN_FLAGS = ("has open PR", "has patch", "claimed", "assigned")


TIME = re.compile(r"^(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d:\d\d)(?:\.\d+)?\s*(Z|[+-]\d\d:?\d\d)?$")


def parse_time(value: Optional[str]) -> Optional[datetime]:
    """Read the ISO 8601 flavours trackers use; None when it cannot be read."""
    if not value:
        return None
    match = TIME.match(str(value).strip())
    if not match:
        return None
    zone = match.group(3) or "Z"
    if zone == "Z":
        zone = "+00:00"
    elif ":" not in zone:
        zone = f"{zone[:3]}:{zone[3:]}"
    try:
        return datetime.fromisoformat(f"{match.group(1)}T{match.group(2)}{zone}")
    except ValueError:
        return None


def days_between(earlier: Optional[str], now: datetime) -> Optional[int]:
    moment = parse_time(earlier)
    if moment is None:
        return None
    return max(0, (now - moment).days)


def is_bot(author: Optional[dict]) -> bool:
    if not author:
        return True
    login = (author.get("login") or "").lower()
    return author.get("__typename") == "Bot" or login.endswith("[bot]") or login in {"github-actions", "dependabot"}


# One shape for issues from every tracker. Sources build these dicts:
#
#   ref, title, url, created, updated, locked, body, labels, kind
#   assigned, status, comment_count, comments, prs, notes
#
# kind is "bug", "feature" or None when the tracker does not say.
# comments: [{"by", "maintainer", "bot", "created", "body"}]
# prs: [{"number", "url", "state" (OPEN, MERGED, CLOSED), "same_repo", "what"}]

IN_PROGRESS = re.compile(r"in progress|in review|patch available|fix committed|assigned|under review", re.I)


def new_issue(**fields) -> dict:
    issue = {
        "ref": "",
        "number": None,
        "title": "",
        "url": "",
        "created": "",
        "updated": "",
        "locked": False,
        "body": "",
        "labels": [],
        "kind": None,
        "assigned": False,
        "status": None,
        "comment_count": 0,
        "comments": [],
        "prs": [],
        "commits": [],
        "notes": [],
    }
    issue.update(fields)
    if not issue["ref"] and issue["number"] is not None:
        issue["ref"] = f"#{issue['number']}"
    return issue


def score_issue(issue: dict, now: Optional[datetime] = None, claim_days: int = 90) -> dict:
    """Return a scored, explained record for one issue in the shared shape.

    The record has ``score`` (0 to 100), ``reasons`` (what raised or lowered
    it), ``flags`` (things to know before starting) and ``skip`` (why it is not
    a candidate, or None).
    """
    now = now or datetime.now(timezone.utc)
    labels = list(issue.get("labels") or [])
    body = issue.get("body") or ""
    title = issue.get("title") or ""
    comments = issue.get("comments") or []
    comment_count = issue.get("comment_count") or len(comments)
    kind = (issue.get("kind") or "").lower()

    score = 20
    reasons: List[str] = []
    flags: List[str] = []
    skip: Optional[str] = None

    def add(points: int, why: str) -> None:
        nonlocal score
        score += points
        reasons.append(why)

    # Is it a bug at all?
    skip_labels = [l for l in labels if SKIP_LABEL.search(l)]
    bug_labels = [l for l in labels if BUG_LABEL.search(l) and not SKIP_LABEL.search(l)]
    other_labels = [l for l in labels if NOT_BUG_LABEL.search(l) and not BUG_LABEL.search(l)]
    if bug_labels:
        add(20, f"labelled {bug_labels[0]}")
    elif kind == "bug":
        add(20, issue.get("kind_note") or "filed as a bug")
    elif kind == "feature":
        skip = "not a bug report"
    elif BUG_TEMPLATE.search(body) and not other_labels:
        add(10, "filed with a bug template")
    elif BUG_TITLE.search(title) and not other_labels:
        add(5, "title describes a bug")
    else:
        skip = "not a bug report"

    if skip_labels:
        skip = f"labelled {skip_labels[0]}"
    if issue.get("locked"):
        skip = "locked"

    # Confirmed by the maintainers?
    confirmed = [l for l in labels if CONFIRMED_LABEL.search(l) and not UNCONFIRMED_LABEL.search(l)]
    if confirmed:
        add(15, f"maintainers marked it {confirmed[0]}")
    elif (issue.get("status") or "").lower() in ("confirmed", "triaged", "accepted", "open/confirmed"):
        add(10, f"status is {issue['status']}")
    welcome = [l for l in labels if WELCOME_LABEL.search(l)]
    if welcome:
        add(10, f"labelled {welcome[0]}")
    waiting = [l for l in labels if WAITING_LABEL.search(l)]
    if waiting:
        add(-15, f"waiting on the reporter ({waiting[0]})")
    unconfirmed = [l for l in labels if UNCONFIRMED_LABEL.search(l)]
    if (issue.get("status") or "").lower() == "unconfirmed":
        unconfirmed.append("status is Unconfirmed")
    if unconfirmed and not confirmed:
        add(-5, f"not triaged yet ({unconfirmed[0]})")

    # What the report contains
    if REPRO.search(body):
        add(8, "has steps to reproduce")
    if TRACE.search(body):
        add(8, "has an error log or stack trace")

    # Comments: claims, confirmations, maintainer replies
    maintainer_confirmed = others_confirmed = maintainer_welcome = maybe_fixed = False
    claim: Optional[dict] = None
    if AUTHOR_CLAIM.search(body):
        claim = {"by": issue.get("author"), "days": days_between(issue.get("created"), now), "maintainer": False}
    for c in comments:
        if not c or c.get("bot"):
            continue
        text = c.get("body") or ""
        maintainer = bool(c.get("maintainer"))
        if CLAIM.search(text):
            claim = {"by": c.get("by"), "days": days_between(c.get("created"), now), "maintainer": maintainer}
        if CONFIRM_TEXT.search(text):
            if maintainer:
                maintainer_confirmed = True
            else:
                others_confirmed = True
        if maintainer and WELCOME_TEXT.search(text):
            maintainer_welcome = True
        if maintainer and FIXED_TEXT.search(text):
            maybe_fixed = True
    if maintainer_confirmed and not confirmed:
        add(10, "a maintainer confirmed it in a comment")
    elif others_confirmed and not confirmed:
        add(5, "other people hit it too")
    if maintainer_welcome:
        add(10, "a maintainer said a PR is welcome")
    if maybe_fixed:
        add(-30, "a maintainer comment says it may be fixed or a duplicate")
        flags.append("maybe fixed")

    # Pull requests, merge requests and patches
    prs = issue.get("prs") or []
    open_prs = [p for p in prs if p.get("state") == "OPEN" and p.get("same_repo", True)]
    merged_prs = [p for p in prs if p.get("state") == "MERGED" and p.get("same_repo", True)]
    if any(p.get("what", "PR") in ("PR", "MR") for p in open_prs):
        flags.append("has open PR")
    elif open_prs:
        flags.append("has patch")
    elif merged_prs:
        what = merged_prs[0].get("what") or "PR"
        number = merged_prs[0].get("number")
        add(-15, f"merged {what}{' #' + str(number) if number else ''} mentions it, it may be fixed already")
        flags.append("maybe fixed")
    elif issue.get("commits"):
        commit = issue["commits"][-1]
        sha = f" {commit['sha']}" if commit.get("sha") else ""
        add(-20, f"commit{sha} mentions it, it may be fixed on a branch already")
        flags.append("maybe fixed")

    # Someone already on it?
    if issue.get("assigned") or IN_PROGRESS.search(issue.get("status") or ""):
        flags.append("assigned")
    if claim and not open_prs:
        if claim["days"] is not None and claim["days"] <= claim_days:
            flags.append("claimed")
        else:
            who = f" by @{claim['by']}" if claim.get("by") else ""
            reasons.append(f"old claim{who} with no PR since, ask before starting")
            flags.append("old claim")

    # Freshness and noise
    updated = days_between(issue.get("updated"), now)
    if updated is not None:
        if updated <= 14:
            add(10, "active in the last 2 weeks")
        elif updated <= 60:
            add(6, "active in the last 2 months")
        elif updated <= 180:
            add(2, "active in the last 6 months")
        elif updated > 365:
            add(-10, "quiet for over a year")
    if comment_count <= 3:
        add(5, f"{comment_count} comments" if comment_count != 1 else "1 comment")
    elif comment_count > 15:
        add(-10, f"{comment_count} comments, long thread")

    reasons.extend(issue.get("notes") or [])
    score = max(0, min(100, score))
    return {
        "ref": issue.get("ref") or "",
        "number": issue.get("number"),
        "title": title,
        "url": issue.get("url"),
        "labels": labels,
        "created": (issue.get("created") or "")[:10],
        "updated": (issue.get("updated") or "")[:10],
        "comments": comment_count,
        "score": score,
        "reasons": reasons,
        "flags": sorted(set(flags), key=flags.index),
        "pull_requests": [{k: v for k, v in p.items() if k != "author"} for p in prs],
        "claim": {k: v for k, v in claim.items()} if claim else None,
        "skip": skip,
    }


def pick(scored: List[dict], include_taken: bool = False, include_all: bool = False, min_score: int = 0, levels=None):
    """Split scored issues into candidates and a count of hidden ones by reason."""
    candidates: List[dict] = []
    hidden: Dict[str, int] = {}
    for item in scored:
        reason = None
        if item["skip"] and not include_all:
            reason = "not a fixable bug" if item["skip"] == "not a bug report" else item["skip"]
        elif not include_taken:
            taken = [f for f in TAKEN_FLAGS if f in item["flags"]]
            if taken:
                reason = taken[0]
        if reason is None and item["score"] < min_score:
            reason = "below minimum score"
        if reason is None and levels and (item.get("difficulty") or {}).get("level") not in levels:
            reason = "other difficulty"
        if reason:
            key = _hidden_key(reason)
            hidden[key] = hidden.get(key, 0) + 1
        else:
            candidates.append(item)
    candidates.sort(key=lambda i: (-i["score"], -(i["number"] or 0) if isinstance(i["number"], int) else 0))
    return candidates, hidden


def _hidden_key(reason: str) -> str:
    if reason.startswith("labelled"):
        return "closed off by labels"
    return reason
