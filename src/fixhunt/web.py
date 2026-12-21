"""The web pages: one shared layout for every report page.

Every page is a single HTML file with its style and script inline, locked
down by a Content Security Policy that only allows those exact inline blocks
(by hash) and files from the same site. The only extra file is the font,
which ``write_assets`` copies next to the pages.
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
import os
import shutil
from typing import Dict, List, Optional, Tuple

from .difficulty import LEVELS
from .policy import LABELS, ORDER

SITE_URL = "https://claniel.github.io/fixhunt/"
REPO_URL = "https://github.com/Claniel/fixhunt"
FONT = "atkinson-hyperlegible-next.woff2"
FONT_LICENSE = "OFL-atkinson-hyperlegible-next.txt"
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

# Issues shown per project before "Show more"
FIRST = 5


class Page:
    def __init__(self, path: str, nav: str, title: str, description: str, h1: str, lead: str):
        self.path = path
        self.nav = nav
        self.title = title
        self.description = description
        self.h1 = h1
        self.lead = lead


PAGES: Dict[str, Page] = {
    "minecraft": Page(
        "",
        "Minecraft",
        "Minecraft plugin bugs worth fixing, sorted by difficulty | fixhunt",
        "Open bugs in popular Minecraft server plugins that look ready to fix, scored, sorted into easy, normal and "
        "hard, with what each project says about using AI tools. Updated every day.",
        "Minecraft plugin bugs worth fixing",
        "Open bugs in 30 popular Minecraft server plugins and tools that look ready for a fix. Every bug is scored, "
        "sorted by difficulty and explained, next to what the project says about AI tools.",
    ),
    "newcomers": Page(
        "newcomers/",
        "Newcomers",
        "Good first bugs outside GitHub: GitLab, Codeberg, Bugzilla, Jira | fixhunt",
        "Good first issues and newcomer friendly bugs on GitLab, Codeberg, Bugzilla, Jira and Launchpad, scored, "
        "sorted by difficulty and explained, with each project's AI policy. Updated every day.",
        "Newcomer bugs outside GitHub",
        "Good first bugs from friendly projects on GitLab, Codeberg, Bugzilla, Jira and Launchpad. Every bug is "
        "scored, sorted by difficulty and explained, with each project's AI policy.",
    ),
    "popular": Page(
        "popular/",
        "Popular",
        "Help wanted bugs in popular open source projects | fixhunt",
        "Open bugs in well known open source projects whose maintainers label issues as help wanted, across ten "
        "languages, scored, sorted by difficulty and explained, with each project's AI policy. Updated every day.",
        "Popular projects asking for help",
        "Bugs in well known projects (3000+ stars, ten languages) whose maintainers label issues as help wanted, "
        "found by a fresh GitHub search every day.",
    ),
    "people": Page(
        "people/",
        "People",
        "Open source bugs in projects found through people | fixhunt",
        "Open bugs in the projects that well known open source maintainers lead to through the people they "
        "follow, scored, sorted by difficulty and explained, with each project's AI policy.",
        "Projects found through people",
        "Bugs in the projects that five long time maintainers lead to through the people they follow. Every "
        "project says who led there.",
    ),
    "bounties": Page(
        "bounties/",
        "Bounties",
        "Paid bounties on GitHub issues, with scams filtered out | fixhunt",
        "Open GitHub issues that pay when you fix them, from Algora, Opire, BountyHub, IssueHunt and other bounty "
        "platforms, checked against scam and junk rules, with each project's AI policy. Updated every day.",
        "Paid bounties on GitHub issues",
        "Open issues that pay when you fix them, from bounty platforms that hold or track the money. Every bounty "
        "is checked against scam and junk rules, and the ones that fail are hidden.",
    ),
}
NAV: List[str] = ["minecraft", "newcomers", "popular", "people", "bounties"]

GENERIC = Page(
    "",
    "",
    "Bugs worth fixing | fixhunt",
    "Open bugs that look ready to fix, scored, sorted by difficulty and explained, with what each project says "
    "about AI tools.",
    "Bugs worth fixing",
    "Open bugs that look ready to fix. Every bug is scored, sorted by difficulty and explained, next to what the "
    "project says about AI tools.",
)

SOURCE_NAMES = {
    "github": "GitHub",
    "gitlab": "GitLab",
    "gitea": "Gitea and Forgejo",
    "bugzilla": "Bugzilla",
    "jira": "Jira",
    "launchpad": "Launchpad",
}

ICONS = {
    "mark": '<svg viewBox="0 0 32 32" aria-hidden="true"><circle class="mark-ring" cx="16" cy="16" r="11"/>'
    '<circle class="mark-ring" cx="16" cy="16" r="5"/><circle class="mark-dot" cx="16" cy="16" r="2"/>'
    '<path class="mark-ring" d="M16 1v6M16 25v6M1 16h6M25 16h6"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" '
    'stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.6-4.6"/></svg>',
    "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.8 2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2'
    'l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg>',
    "theme": '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"'
    ' stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9'
    'l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg><svg class="moon" viewBox="0 0 24 24" '
    'aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M20 14.5A8.5 '
    '8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg><svg class="auto" viewBox="0 0 24 24" aria-hidden="true"><circle '
    'cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" '
    'fill="currentColor"/></svg>',
}

FAVICON = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' "
    "fill='%230b6b66'/%3E%3Ccircle cx='16' cy='16' r='9' fill='none' stroke='white' stroke-width='2.5'/%3E"
    "%3Ccircle cx='16' cy='16' r='3' fill='white'/%3E%3C/svg%3E"
)


def e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def read_asset(name: str) -> str:
    with open(os.path.join(ASSETS, name), encoding="utf-8") as fh:
        return fh.read()


def _sha(text: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode() + "'"


def write_assets(site_root: str) -> None:
    """Copy the font (and its license) into ``site_root/assets``."""
    folder = os.path.join(site_root, "assets")
    os.makedirs(folder, exist_ok=True)
    for name in (FONT, FONT_LICENSE):
        target = os.path.join(folder, name)
        source = os.path.join(ASSETS, name)
        try:
            with open(source, "rb") as a, open(target, "rb") as b:
                if a.read() == b.read():
                    continue
        except OSError:
            pass
        shutil.copyfile(source, target)


def page_for(preset: Optional[str]) -> Optional[Page]:
    return PAGES.get(preset or "")


def nav_html(preset: Optional[str], root: str, in_site: bool) -> str:
    links = []
    for name in NAV:
        page = PAGES[name]
        href = (root + page.path or "./") if in_site else SITE_URL + page.path
        current = ' aria-current="page"' if name == preset and in_site else ""
        links.append(f'<li><a href="{e(href)}"{current}>{e(page.nav)}</a></li>')
    return f'<nav class="pages" aria-label="Reports"><ul>{"".join(links)}</ul></nav>'


def layout(
    *,
    preset: Optional[str],
    page: Page,
    hero: str,
    body: str,
    generated: str,
    version: str,
    root: str = "",
    in_site: bool = True,
    with_font: bool = True,
    json_ld: Optional[dict] = None,
    footer_extra: str = "",
    title: Optional[str] = None,
) -> str:
    """Wrap a page body in the shared header, navigation, footer, style and script."""
    css = read_asset("site.css").replace("__FONT__", root + "assets/" + FONT)
    if not with_font:
        start = css.index("@font-face")
        css = css[css.index("}", start) + 1:]
    theme_js = read_asset("theme.js")
    main_js = read_asset("site.js")
    csp = (
        "default-src 'none'; "
        f"script-src {_sha(theme_js)} {_sha(main_js)}; "
        f"style-src {_sha(css)}; "
        "font-src 'self'; img-src 'self' data:; connect-src 'self'; "
        "base-uri 'none'; form-action 'none'"
    )
    title = title or page.title
    canonical = SITE_URL + page.path if in_site and page is not GENERIC else ""
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<meta http-equiv="Content-Security-Policy" content="{e(csp)}">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(page.description)}">',
    ]
    if canonical:
        head.append(f'<link rel="canonical" href="{e(canonical)}">')
    image = SITE_URL + "assets/og.png"
    head += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="fixhunt">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(page.description)}">',
    ]
    if canonical:
        head.append(f'<meta property="og:url" content="{e(canonical)}">')
    head += [
        f'<meta property="og:image" content="{e(image)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="fixhunt: open bugs worth fixing, sorted by difficulty, with each project\'s AI policy">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(page.description)}">',
        f'<meta name="twitter:image" content="{e(image)}">',
        '<meta name="color-scheme" content="light dark">',
        '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f2f5f0">',
        '<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0f221e">',
        f'<link rel="icon" href="{FAVICON}">',
    ]
    if with_font:
        head.append(f'<link rel="preload" href="{e(root)}assets/{FONT}" as="font" type="font/woff2" crossorigin>')
    head.append('<link rel="alternate" type="application/json" href="report.json" title="This report as JSON">')
    head.append(f"<script>{theme_js}</script>")
    head.append(f"<style>{css}</style>")
    if json_ld:
        data = json.dumps(json_ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        head.append(f'<script type="application/ld+json">{data}</script>')
    home = (root or "./") if in_site else SITE_URL
    updated = generated[:10]
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
{chr(10).join(head)}
</head>
<body>
<a class="skip" href="#results">Skip to the results</a>
<header class="top">
<a class="brand" href="{e(home)}" aria-label="fixhunt home">{ICONS["mark"]}<span>fixhunt</span></a>
{nav_html(preset, root, in_site)}
<button class="theme" type="button" data-theme-toggle data-mode="auto" aria-label="Theme: same as your system. Change theme">{ICONS["theme"]}</button>
</header>
<main id="main">
{hero}
{body}
</main>
<footer>
<span>Made with <a href="{REPO_URL}">fixhunt</a> {e(version)}, free and open source.</span>
<span>Updated <time datetime="{e(updated)}">{e(updated)}</time>, refreshed every day.</span>
<span>Data: <a href="report.json">report.json</a>, <a href="report.md">report.md</a></span>
{footer_extra}
</footer>
<script>{main_js}</script>
</body>
</html>
"""


