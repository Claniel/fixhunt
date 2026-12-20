"""Score open issues by how good they are to pick up and fix.

Everything here works on the plain dicts GitHub's GraphQL API returns, so it can
be tested without a network.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Dict, List, Optional

MAINTAINERS = {"OWNER", "MEMBER", "COLLABORATOR"}

BUG_LABEL = re.compile(r"bug|crash|regression|defect|broken|exception|glitch|dupe|exploit", re.I)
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
    r"(?:work on|take|tackle|pick up|fix|handle|look into|attempt|give it a (?:go|shot)|"
    r"submit|open|make|send|create|implement)\b|"
    r"\bassign (?:this|it|me)\b|\b(?:i'?m|i am) (?:working on|on it|looking into)\b|"
    r"\bworking on (?:this|it|a fix|a pr|a patch)\b|\bpr (?:coming|incoming|soon)\b|\bi have a fix\b",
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

TAKEN_FLAGS = ("has open PR", "claimed", "assigned")


def parse_time(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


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


def score_issue(issue: dict, repo: str, now: Optional[datetime] = None, claim_days: int = 90) -> dict:
    """Return a scored, explained record for one issue.

    The record has ``score`` (0 to 100), ``reasons`` (what raised or lowered
    it), ``flags`` (things to know before starting) and ``skip`` (why it is not
    a candidate, or None).
    """
    now = now or datetime.now(timezone.utc)
    labels = _labels(issue)
    body = issue.get("body") or ""
    title = issue.get("title") or ""
    comments = (issue.get("comments") or {}).get("nodes") or []
    comment_count = (issue.get("comments") or {}).get("totalCount", len(comments))
    issue_type = ((issue.get("issueType") or {}).get("name") or "").lower()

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
    elif issue_type == "bug":
        add(20, "issue type is Bug")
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
    welcome = [l for l in labels if WELCOME_LABEL.search(l)]
    if welcome:
        add(10, f"labelled {welcome[0]}")
    waiting = [l for l in labels if WAITING_LABEL.search(l)]
    if waiting:
        add(-15, f"waiting on the reporter ({waiting[0]})")
    unconfirmed = [l for l in labels if UNCONFIRMED_LABEL.search(l)]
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
    for c in comments:
        if not c or is_bot(c.get("author")):
            continue
        text = c.get("body") or ""
        login = (c.get("author") or {}).get("login")
        maintainer = c.get("authorAssociation") in MAINTAINERS
        if CLAIM.search(text):
            claim = {"by": login, "days": days_between(c.get("createdAt"), now), "maintainer": maintainer}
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

    # Pull requests
    prs = _linked_prs(issue, repo)
    open_prs = [p for p in prs if p["state"] == "OPEN" and p["same_repo"]]
    merged_prs = [p for p in prs if p["state"] == "MERGED" and p["same_repo"]]
    if open_prs:
        flags.append("has open PR")
    elif merged_prs:
        add(-15, f"merged PR #{merged_prs[0]['number']} mentions it, it may be fixed already")
        flags.append("maybe fixed")

    # Someone already on it?
    assignees = (issue.get("assignees") or {}).get("totalCount", 0)
    if assignees:
        flags.append("assigned")
    if claim and not open_prs:
        if claim["days"] is not None and claim["days"] <= claim_days:
            flags.append("claimed")
        else:
            reasons.append(f"old claim by @{claim['by']} with no PR since, ask before starting")
            flags.append("old claim")

    # Freshness and noise
    updated = days_between(issue.get("updatedAt"), now)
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

    score = max(0, min(100, score))
    author = issue.get("author") or {}
    return {
        "number": issue.get("number"),
        "title": title,
        "url": issue.get("url"),
        "labels": labels,
        "author": author.get("login"),
        "created": (issue.get("createdAt") or "")[:10],
        "updated": (issue.get("updatedAt") or "")[:10],
        "comments": comment_count,
        "score": score,
        "reasons": reasons,
        "flags": sorted(set(flags), key=flags.index),
        "pull_requests": prs,
        "claim": claim,
        "skip": skip,
    }


def pick(scored: List[dict], include_taken: bool = False, include_all: bool = False, min_score: int = 0):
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
        if reason:
            key = _hidden_key(reason)
            hidden[key] = hidden.get(key, 0) + 1
        else:
            candidates.append(item)
    candidates.sort(key=lambda i: (-i["score"], -(i["number"] or 0)))
    return candidates, hidden


def _hidden_key(reason: str) -> str:
    if reason.startswith("labelled"):
        return "closed off by labels"
    return reason
