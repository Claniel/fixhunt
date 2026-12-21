"""Paid bounties on GitHub issues, with scam and junk filtering.

fixhunt only reads public GitHub data. It never claims, comments on or
attempts a bounty. Every bounty gets a trust verdict with its reasons, and a
bounty that breaks any rule in ``judge`` is hidden by default.
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from typing import Callable, Dict, List, Optional, Tuple

from . import __version__
from .difficulty import assess
from .github import Client, GitHubError
from .issues import MAINTAINERS, parse_time
from .sources.github import repo_policy, to_issue


class Platform:
    def __init__(self, key: str, name: str, url: str, paying: bool, funding: str, note: str):
        self.key = key
        self.name = name
        self.url = url
        self.paying = paying
        self.funding = funding
        self.note = note

    def to_dict(self) -> dict:
        return {"key": self.key, "name": self.name, "url": self.url, "paying": self.paying,
                "funding": self.funding, "note": self.note}


PLATFORMS: Dict[str, Platform] = {p.key: p for p in (
    Platform("algora", "Algora", "https://algora.io", True, "when the fix is merged",
             "Its bot records the bounty on the issue, and the sponsor pays through Algora when the fix is merged."),
    Platform("opire", "Opire", "https://opire.dev", True, "when the fix is merged",
             "Its bot records every reward on the issue, and the sponsor pays through Opire once a pull request claims it."),
    Platform("bountyhub", "BountyHub", "https://www.bountyhub.dev", True, "from money paid in up front",
             "Backers pay when they fund the issue, and BountyHub pays the person whose pull request solves it."),
    Platform("issuehunt", "IssueHunt", "https://oss.issuehunt.io", True, "from money paid in up front",
             "Backers pay when they fund the issue, and IssueHunt pays the person whose pull request is merged."),
    Platform("boss", "Boss", "https://www.boss.dev", True, "when the issue is closed",
             "Its bot records the bounty on the issue and pays it when the fix closes the issue."),
    Platform("gitpay", "Gitpay", "https://gitpay.me", True, "from money paid in up front",
             "The bounty lives in a Gitpay task linked from the issue, where the amount can be checked."),
    Platform("opencollective", "Open Collective", "https://opencollective.com", True, "from the project's budget",
             "The maintainers pay from their collective's public budget, which anyone can check."),
    Platform("bountysource", "Bountysource", "https://github.com/bountysource", False, "",
             "Stopped paying people in 2023 and its site is gone, so its bounties are unpaid."),
    Platform("polar", "Polar", "https://polar.sh", False, "",
             "No longer funds issues: issue funding was removed, so its badges are unpaid."),
)}
NO_PLATFORM = "text"

# Issue searches, each run with OPEN_ONLY added: (platform, query, how many to read).
# For a search by a bot's comments the platform is certain even when the
# comment is too far down the issue to be read.
SEARCHES: List[Tuple[str, str, int]] = [
    ("algora", 'label:"💎 Bounty"', 100),
    ("algora", "commenter:app/algora-pbc", 100),
    ("algora", "commenter:algora-pbc", 40),
    ("opire", "commenter:app/opirebot", 100),
    ("bountyhub", "commenter:bountyhub-bot", 40),
    ("issuehunt", "commenter:app/issuehunt-oss", 30),
    ("boss", "commenter:app/boss-bounty", 30),
    ("gitpay", "gitpay.me in:body,comments", 30),
    ("opencollective", "label:bounty opencollective.com", 20),
    (None, "label:bounty", 60),
    (None, 'label:"💰 Bounty"', 30),
    (None, "bountysource.com in:body label:bounty", 10),
    (None, '"polar.sh" in:body', 10),
]
BOT_SEARCH = re.compile(r"^commenter:")
OPEN_ONLY = "is:issue is:open archived:false sort:updated-desc"

# The thresholds of the rules, also named in the README.
RULES = {
    "min_repo_days": 90,
    "min_stars": 20,
    "min_contributors": 3,
    "min_owner_days": 180,
    "farm_days": 365,
    "farm_stars": 100,
    "big_amount": 5000,
    "big_amount_stars": 500,
    "easy_amount": 1000,
    "crowded_attempts": 10,
    "old_days": 730,
}

BOTS = {"algora-pbc": "algora", "opirebot": "opire", "bountyhub-bot": "bountyhub", "issuehunt-oss": "issuehunt",
        "boss-bounty": "boss", "polar": "polar", "bountysource": "bountysource"}

MONEY = r"(?:US)?([$€£])\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d{1,2}))?(?!\d)(k\b)?"
CURRENCIES = {"$": "USD", "€": "EUR", "£": "GBP"}
SIGNS = {code: sign for sign, code in CURRENCIES.items()}
MONEY_RE = re.compile(MONEY, re.I)
ALGORA_AMOUNT = re.compile(MONEY + r"\**\s*bounty", re.I)
ALGORA_AWARDED = re.compile(r"has been awarded|was awarded|🎉🎈", re.I)
ALGORA_POST = re.compile(r"💎.{0,60}?bounty|is offering an? \**|bounty created by", re.I | re.S)
ATTEMPT_ROW = re.compile(r"^\|\s*[^|@\n]{0,6}@([\w-]+)\s*\|", re.M)
AMOUNT_LABEL = re.compile(r"^\s*" + MONEY + r"\s*$")
OPIRE_AMOUNT = re.compile(r"created an? \**" + MONEY + r"\** reward", re.I)
BOUNTYHUB_TOTAL = re.compile(r"total amount of the bounty is now\**\s*" + MONEY, re.I)
BOUNTYHUB_FIRST = re.compile(r"bounty of\**\s*" + MONEY, re.I)
ISSUEHUNT_FUNDED = re.compile(r"has funded " + MONEY, re.I)
ISSUEHUNT_CANCELLED = re.compile(r"cancelled amount:\s*" + MONEY, re.I)
BOSS_TOTAL = re.compile(r"total bounty:\s*\**\s*" + MONEY, re.I)
GITPAY = re.compile(r"gitpay\.me/#?/?task/\d+", re.I)
OPENCOLLECTIVE = re.compile(r"opencollective\.com/[\w.-]+", re.I)
BOUNTYSOURCE = re.compile(r"bountysource\.com", re.I)
POLAR = re.compile(r"polar\.sh/[\w.-]+/[\w.-]+/issues/\d+|polar\.sh/api/github/|fund with polar", re.I)
BOUNTY_LABEL = re.compile(r"\bbount(?:y|ies)\b|💰|💎|^\s*\$\s?\d", re.I)
BOUNTY_TEXT = re.compile(r"\bbounty\b[^.\n]{0,40}?" + MONEY + r"|" + MONEY + r"[^.\n]{0,25}?\b(?:bounty|reward)\b", re.I)
REWARDED_LABEL = re.compile(r"rewarded|paid out|bounty paid|💸", re.I)
ATTEMPT = re.compile(r"^\s*(?:/attempt\b|/try\b|/opire try\b)", re.I | re.M)
CLAIM_COMMAND = re.compile(r"^\s*/claim\b", re.I | re.M)
CLAIMED = re.compile(r"submitted a \[?pull request\]?.{0,80}claims? the bounty|has claimed all rewards", re.I)
BOUNTY_COMMANDS = (("algora", re.compile(r"^\s*/bounty\s+\$?\d", re.I | re.M)),
                   ("boss", re.compile(r"^\s*/boss\s+\$?\d", re.I | re.M)),
                   ("opire", re.compile(r"^\s*/reward\s+\$?\d", re.I | re.M)))
FARM_NAME = re.compile(r"bount(?:y|ies)", re.I)
AI_ONLY = re.compile(r"\bai[- ]only\b|\bagents? only\b|no humans", re.I)
EASY_LABEL = re.compile(r"good[- _]?first|beginner|\beasy\b|first[- _]?timers?|starter|newcomer", re.I)

# Signs of a scam. They are read only in text by the issue author, the bounty
# poster and the maintainers, without code blocks and quotes, so a warning
# that someone else posts does not count against the bounty.
CONTACT = re.compile(
    r"\b(?:contact|reach|message|text|dm|pm|ping|write to|talk to|add|call|chat with)\s+(?:me|us)\b[^.\n]{0,40}"
    r"\b(?:telegram|whatsapp|signal|wechat|skype)\b|"
    r"\b(?:dm|pm|direct message|private message|message|contact|add)\s+(?:me|us)\b[^.\n]{0,25}\bdiscord\b|"
    r"\bdiscord\s+(?:dm|pm|direct message)s?\s+(?:me|us)\b|"
    r"\b(?:telegram|whatsapp|wechat)\b\s*(?:id|handle|username|number|contact)?\s*[:：]\s*(?:@\w|\+?\d{6})|"
    r"(?:https?://)?wa\.me/\d",
    re.I,
)
WALLET = re.compile(
    r"\b(?:send|share|provide|give|post|drop|leave|paste|enter|import)\b[^.\n]{0,40}"
    r"\b(?:wallet(?: address)?|seed phrase|mnemonic|recovery phrase|secret phrase|private key)\b|"
    r"\byour (?:wallet(?: address)?|seed phrase|mnemonic|recovery phrase|private key)\b|收款地址|钱包地址",
    re.I,
)
FEE = re.compile(
    r"\b(?:registration|entry|application|activation|verification|unlock|withdrawal|joining|claim(?:ing)?)\s+fee\b|"
    r"\b(?:pay|send|deposit)\b[^.\n]{0,30}\b(?:fee|deposit)\b[^.\n]{0,30}"
    r"\bto (?:receive|claim|get|unlock|withdraw|join|apply|start|qualify)\b",
    re.I,
)
BINARY = re.compile(
    r"\b(?:download|run|execute|install|open|launch)\b[^\n]{0,80}?"
    r"(https?://[^\s)\]>\"']+\.(?:exe|msi|scr|bat|cmd|ps1|vbs|apk|dmg|pkg|zip|rar|7z|jar|appimage))\b|"
    r"\bcurl\b[^\n|]{0,120}?(https?://[^\s|]+)[^\n]{0,20}\|\s*(?:sudo\s+)?(?:ba)?sh\b",
    re.I,
)
CRYPTO = re.compile(
    r"(?-i:\b(?:[Aa]irdrops?|AIRDROPS?)\b)|\bpaid (?:out )?in (?:crypto|tokens?)\b|"
    r"\b(?:reward|bounty|payout|pays?)\b[^.\n]{0,30}?\b\d[\d,.]*\s*(?:RTC|SOL|ETH|USDC|USDT|BTC|BNB|tokens?)\b",
    re.I,
)

SEARCH_QUERY = """
query($q: String!, $n: Int!, $after: String) {
  rateLimit { cost remaining resetAt }
  search(query: $q, type: ISSUE, first: $n, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on Issue {
        id url closed
        repository {
          nameWithOwner url description stargazerCount createdAt isArchived isFork
          primaryLanguage { name }
          owner { __typename login ... on User { createdAt } ... on Organization { createdAt } }
        }
      }
    }
  }
}
"""

DETAIL_QUERY = """
query($ids: [ID!]!) {
  rateLimit { cost remaining resetAt }
  nodes(ids: $ids) {
    ... on Issue {
      id number title url createdAt updatedAt locked body authorAssociation
      author { __typename login }
      labels(first: 20) { nodes { name } }
      assignees(first: 5) { totalCount }
      comments(first: 100) {
        totalCount
        nodes { authorAssociation createdAt body author { __typename login } }
      }
      closedByPullRequestsReferences(first: 10, includeClosedPrs: false) {
        nodes { __typename number url state isDraft author { login } repository { nameWithOwner } }
      }
      timelineItems(last: 40, itemTypes: [CROSS_REFERENCED_EVENT, CONNECTED_EVENT]) {
        nodes {
          __typename
          ... on CrossReferencedEvent {
            source { __typename ... on PullRequest { number url state isDraft author { login } repository { nameWithOwner } } }
          }
          ... on ConnectedEvent {
            subject { __typename ... on PullRequest { number url state isDraft author { login } repository { nameWithOwner } } }
          }
        }
      }
    }
  }
}
"""


Money = Tuple[float, str]


def money(match: "re.Match") -> Money:
    """The amount and the currency sign of a MONEY match."""
    whole = int(match.group(2).replace(",", ""))
    cents = match.group(3)
    value = whole + (int(cents.ljust(2, "0")) / 100 if cents else 0)
    return value * (1000 if match.group(4) else 1), match.group(1)


def amount_in(text: str, pattern: "re.Pattern" = MONEY_RE) -> Optional[Money]:
    """The first amount that ``pattern`` finds in the text."""
    found = pattern.search(text or "")
    if not found:
        return None
    return money(MONEY_RE.search(found.group(0)))


def money_text(amount: Optional[float], sign: str = "$") -> str:
    if amount is None:
        return "amount not stated"
    return f"{sign}{amount:,.0f}" if float(amount).is_integer() else f"{sign}{amount:,.2f}"


def age(stamp: Optional[str], now: datetime) -> Optional[int]:
    """Days since a date or a timestamp."""
    if not stamp:
        return None
    moment = parse_time(stamp if "T" in stamp else f"{stamp[:10]}T00:00:00Z")
    return None if moment is None else max(0, (now - moment).days)


def span(days: int) -> str:
    if days >= 730:
        return f"{days // 365} years"
    if days >= 60:
        return f"{days // 30} months"
    return "1 day" if days == 1 else f"{days} days"


def _login(author: Optional[dict]) -> str:
    login = (author or {}).get("login") or ""
    return login[:-5] if login.endswith("[bot]") else login


def _labels(node: dict) -> List[str]:
    return [n["name"] for n in (node.get("labels") or {}).get("nodes") or [] if n and n.get("name")]


def _comments(node: dict) -> List[dict]:
    return [c for c in (node.get("comments") or {}).get("nodes") or [] if c]


def _from_bot(comment: dict) -> Optional[str]:
    """The platform whose bot wrote this comment, if any."""
    return BOTS.get(_login(comment.get("author")).lower())


def _association(login: str, node: dict) -> str:
    """How a login is related to the repository, read from the issue or its comments."""
    if not login:
        return ""
    if _login(node.get("author")).lower() == login.lower():
        return node.get("authorAssociation") or ""
    for c in _comments(node):
        if _login(c.get("author")).lower() == login.lower():
            return c.get("authorAssociation") or ""
    return ""


def detect(node: dict, hint: Optional[str] = None) -> dict:
    """Find the bounty on one issue: platform, amount, who posted it and who is working on it.

    ``platform`` is a key of PLATFORMS, NO_PLATFORM when a bounty is only
    promised in words, or None when the issue has no bounty. ``hint`` is the
    platform whose bot was found commenting by a search.
    """
    labels = _labels(node)
    comments = _comments(node)
    body = node.get("body") or ""
    title = node.get("title") or ""
    owner = ((node.get("url") or "").split("/")[3:4] or [""])[0].lower()
    found: Dict[str, dict] = {}

    def put(entry: dict, value: Optional[Money], add: bool = False, keep: bool = False, most: bool = False) -> None:
        if value is None or (keep and entry["amount"] is not None):
            return
        amount, sign = value
        if add and entry["amount"] is not None:
            amount += entry["amount"]
        elif most and entry["amount"] is not None:
            amount = max(amount, entry["amount"])
        entry["amount"], entry["sign"] = amount, sign

    def note(platform: str, when: str, by: str, evidence: str) -> dict:
        entry = found.setdefault(platform, {"amount": None, "sign": "$", "posted": when, "by": "", "evidence": evidence})
        if by and not entry["by"]:
            entry["by"] = by
        return entry

    commands: Dict[str, str] = {}
    for c in comments:
        for platform, pattern in BOUNTY_COMMANDS:
            if platform not in commands and pattern.search(c.get("body") or ""):
                commands[platform] = _login(c.get("author"))

    rewarded = any(REWARDED_LABEL.search(l) for l in labels)
    algora_seen = False  # claims and reminders by the Algora bot, without the bounty itself
    funded = False
    attempts = set()
    claims = 0
    issuehunt = 0.0
    for c in comments:
        text = c.get("body") or ""
        when = (c.get("createdAt") or "")[:10]
        platform = _from_bot(c)
        login = _login(c.get("author"))
        if platform is None:
            if GITPAY.search(text):
                put(note("gitpay", when, login, "a Gitpay task linked in a comment"), amount_in(text), keep=True)
            elif (OPENCOLLECTIVE.search(text) and c.get("authorAssociation") in MAINTAINERS
                  and any(BOUNTY_LABEL.search(l) for l in labels)):
                put(note("opencollective", when, login, "an Open Collective page linked by a maintainer"),
                    amount_in(text), keep=True)
            if (c.get("author") or {}).get("__typename") != "Bot":
                if ATTEMPT.search(text):
                    attempts.add(login.lower())
                if CLAIM_COMMAND.search(text):
                    claims += 1
            continue
        if CLAIMED.search(text):
            claims += 1
        if platform == "algora" and not ALGORA_POST.search(text):
            algora_seen = True
            attempts.update(name.lower() for name in ATTEMPT_ROW.findall(text))
        elif platform == "algora":
            offered = re.search(r"\*\*@?([\w-]+)\*\* is offering|bounty created by @([\w-]+)", text)
            org = re.search(r"bounty \[•[^\]]*\]\(https://algora\.io/([\w-]+)\)", text)
            sponsor = (offered.group(1) or offered.group(2)) if offered else commands.get("algora", "")
            if not sponsor and org and org.group(1).lower() == owner:
                sponsor = owner
            put(note("algora", when, sponsor, "an Algora bot comment"), amount_in(text, ALGORA_AMOUNT), most=True)
            if ALGORA_AWARDED.search(text):
                rewarded = True
            attempts.update(name.lower() for name in ATTEMPT_ROW.findall(text))
        elif platform == "opire":
            amount = amount_in(text, OPIRE_AMOUNT)
            if amount is not None:
                who = re.match(r"\s*@([\w-]+)", text)
                put(note("opire", when, who.group(1) if who else commands.get("opire", ""), "an Opire bot comment"),
                    amount, add=True)
        elif platform == "bountyhub":
            amount = amount_in(text, BOUNTYHUB_TOTAL) or amount_in(text, BOUNTYHUB_FIRST)
            if amount is not None:
                who = re.search(r"created by\**\s*\[?@?([\w-]+)", text)
                put(note("bountyhub", when, who.group(1) if who else "", "a BountyHub bot comment"), amount)
        elif platform == "issuehunt":
            added, cancelled = amount_in(text, ISSUEHUNT_FUNDED), amount_in(text, ISSUEHUNT_CANCELLED)
            if added or cancelled:
                funded = True
                who = re.search(r"@([\w-]+)", text)
                note("issuehunt", when, who.group(1) if who else "", "an IssueHunt bot comment")
                issuehunt += (added or (0, ""))[0] - (cancelled or (0, ""))[0]
        elif platform == "boss":
            amount = amount_in(text, BOSS_TOTAL)
            if amount is not None:
                put(note("boss", when, commands.get("boss", ""), "a Boss bot comment"), amount)
        elif platform in ("polar", "bountysource"):
            note(platform, when, "", f"a {PLATFORMS[platform].name} bot comment")
    if "issuehunt" in found:
        found["issuehunt"]["amount"] = round(issuehunt, 2) if issuehunt > 0 else None

    created = (node.get("createdAt") or "")[:10]
    author = _login(node.get("author"))
    if GITPAY.search(body):
        put(note("gitpay", created, author, "a Gitpay task linked in the issue"), amount_in(body), keep=True)
    if (OPENCOLLECTIVE.search(body) and node.get("authorAssociation") in MAINTAINERS
            and any(BOUNTY_LABEL.search(l) for l in labels)):
        put(note("opencollective", created, author, "an Open Collective page linked by a maintainer"),
            amount_in(body, BOUNTY_TEXT) or amount_in(body), keep=True)
    if BOUNTYSOURCE.search(body):
        note("bountysource", created, "", "a Bountysource badge")
    if POLAR.search(body):
        note("polar", created, "", "a Polar badge")
    if any(l.strip() == "💎 Bounty" for l in labels):
        note("algora", created, commands.get("algora", ""), "the Algora bounty label")
    capped = (node.get("comments") or {}).get("totalCount", 0) > len(comments)
    ended = ""
    if algora_seen and "algora" not in found:
        note("algora", created, "", "claims and reminders by the Algora bot")
        if not capped:  # with every comment read, the bounty comment is really gone
            ended = "the Algora bounty comment and label are gone, so it was most likely paid or withdrawn"
    if funded and not found["issuehunt"]["amount"]:
        ended = "every backer cancelled their IssueHunt funding"
    if hint in PLATFORMS and hint not in found and capped:
        note(hint, created, commands.get(hint, ""), f"a {PLATFORMS[hint].name} bot comment")
    label_amount = next((amount_in(l, AMOUNT_LABEL) for l in labels if AMOUNT_LABEL.match(l)), None)
    if label_amount is not None and "algora" in found:
        put(found["algora"], label_amount, most=True)

    platform = next((key for key in PLATFORMS if key in found), None)
    if platform is None and (any(BOUNTY_LABEL.search(l) for l in labels) or re.search(r"\bbount(?:y|ies)\b", title, re.I)
                             or BOUNTY_TEXT.search(body)):
        platform = NO_PLATFORM
        promised = amount_in(title, BOUNTY_TEXT) or amount_in(body, BOUNTY_TEXT) or label_amount or amount_in(title)
        found[NO_PLATFORM] = {"amount": None, "sign": "$", "posted": created, "by": author, "evidence": "only the issue text"}
        put(found[NO_PLATFORM], promised)
    entry = found.get(platform or "", {})
    by = entry.get("by") or ""
    return {
        "platform": platform,
        "also": sorted(k for k in found if k != platform),
        "amount": round(entry["amount"], 2) if entry.get("amount") is not None else None,
        "currency": CURRENCIES.get(entry.get("sign") or "$", "USD"),
        "posted": entry.get("posted") or created,
        "posted_by": by,
        "by_maintainer": bool(by) and (by.lower() == owner or _association(by, node) in MAINTAINERS),
        "evidence": entry.get("evidence") or "",
        "attempts": len(attempts),
        "attempts_capped": capped,
        "claims": claims,
        "rewarded": rewarded,
        "ended": ended if platform in ("algora", "issuehunt") else "",
    }


def trusted_text(node: dict, poster: str) -> str:
    """Text by the issue author, the bounty poster and the maintainers, without code blocks and quotes."""
    author = _login(node.get("author")).lower()
    texts = [node.get("title") or "", node.get("body") or ""]
    for c in _comments(node):
        login = _login(c.get("author")).lower()
        if _from_bot(c):
            continue
        if c.get("authorAssociation") in MAINTAINERS or login in (author, (poster or "").lower()):
            texts.append(c.get("body") or "")
    text = re.sub(r"```.*?```|~~~.*?~~~|<!--.*?-->", " ", "\n".join(texts), flags=re.S)
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith(">"))


def judge(item: dict, node: dict, now: datetime) -> dict:
    """The trust verdict for one bounty.

    Returns ``{"verdict": "pass" or "hidden", "reasons", "warnings", "rules"}``.
    For a hidden bounty the reasons are the rules it broke, for one that passes
    they are what was checked. Warnings never hide a bounty.
    """
    failed: List[Tuple[str, str]] = []
    warnings: List[str] = []
    passed: List[str] = []
    platform = item.get("platform")
    info = PLATFORMS.get(platform or "")
    stars = item.get("stars") or 0
    repo_days = age(item.get("repo_created"), now)
    owner_days = age(item.get("owner_created"), now)
    contributors = item.get("contributors")
    labels = item.get("labels") or []

    if platform == NO_PLATFORM:
        failed.append(("no-platform", "The bounty is only promised in the issue text. No bounty platform holds or "
                                      "tracks the money, so nothing makes sure it is paid."))
    elif info and not info.paying:
        failed.append(("unpaid-platform", f"{info.name} {info.note[0].lower()}{info.note[1:]}"))
    elif info:
        passed.append(f"{info.name} recorded it ({item.get('evidence') or 'on the issue'}) and pays {info.funding}.")
    if item.get("rewarded"):
        failed.append(("paid-out", "It was already paid out."))
    elif item.get("ended"):
        failed.append(("ended", f"It looks over: {item['ended']}."))
    if item.get("archived"):
        failed.append(("archived", "The repository is archived, so no fix can be merged."))
    if item.get("locked"):
        failed.append(("locked", "The issue is locked."))
    if repo_days is not None and repo_days < RULES["min_repo_days"]:
        failed.append(("young-repo", f"The repository is only {span(repo_days)} old."))
    if stars < RULES["min_stars"]:
        failed.append(("few-stars", f"The repository has only {stars} {'star' if stars == 1 else 'stars'}."))
    if contributors is not None and contributors < RULES["min_contributors"]:
        failed.append(("few-contributors", f"Only {contributors} {'person has' if contributors == 1 else 'people have'} "
                                           "ever contributed to the repository."))
    if owner_days is not None and owner_days < RULES["min_owner_days"]:
        failed.append(("young-owner", f"The account that owns the repository is only {span(owner_days)} old."))
    if FARM_NAME.search(item.get("repo", "").split("/")[-1]) and (
            (repo_days is not None and repo_days < RULES["farm_days"]) or stars < RULES["farm_stars"]):
        failed.append(("bounty-farm", "The repository exists to hand out bounties, it is not a project people use."))
    if any(AI_ONLY.search(l) for l in labels):
        failed.append(("ai-only", "It is only for AI agents."))

    text = trusted_text(node, item.get("posted_by") or "") if node else ""
    if CONTACT.search(text):
        failed.append(("off-platform", "It asks you to talk on Telegram, WhatsApp, a Discord DM or similar, "
                                       "away from the issue."))
    if WALLET.search(text):
        failed.append(("wallet", "It asks for a wallet address, a seed phrase or a private key."))
    if FEE.search(text):
        failed.append(("fee", "It asks you to pay a fee or a deposit."))
    binary = BINARY.search(text)
    if binary and f"github.com/{item.get('repo', '').lower()}/" not in (binary.group(1) or binary.group(2) or "").lower():
        failed.append(("run-unknown", "It asks you to download and run a file from outside the repository."))
    if CRYPTO.search(text):
        failed.append(("crypto", "It pays in crypto tokens or an airdrop, not in money held by a bounty platform."))

    amount = item.get("amount")
    sign = SIGNS.get(item.get("currency") or "USD", "$")
    easy = any(EASY_LABEL.search(l) for l in labels)
    if amount is not None:
        if amount <= 0:
            failed.append(("amount", "The amount is zero."))
        elif amount >= RULES["big_amount"] and stars < RULES["big_amount_stars"]:
            failed.append(("amount", f"{money_text(amount, sign)} is far more than a project of this size pays for one issue."))
        elif amount >= RULES["easy_amount"] and easy:
            failed.append(("amount", f"{money_text(amount, sign)} for an issue marked as easy is out of proportion."))
        elif amount < 20:
            warnings.append(f"A small reward ({money_text(amount, sign)}).")
    elif platform not in (NO_PLATFORM, None):
        warnings.append("The amount is not on GitHub: check it on the platform.")

    if not failed:
        if item.get("by_maintainer"):
            passed.append("A maintainer of the project posted it.")
        elif item.get("posted_by") and info and info.funding == "when the fix is merged":
            warnings.append("Someone outside the project posted it, and it only pays if the maintainers merge the fix.")
        about = f"The repository has {stars:,} stars"
        if contributors is not None:
            about += f" and {contributors:,} contributors"
        if repo_days is not None:
            about += f", and is {span(repo_days)} old"
        passed.append(about + ".")
        if owner_days is not None:
            passed.append(f"The account that owns it is {span(owner_days)} old.")
        passed.append("Nobody asks for fees, wallets, private chats or downloads.")
    attempts = item.get("attempts") or 0
    if attempts >= RULES["crowded_attempts"]:
        warnings.append(f"{attempts}{'+' if item.get('attempts_capped') else ''} people said they are working on it.")
    open_prs = item.get("open_pr_count", len(item.get("open_prs") or []))
    if open_prs:
        warnings.append(f"{open_prs} open pull {'request is' if open_prs == 1 else 'requests are'} linked to it.")
    if item.get("claims"):
        warnings.append(f"{item['claims']} {'claim' if item['claims'] == 1 else 'claims'} on it so far.")
    posted_days = age(item.get("posted"), now)
    if posted_days is not None and posted_days > RULES["old_days"]:
        warnings.append(f"Posted {span(posted_days)} ago, so ask if it is still wanted.")
    return {
        "verdict": "hidden" if failed else "pass",
        "reasons": [why for _, why in failed] if failed else passed,
        "warnings": warnings,
        "rules": sorted({rule for rule, _ in failed}),
    }


SHOWN_PRS = 5  # open pull requests listed per bounty, the count covers all of them
HIDDEN_KEYS = ("repo", "number", "title", "url", "platform", "platform_name", "amount", "currency", "amount_text",
               "posted", "stars", "repo_created", "owner_created", "labels", "trust")

EARLY_RULES = ("young-repo", "few-stars", "young-owner", "archived", "locked", "bounty-farm", "ai-only")


def base_item(repo: dict, node: dict) -> dict:
    owner = repo.get("owner") or {}
    return {
        "repo": repo.get("nameWithOwner") or "",
        "repo_url": repo.get("url") or "",
        "description": repo.get("description") or "",
        "number": node.get("number"),
        "title": node.get("title") or "",
        "url": node.get("url") or "",
        "labels": _labels(node),
        "created": (node.get("createdAt") or "")[:10],
        "updated": (node.get("updatedAt") or "")[:10],
        "comments": (node.get("comments") or {}).get("totalCount", 0),
        "language": (repo.get("primaryLanguage") or {}).get("name"),
        "stars": repo.get("stargazerCount") or 0,
        "repo_created": (repo.get("createdAt") or "")[:10],
        "archived": bool(repo.get("isArchived")),
        "locked": bool(node.get("locked")),
        "owner": owner.get("login") or "",
        "owner_kind": "organization" if owner.get("__typename") == "Organization" else "user",
        "owner_created": (owner.get("createdAt") or "")[:10],
    }


def check(repo: dict, node: dict, now: datetime, hint: Optional[str] = None, contributors: Optional[int] = None) -> dict:
    """One issue as a report item, with its bounty and the trust verdict."""
    item = base_item(repo, node)
    item["contributors"] = contributors
    item.update(detect(node, hint))
    item["platform_name"] = platform_name(item["platform"])
    item["amount_text"] = money_text(item["amount"], SIGNS.get(item["currency"], "$"))
    issue = to_issue(node, item["repo"])
    prs = [{"number": p["number"], "url": p["url"], "draft": p["draft"]}
           for p in issue.get("prs") or [] if p.get("state") == "OPEN" and p.get("same_repo")]
    item["open_pr_count"] = len(prs)
    item["open_prs"] = prs[:SHOWN_PRS]
    item["trust"] = judge(item, node, now)
    if item["trust"]["verdict"] == "pass":
        item["difficulty"] = assess(issue, now)
    return item


def platform_name(key: Optional[str]) -> str:
    if key == NO_PLATFORM:
        return "no platform"
    return PLATFORMS[key].name if key in PLATFORMS else "unknown"


def search_issues(client: Client, query: str, limit: int) -> List[dict]:
    nodes: List[dict] = []
    after = None
    while len(nodes) < limit:
        data, errors = client.graphql(SEARCH_QUERY, {"q": query, "n": min(50, limit - len(nodes)), "after": after})
        search = data.get("search")
        if errors and not search:
            raise GitHubError(errors[0].get("message", "search failed"))
        nodes += [n for n in (search or {}).get("nodes") or [] if n and n.get("url")]
        info = (search or {}).get("pageInfo") or {}
        if not info.get("hasNextPage") or not info.get("endCursor"):
            break
        after = info["endCursor"]
    return nodes[:limit]


def read_details(client: Client, ids: List[str]) -> Dict[str, dict]:
    """Issues with their comments and linked pull requests, ten per call."""
    found: Dict[str, dict] = {}
    for start in range(0, len(ids), 10):
        try:
            data, _ = client.graphql(DETAIL_QUERY, {"ids": ids[start:start + 10]})
        except GitHubError:
            continue
        for node in data.get("nodes") or []:
            if node and node.get("id"):
                found[node["id"]] = node
    return found


def count_contributors(client: Client, repo: str) -> Optional[int]:
    try:
        return client.count(f"/repos/{repo}/contributors?per_page=1&anon=1")
    except GitHubError:
        return None  # GitHub does not count the contributors of very large repositories


def collect(client: Client, options: Optional[dict] = None, progress: Optional[Callable[[str], None]] = None) -> dict:
    """Search GitHub for open bounties, check every one of them and build the report."""
    options = dict(options or {})
    now = options.get("now") or datetime.now(timezone.utc)
    wanted = set(options.get("platforms") or [])
    jobs = max(1, options.get("jobs", 4))
    say = progress or (lambda message: None)

    found: Dict[str, Tuple[dict, Optional[str]]] = {}
    for platform, query, limit in SEARCHES:
        say(query)
        try:
            nodes = search_issues(client, f"{query} {OPEN_ONLY}", limit)
        except GitHubError as error:
            say(f"search failed: {error}")
            continue
        hint = platform if BOT_SEARCH.match(query) else None
        for node in nodes:
            repo = node.get("repository") or {}
            if node.get("closed") or repo.get("isFork"):
                continue
            if node["id"] not in found or (hint and not found[node["id"]][1]):
                found[node["id"]] = (repo, hint)

    say(f"comments of {len(found)} issues")
    nodes = read_details(client, list(found))

    # The rules about the repository need no more calls, so the contributors
    # are only counted for the repositories that pass them.
    needed = set()
    for key, (repo, hint) in found.items():
        if key in nodes:
            first = judge(base_item(repo, nodes[key]), {}, now)
            if not any(rule in EARLY_RULES for rule in first["rules"]):
                needed.add(repo.get("nameWithOwner") or "")
    names = sorted(needed)
    say(f"contributors of {len(names)} repositories")
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        counts = dict(zip(names, pool.map(lambda r: count_contributors(client, r), names)))

    shown: List[dict] = []
    hidden: List[dict] = []
    for key, (repo, hint) in found.items():
        if key not in nodes:
            continue
        item = check(repo, nodes[key], now, hint, counts.get(repo.get("nameWithOwner") or ""))
        if item["platform"] is None or (wanted and item["platform"] not in wanted):
            continue
        (shown if item["trust"]["verdict"] == "pass" else hidden).append(item)
    if options.get("min_amount"):
        shown = [i for i in shown if (i.get("amount") or 0) >= options["min_amount"]]

    names = sorted({i["repo"] for i in shown})
    say(f"AI policy of {len(names)} projects")

    def policy(repo: str) -> Tuple[str, dict]:
        try:
            return repo, repo_policy(client, repo, options.get("follow_links", True))
        except GitHubError:
            return repo, {"label": "none", "title": "No AI policy found", "meaning": "", "evidence": [],
                          "files_checked": [], "note": "the policy files could not be read"}

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        policies = dict(pool.map(policy, names))
    skip = set(options.get("skip_policy") or [])
    for item in shown:
        item["policy"] = policies.get(item["repo"])
    shown = [i for i in shown if (i.get("policy") or {}).get("label") not in skip]
    return build_report(shown, hidden, now, options.get("preset"))


def build_report(shown: List[dict], hidden: List[dict], now: datetime, preset: Optional[str] = None) -> dict:
    shown = sorted(shown, key=lambda i: (-(i.get("amount") or 0), i.get("attempts", 0), i["url"]))
    # the biggest promises first: they are the ones worth knowing to stay away from
    hidden = sorted(hidden, key=lambda i: (-(i.get("amount") or 0), i["repo"].lower(), i.get("number") or 0))
    hidden = [{key: item.get(key) for key in HIDDEN_KEYS} for item in hidden]
    rules: Dict[str, int] = {}
    for item in hidden:
        for rule in item["trust"]["rules"]:
            rules[rule] = rules.get(rule, 0) + 1
    platforms: Dict[str, int] = {}
    for item in shown:
        platforms[item["platform"]] = platforms.get(item["platform"], 0) + 1
    return {
        "tool": f"fixhunt {__version__}",
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "open bounties on GitHub issues",
        "preset": preset,
        "kind": "bounties",
        "platforms": [p.to_dict() for p in PLATFORMS.values()],
        "rules": dict(RULES),
        "totals": {
            "found": len(shown) + len(hidden),
            "shown": len(shown),
            "hidden": len(hidden),
            "amount": round(sum(i.get("amount") or 0 for i in shown), 2),
            "by_platform": dict(sorted(platforms.items(), key=lambda kv: (-kv[1], kv[0]))),
            "hidden_by_rule": dict(sorted(rules.items(), key=lambda kv: (-kv[1], kv[0]))),
        },
        "bounties": shown,
        "hidden": hidden,
    }