def json_ld(page: Page, generated: str, in_site: bool) -> dict:
    data = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": page.h1,
        "description": page.description,
        "dateModified": generated,
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": "fixhunt", "url": SITE_URL},
        "about": {
            "@type": "SoftwareSourceCode",
            "name": "fixhunt",
            "description": "A command line tool that finds open bugs worth fixing in open source projects, sorts them "
            "by difficulty and reads each project's AI policy.",
            "codeRepository": REPO_URL,
            "programmingLanguage": "Python",
            "license": "https://opensource.org/licenses/MIT",
        },
    }
    if in_site and page is not GENERIC:
        data["url"] = SITE_URL + page.path
    return data


def plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def how_to(steps: List[str], note: str) -> str:
    items = "".join(f"<li>{s}</li>" for s in steps)
    return f'<details class="how" open><summary><h2>How to use this page</h2></summary><ol>{items}</ol><p>{note}</p></details>'


def select(name: str, label: str, all_text: str, options: List[Tuple[str, str]]) -> str:
    opts = [f'<option value="all">{e(all_text)}</option>']
    opts += [f'<option value="{e(v)}">{e(t)}</option>' for v, t in options]
    return (
        f'<label class="picker"><span class="visually-hidden">{e(label)}</span>'
        f'<select name="{e(name)}">{"".join(opts)}</select></label>'
    )


