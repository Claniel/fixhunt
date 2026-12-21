"""Read a project's contribution docs and work out what it says about AI help.

The result is a best guess with evidence. Every label comes with the lines that
caused it, so a person can open the file and check before relying on it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Tuple

LABELS: Dict[str, Tuple[str, str]] = {
    "forbids": (
        "Forbids AI",
        "The project asks for contributions made without AI tools.",
    ),
    "disclosure": (
        "AI disclosure required",
        "AI help is allowed, but you have to say how much of the work it did.",
    ),
    "conditions": (
        "AI allowed with rules",
        "AI help is allowed if you review, understand and test the work yourself.",
    ),
    "agents": (
        "Has agent instructions",
        "The project ships instructions for coding agents, so AI help is expected there.",
    ),
    "mentions": (
        "Mentions AI",
        "AI is mentioned, but no clear rule was found. Read the lines below.",
    ),
    "none": (
        "No AI policy found",
        "Nothing about AI was found in the contribution docs. Read them anyway.",
    ),
}

# strongest first: the first label with evidence wins
ORDER = ["forbids", "disclosure", "conditions", "agents", "mentions", "none"]

# Files that hold instructions for coding agents. Their presence alone says the
# maintainers expect AI tools to work on the code.
AGENT_FILES = re.compile(
    r"^(?:agents?|claude|gemini|copilot-instructions)\.md$|^\.(?:cursorrules|windsurfrules|clinerules)$",
    re.I,
)

# Files worth reading for a policy, matched on the file name.
POLICY_FILES = re.compile(
    r"^(?:contributing|ai[_-]?policy|ai|llms?[_-]?policy|generative[_-]?ai|"
    r"pull_request_template|agents?|claude|gemini|copilot-instructions)"
    r"(?:\.(?:md|markdown|rst|txt|adoc))?$|^\.(?:cursorrules|windsurfrules|clinerules)$",
    re.I,
)

# "AI" must be its own word written in capitals, so "maintain", "email",
# "AIR" and "Daily" never count.
AI_UPPER = re.compile(r"(?<![A-Za-z0-9_])(?:AI|A\.I\.|LLMs?|GenAI)(?![A-Za-z0-9_])")
AI_WORDS = re.compile(
    r"\b(?:artificial intelligence|large language models?|language models?|chat ?gpt|"
    r"openai|copilot|claude|gemini|codex|generative|machine[- ]generated|"
    r"vibe[- ]?cod(?:e|ed|ing)|coding (?:agents?|assistants?)|"
    r"ai[- ](?:generated|assisted|written|authored|tools?|toolsets?|agents?|co-?authors?|"
    r"models?|policy|usage|disclosure|code|contributions?|slop))\b",
    re.I,
)

# "mob AI" in a Minecraft project is about game logic, not about how code is written.
GAME_AI = re.compile(
    r"\b(?:mob|mobs|entity|entities|villagers?|npcs?|monsters?|creatures?|enemy|enemies|"
    r"pathfinding|pathfinder|goals?|game|bot)\s+AI\b|"
    r"\bAI\s+(?:goals?|pathfinding|behaviou?rs?|navigation|targets?|tasks?|ticks?|selectors?)\b",
    re.I,
)

FORBID = [
    re.compile(p, re.I)
    for p in (
        r"\b(?:have|has|did|do|does)\s+not\s+(?:\w+ly\s+)?(?:use|used|relied on|been using)\b",
        r"\b(?:not|never)\s+(?:been\s+|be\s+)?(?:written|generated|created|produced|made|assisted|designed|coded)\s+(?:by|with|using)\b",
        r"\b(?:do not|don't|does not|doesn't|will not|won't|no longer)\s+(?:accept|allow|permit|merge|welcome|take)\b",
        r"\b(?:must|may|shall)\s+not\s+(?:be\s+)?(?:use|used|submit|submitted|open|opened|contain|include|written|generated|created|made|committed|contributed|merged|included)\b",
        r"\b(?:not|never)\s+(?:be\s+)?(?:accepted|allowed|permitted|authori[sz]ed|welcome|welcomed|merged|tolerated)\b",
        r"\b(?:is|are|be)\s+(?:strictly\s+)?(?:prohibited|forbidden|banned|disallowed)\b",
        r"\b(?:ban|bans|banned|prohibit|prohibits|forbid|forbids)\b",
        r"\bwill\s+be\s+(?:closed|rejected|banned|blocked)\b",
        r"\bno\s+(?:AI|LLMs?)(?:[- ](?:generated|written|assisted|authored))?\s+(?:code|contributions?|pull requests?|PRs?|patches|submissions|content|commits)\b",
        r"\bzero tolerance\b",
    )
]

# A ban has to be about the work itself. "Do not use AI to talk to us" is a
# rule about conversation, not a ban on AI written code.
WORK = re.compile(
    r"\b(?:code|coded|coding|contribut\w*|pull requests?|PRs?|patch(?:es)?|commit(?:s|ted)?|"
    r"submissions?|changes|merge requests?|MRs?|content|(?:any|the|such|these|those|your|their|creative)\s+works?)\b",
    re.I,
)
DECLARATION = re.compile(r"\bI (?:declare|confirm|certify)\b[^.]*\b(?:have|has|did) not\b", re.I)

REFERS_BACK = re.compile(r"\b(?:such|these|those|this kind|that kind)\b", re.I)

# Sentences that sound like a ban but say the opposite.
NOT_A_BAN = re.compile(
    r"\b(?:no|not a|not any)\s+(?:hard\s+|strict\s+)?(?:rule|ban|prohibition)\b|"
    r"\bnot\s+(?:prohibited|forbidden|banned|disallowed)\b|"
    r"\b(?:don't|do not|doesn't|does not|won't|will not)\s+(?:ban|forbid|prohibit)\b",
    re.I,
)

# A ban on misuse ("excessive use of misused AI", "don't mainly use AI") is a
# rule about how to use it, not a ban.
# "partially or fully" widens a ban instead of narrowing it.
ANY_AMOUNT = re.compile(
    r"\b(?:partially or (?:fully|entirely|wholly)|(?:fully|entirely|wholly) or partially|in whole or in part|"
    r"in part or in whole|in any (?:part|amount|form|way))\b",
    re.I,
)
QUALIFIED = re.compile(
    r"\b(?:excessive\w*|misus\w*|abus\w*|low[- ]effort|unreviewed|untested|unverified|blind(?:ly)?|"
    r"spam\w*|purely|mainly|mostly|primarily|entirely|fully|wholesale|on (?:its|their) own|"
    r"without (?:review|reviewing|testing|understanding|checking))\b",
    re.I,
)

# Telling us is optional, so it is not a disclosure rule.
OPTIONAL = re.compile(r"\b(?:feel free|optional\w*|no need|don't have to|do not have to|not required)\b", re.I)

DISCLOSE = re.compile(
    r"\b(?:disclos\w*|declare|declaration|mention (?:it|that|this|which|how|whether|if)|"
    r"say so|let us know|tell us|note (?:it|that|this|which)|"
    r"state (?:it|that|which|clearly|how|whether)|indicate\w*|be transparent|transparen\w*|"
    r"percentage|percent|tick the box|check the box|label (?:it|your|the))\b|"
    r"\b(?:add|include|put|write|append)\b[^.]*\b(?:PR|pull request|commit|merge request)\s+"
    r"(?:description|message|body|title)\b",
    re.I,
)

CONDITIONS = re.compile(
    r"\b(?:own words|review(?:ed|ing)?|understand\w*|explain\w*|vet(?:ted)?|verif\w*|"
    r"validat\w*|responsib\w*|accountab\w*|human|tested|test it|test them|thoroughly|"
    r"read it|carefully|same standards?|welcome|allowed|permitted|by all means|"
    r"feel free|you may use|you can use|can use|encourage\w*|pro-AI|requirements?|"
    r"must provide|evidence|justif\w*|until|unless|only if|stand behind)\b",
    re.I,
)

CONTEXT = re.compile(
    r"\b(?:contribut\w*|pull requests?|PRs?|patch(?:es)?|submi\w*|generated|tools?|"
    r"toolsets?|assist\w*|polic(?:y|ies)|disclos\w*|written|write|writing|authored|"
    r"agents?|co-?authors?|output|prompt\w*)\b",
    re.I,
)

# A heading starts an AI section only when it is about AI rules, like "Use of
# AI tools" or "AI", not a file title like "Copilot instructions for X".
POLICY_HEADING = re.compile(
    r"\b(?:polic(?:y|ies)|contribut\w*|usage|use|using|tools?|generated|assist\w*|disclos\w*|"
    r"guidelines?|rules?|code)\b",
    re.I,
)
NEGATIVE_HEADING = re.compile(r"^\W*(?:don'?t|do not|avoid|never|please don'?t)\b", re.I)

HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*)$")
BULLET = re.compile(r"^\s*(?:>\s*)*(?:[-*+]\s+|\d+[.)]\s+)?(?:\[[ xX]\]\s*)?")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'(\[])")


@dataclass
class Evidence:
    file: str
    line: int
    text: str
    signal: str
    url: Optional[str] = None
    curated: bool = False

    def to_dict(self) -> dict:
        data = {
            "file": self.file,
            "line": self.line,
            "text": self.text,
            "signal": self.signal,
            "url": self.url,
        }
        if self.curated:
            data["curated"] = True
        return data


# A project that says it takes no code from outside at all. Conditional rules
# ("no pull requests without an issue") must not match, so the sentence has to
# end right after the noun.
CLOSED = [
    re.compile(
        r"\b(?:do|does|will|can|are|is)(?: not|n'?t)\s+(?:currently\s+)?(?:accept(?:ing)?|take|taking|merge|merging)\s+"
        r"(?:any\s+)?(?:external|outside|third[- ]party|community|unsolicited|public)?\s*(?:code\s+)?"
        r"(?:contributions|pull requests|PRs|patches)"
        r"(?:\s+(?:or|and)\s+(?:code\s+)?(?:contributions|pull requests|PRs|patches))?"
        r"(?=\s*(?:[.!;]|\*\*|$|,?\s+(?:at this time|at the moment|right now|currently)\b))",
        re.I,
    ),
    re.compile(r"\b(?:code\s+)?contributions\s+(?:are|is)\s+(?:by|on an?)\s+invitation[- ]only\b", re.I),
]


def closed_to_outside(files: Dict[str, str], urls: Optional[Dict[str, str]] = None) -> Optional[Evidence]:
    """The first sentence saying the project takes no outside code at all, if any."""
    urls = urls or {}
    for path in sorted(files):
        for number, sentence, _ in _sentences(files[path] or ""):
            if any(p.search(sentence) for p in CLOSED):
                url = urls.get(path)
                line_url = f"{url}#L{number}" if url and ("/blob/" in url or "/src/branch/" in url) else url
                return Evidence(path, number, _shorten(sentence), "closed", line_url)
    return None


@dataclass
class Policy:
    label: str
    evidence: List[Evidence] = field(default_factory=list)
    files_checked: List[str] = field(default_factory=list)
    closed: Optional[Evidence] = None

    @property
    def title(self) -> str:
        return LABELS[self.label][0]

    @property
    def meaning(self) -> str:
        return LABELS[self.label][1]

    def to_dict(self) -> dict:
        return {
            "label": self.label,
            "title": self.title,
            "meaning": self.meaning,
            "evidence": [e.to_dict() for e in self.evidence],
            "files_checked": list(self.files_checked),
            **({"closed": self.closed.to_dict()} if self.closed else {}),
        }


def mentions_ai(text: str) -> bool:
    """True when the text talks about AI tools (not about mob AI in a game)."""
    cleaned = GAME_AI.sub(" ", text)
    return bool(AI_UPPER.search(cleaned) or AI_WORDS.search(cleaned))


# Bold or italic words: "do **not** accept" reads as "do not accept".
EMPHASIS = re.compile(r"(\*\*|__|\*)(?=\S)(.+?)(?<=\S)\1")


def _clean(line: str) -> str:
    line = re.sub(r"<!--|--!?>", " ", line)
    line = BULLET.sub("", line, count=1)
    line = EMPHASIS.sub(r"\2", line)
    return line.strip().strip("*_").strip()


LIST_START = re.compile(r"^\s*(?:>\s*)*(?:[-*+]\s+|\d+[.)]\s+|\|)")


def _paragraphs(text: str) -> Iterable[Tuple[List[Tuple[int, str]], Optional[int], Optional[str]]]:
    """Group wrapped lines into paragraphs.

    Yields (lines, heading level, heading text). For a heading, lines is a
    single entry and the level is set. Lines inside code blocks are skipped.
    """
    block: List[Tuple[int, str]] = []
    in_code = False
    for number, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if stripped.startswith(("```", "~~~")):
            in_code = not in_code
            if block:
                yield block, None, None
                block = []
            continue
        if in_code:
            continue
        heading = HEADING.match(raw)
        if heading:
            if block:
                yield block, None, None
                block = []
            level = len(stripped) - len(stripped.lstrip("#"))
            yield [(number, heading.group(1))], level, heading.group(1)
            continue
        if not stripped or LIST_START.match(raw):
            if block:
                yield block, None, None
                block = []
            if not stripped:
                continue
        block.append((number, raw))
    if block:
        yield block, None, None


def _ai_heading(title: str) -> bool:
    if not mentions_ai(title):
        return False
    words = re.findall(r"[A-Za-z][\w-]*", title)
    return len(words) <= 2 or bool(POLICY_HEADING.search(title))


def _sentences(text: str) -> Iterable[Tuple[int, str, bool]]:
    """Yield (line number, sentence, under an AI heading) for every sentence.

    List items under a "Don't" heading are read as "Do not ...".
    """
    ai_section = False
    heading_level = 0
    negative = False
    for block, level, title in _paragraphs(text):
        if level is not None:
            title = title or ""
            if _ai_heading(title):
                ai_section, heading_level = True, level
            elif ai_section and level <= heading_level:
                ai_section = False
            negative = bool(NEGATIVE_HEADING.match(title))
            yield block[0][0], _clean(title), ai_section
            continue
        joined = ""
        starts: List[Tuple[int, int]] = []  # (offset in joined text, line number)
        for number, raw in block:
            piece = _clean(raw)
            if not piece:
                continue
            if joined:
                joined += " "
            starts.append((len(joined), number))
            joined += piece
        offset = 0
        for sentence in SENTENCE_END.split(joined):
            position = joined.find(sentence, offset)
            offset = position + len(sentence) if position >= 0 else offset
            line = starts[0][1] if starts else 0
            for begin, number in starts:
                if begin <= max(position, 0):
                    line = number
            sentence = sentence.strip()
            if sentence:
                if negative and LIST_START.match(block[0][1]):
                    sentence = "Do not " + sentence.lstrip(". …").lstrip()
                yield line, sentence, ai_section


def _signal(sentence: str, ai_context: bool) -> Optional[str]:
    """Return the strongest signal in one sentence, or None."""
    talks_ai = mentions_ai(sentence)
    if not talks_ai and not ai_context:
        return None
    # Under an AI heading a ban must still point at AI ("such contributions"),
    # so "PRs that are rubbish will be rejected" is not read as a ban on AI.
    about_ai = talks_ai or bool(REFERS_BACK.search(sentence))
    if (
        about_ai
        and not NOT_A_BAN.search(sentence)
        and (WORK.search(sentence) or DECLARATION.search(sentence))
        and any(p.search(sentence) for p in FORBID)
    ):
        qualified = QUALIFIED.search(ANY_AMOUNT.sub(" ", sentence))
        return "conditions" if qualified else "forbids"
    if DISCLOSE.search(sentence) and not OPTIONAL.search(sentence):
        return "disclosure"
    if CONDITIONS.search(sentence):
        return "conditions"
    if talks_ai and (CONTEXT.search(sentence) or ai_context):
        return "mentions"
    return None


def scan_text(path: str, text: str, url: Optional[str] = None) -> List[Evidence]:
    """Find every sentence in one file that says something about AI help."""
    found: List[Evidence] = []
    for number, sentence, ai_context in _sentences(text):
        signal = _signal(sentence, ai_context)
        if signal:
            line_url = f"{url}#L{number}" if url and ("/blob/" in url or "/src/branch/" in url) else url
            found.append(Evidence(path, number, _shorten(sentence), signal, line_url))
    return found


def _shorten(text: str, limit: int = 240) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def classify(files: Dict[str, str], urls: Optional[Dict[str, str]] = None, curated=()) -> Policy:
    """Classify a project from its policy files.

    ``files`` maps a path (or a URL for pages outside GitHub) to its text.
    ``urls`` optionally maps the same keys to a link a person can open.
    ``curated`` holds project wide policies from :mod:`fixhunt.curated`.
    """
    urls = urls or {}
    evidence: List[Evidence] = []
    for entry in curated:
        for quote in entry.quotes:
            evidence.append(Evidence(f"{entry.project} policy (curated)", 0, quote, entry.label, entry.url, True))
    agent_files: List[str] = []
    for path, text in files.items():
        name = path.rsplit("/", 1)[-1]
        if AGENT_FILES.match(name):
            agent_files.append(path)
        evidence.extend(scan_text(path, text or "", urls.get(path)))

    for path in agent_files:
        evidence.append(Evidence(path, 0, f"{path} gives instructions to coding agents", "agents", urls.get(path)))

    label = "none"
    for candidate in ORDER[:-1]:
        if any(e.signal == candidate for e in evidence):
            label = candidate
            break

    rank = {name: i for i, name in enumerate(ORDER)}
    # strongest signal first, and a full sentence before a bare heading
    evidence.sort(key=lambda e: (rank[e.signal], not e.curated, len(e.text.split()) < 6, e.file, e.line))
    unique: List[Evidence] = []
    seen = set()
    for e in evidence:
        key = (e.file, e.line, e.signal, e.text)
        if key not in seen:
            seen.add(key)
            unique.append(e)
    checked = sorted(files) + [e.url for e in curated if e.url not in files]
    return Policy(label, unique[:10], checked, closed_to_outside(files, urls))


def is_policy_file(name: str) -> bool:
    return bool(POLICY_FILES.match(name))


def is_agent_file(name: str) -> bool:
    return bool(AGENT_FILES.match(name))


LINK = re.compile(r"https?://[^\s)<>\]\"'`]+")


def policy_links(text: str, limit: int = 2) -> List[str]:
    """Links in a contributing file that probably lead to the real guidelines."""
    links: List[str] = []
    for match in LINK.finditer(text or ""):
        url = match.group(0).rstrip(".,;:")
        low = url.lower()
        if not re.search(r"contribut|ai[-_]?policy|/ai(?:[/.#]|$)|llm|guideline", low):
            continue
        if re.search(r"\.(?:png|jpe?g|gif|svg|webp)(?:\?|$)", low):
            continue
        if url not in links:
            links.append(url)
        if len(links) >= limit:
            break
    return links


def html_to_text(page: str) -> str:
    """Turn an HTML page into plain text with markdown style headings."""
    import html as htmllib

    page = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer)\b.*?</\1>", " ", page)
    page = re.sub(r"(?is)<h([1-6])\b[^>]*>(.*?)</h\1>", lambda m: "\n" + "#" * int(m.group(1)) + " " + re.sub(r"<[^>]+>", " ", m.group(2)) + "\n", page)
    page = re.sub(r"(?i)<br\s*/?>|</(?:p|li|div|tr|section|article|blockquote|pre|ul|ol)>", "\n", page)
    page = re.sub(r"(?i)<li\b[^>]*>", "\n- ", page)
    page = re.sub(r"<[^>]+>", " ", page)
    page = htmllib.unescape(page)
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in page.splitlines()]
    return "\n".join(line for line in lines if line)
