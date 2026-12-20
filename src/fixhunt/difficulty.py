"""Sort issues into easy, normal and hard.

Labels, keywords and tags that maintainers set win. Without them the level is
an estimate from the report itself, and the result says so.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import List, Optional

from .issues import TRACE, REPRO, days_between

LEVELS = ("easy", "normal", "hard")

# Explicit signals, checked against labels, keywords, tags and whiteboard words.
EXPLICIT = (
    ("hard", re.compile(r"^(?:e|d|level|difficulty|diff)[-:/ ]+(?:hard|expert|difficult|high)$|^(?:hard|expert|difficult)$", re.I)),
    ("normal", re.compile(
        r"^(?:e|d|level|difficulty|diff)[-:/ ]+(?:medium|normal|moderate|intermediate)$|^(?:medium|intermediate)$|"
        r"good[- _]?(?:next|second)[- _]?(?:bug|issue)",
        re.I,
    )),
    ("easy", re.compile(
        r"good[- _]?first[- _]?(?:bug|issue|pr|contribution)s?|first[- _]?timers?(?:[- _]only)?|bite-?sized?|"
        r"newbie\+*|newcomers?|beginners?|starter|junior[- _]?jobs?|low[- _]hanging[- _]fruit|"
        r"^(?:e|d|level|difficulty|diff)[-:/ ]+(?:easy|low|beginner|trivial)$|^(?:easy|trivial)$|"
        r"^\d+\. newcomers$|easy[- _]?(?:fix|pick|bug)",
        re.I,
    )),
)
MENTORED = re.compile(r"mentor", re.I)

EASY_TITLE = re.compile(
    r"\btypo|spelling|misspel|grammar|wording|\bdocs?\b|documentation|readme|translation|\bl10n\b|\bi18n\b|"
    r"tab[- ]?complet|auto[- ]?complet|tooltip|(?:error|warning|help|usage|status) (?:message|text)|message text|"
    r"\blabel\b|placeholder|"
    r"\bicon\b|alignment|padding|margin|\bcolou?r\b|capitali[sz]",
    re.I,
)
# Read in the title, and in the body only as whole phrases.
SMALL_SCOPE = re.compile(
    r"\bone[- ]line(?:r| fix| change)?\b|\b(?:simple|trivial|easy|small|quick) (?:fix|change|patch)\b|\btrivial\b|"
    r"\bcosmetic\b|\boff[- ]by[- ]one\b|missing null check|should be renamed",
    re.I,
)
# (points, reason, pattern for the title, stricter pattern for the body or None)
HARD_RULES = (
    (2, "performance work, needs profiling", re.compile(
        r"\bperformance\b|\bslow(?:ness|down)?\b|\blag(?:s|gy|ging)?\b|memory leak|\bleaks?\b|high cpu|\bcpu usage\b|\bfps\b|\btps\b|\boom\b|out of memory", re.I), None),
    (2, "concurrency or race condition", re.compile(
        r"\brace(?: condition)?\b|\bdeadlock|\bthread(?:s|ing)?\b|concurren|\basync\b|\bsynchroni[sz]|\bmutex\b|\batomic", re.I), None),
    (3, "security sensitive", re.compile(
        r"\bsecurity\b|\bvulnerab|\bcve-\d|\bexploit\b|\bxss\b|injection|\bcsrf\b|privilege escalation|sandbox escape", re.I),
     re.compile(r"\bcve-\d{4}|\bvulnerab\w*|\bxss\b|\bcsrf\b|sql injection|remote code execution|privilege escalation|sandbox escape", re.I)),
    (1, "protocol or networking internals", re.compile(
        r"\bprotocol\b|\bpackets?\b|\bnetty\b|\bsockets?\b|\btcp\b|\budp\b|\btls\b|\bssl\b|handshake|\bdesync|\bnetwork(?:ing)?\b|\bcodec\b|\b(?:en|de)coder\b|encoderexception|decoderexception", re.I), None),
    (1, "regression, may need bisecting", re.compile(r"\bregress(?:ion|ed)\b", re.I), None),
    (1, "hard to reproduce", re.compile(r"\bintermittent|\bflaky\b|\bsometimes\b|\brandom(?:ly)?\b|\bocc?asionally\b", re.I), None),
    (2, "needs design or discussion first", re.compile(
        r"needs? (?:design|discussion|decision|rfc)|\brfc\b|\barchitecture\b|\brefactor|\bredesign\b|\brewrite\b", re.I),
     re.compile(r"needs? (?:a )?(?:design|discussion|decision)", re.I)),
)
CRASH = re.compile(r"\bcrash|\bexception\b|\bnpe\b|nullpointer|\bpanic\b|segfault|\bsigsegv\b|\btraceback\b", re.I)


def _explicit(labels: List[str]):
    for level, pattern in EXPLICIT:
        for label in labels:
            if pattern.search(label.strip("[] ")):
                return level, label
    return None, None


def assess(issue: dict, now: Optional[datetime] = None) -> dict:
    """Return ``{"level", "explicit", "reasons"}`` for an issue in the shared shape."""
    labels = [str(l) for l in issue.get("labels") or []]
    mentored = bool(issue.get("mentored")) or any(MENTORED.search(l) for l in labels)
    level, label = _explicit(labels)
    if level:
        reasons = [f"marked {label} by the project"]
        if mentored:
            reasons.append("a mentor offered to help")
        return {"level": level, "explicit": True, "reasons": reasons}
    if mentored:
        return {"level": "easy", "explicit": True, "reasons": ["mentored: someone offered to guide you through it"]}

    title = issue.get("title") or ""
    body = issue.get("body") or ""
    points = 0
    reasons: List[str] = []

    hard_hits = 0
    for weight, why, pattern, body_pattern in HARD_RULES:
        if pattern.search(title) or (body_pattern and body_pattern.search(body[:3000])):
            points += weight
            hard_hits += 1
            reasons.append(why)
    if EASY_TITLE.search(title) and not hard_hits:
        points -= 2
        reasons.append("small text, docs or message change")
    if SMALL_SCOPE.search(f"{title}\n{body[:2000]}") and not hard_hits:
        points -= 1
        reasons.append("described as a small change")
    if REPRO.search(body):
        points -= 1
        reasons.append("clear steps to reproduce")
    trace = TRACE.search(body)
    if trace:
        frames = set(re.findall(r"^\s*at [\w$.<>/]+\(([\w$]+\.\w+):\d+\)", body, re.M))
        if len(frames) == 1:
            points -= 1
            reasons.append("stack trace points at one file")
        elif CRASH.search(title):
            reasons.append("crash with a stack trace to start from")
    comments = issue.get("comment_count") or 0
    if comments > 30:
        points += 2
        reasons.append(f"{comments} comments, much history to read")
    elif comments > 15:
        points += 1
        reasons.append(f"{comments} comments, long thread")
    age = days_between(issue.get("created"), now) if now else None
    failed = [p for p in issue.get("prs") or [] if p.get("state") == "CLOSED"]
    if age is not None and age > 3 * 365:
        points += 2 if failed else 1
        years = age // 365
        reasons.append(f"open for {years} years" + (f" and {len(failed)} closed attempt(s)" if failed else ""))
    elif failed:
        points += 1
        reasons.append(f"{len(failed)} earlier attempt(s) were closed")

    if CRASH.search(title) and not trace and not any("crash" in r for r in reasons):
        reasons.append("a crash in one known place")
    if points <= -2:
        level = "easy"
    elif points >= 2:
        level = "hard"
    else:
        level = "normal"
        if not reasons:
            reasons.append("a single bug with no special signs")
    return {"level": level, "explicit": False, "reasons": reasons}


def wanted(levels: Optional[List[str]]) -> Optional[set]:
    if not levels:
        return None
    chosen = set()
    for item in levels:
        for part in str(item).split(","):
            part = part.strip().lower()
            if part:
                if part not in LEVELS:
                    raise ValueError(f"unknown difficulty {part!r}, use easy, normal or hard")
                chosen.add(part)
    return chosen or None