def levels_html(counts: Dict[str, int], total: int) -> str:
    items = [("all", "All", total)] + [(level, level.title(), counts.get(level, 0)) for level in LEVELS]
    return '<fieldset class="levels"><legend>Difficulty</legend>' + "".join(
        f'<label><input type="radio" name="difficulty" value="{v}"{" checked" if v == "all" else ""}>'
        f"<span>{t} <small>{n}</small></span></label>"
        for v, t, n in items
    ) + "</fieldset>"


def search_html(placeholder: str) -> str:
    return (
        f'<label class="search"><span class="visually-hidden">Search</span>{ICONS["search"]}'
        f'<input type="search" name="q" placeholder="{e(placeholder)}" autocomplete="off" spellcheck="false"></label>'
    )


def policy_options(counts: Dict[str, int]) -> List[Tuple[str, str]]:
    return [(k, f"{LABELS[k][0]} ({counts[k]})") for k in ORDER if counts.get(k)]


def legend_html() -> str:
    items = "".join(
        f'<div><dt><span class="policy {k}">{e(LABELS[k][0])}</span></dt><dd>{e(LABELS[k][1])}</dd></div>' for k in ORDER
    )
    return (
        '<section class="legend" aria-labelledby="legend-title"><h2 id="legend-title">What the AI policy labels mean</h2>'
        "<p>fixhunt reads each project's contribution docs and picks the strongest rule it finds about AI tools. "
        "Open the quoted lines to check it yourself: it is a best guess, never a promise.</p>"
        f"<dl>{items}</dl></section>"
    )
