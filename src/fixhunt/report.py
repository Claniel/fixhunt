"""Turn a scan report into a terminal table, Markdown or a static web page."""

from __future__ import annotations

import html
import json
import os
import sys
import textwrap
from typing import Dict, List, Optional

from . import bounty_report, web
from .difficulty import LEVELS
from .policy import LABELS, ORDER

COLORS = {
    "forbids": "31",
    "disclosure": "33",
    "conditions": "36",
    "agents": "32",
    "mentions": "35",
    "none": "37",
}

HIDDEN_WORDS = {
    "has open PR": ("has an open PR", "have an open PR"),
    "has patch": ("has a patch or linked fix", "have a patch or linked fix"),
    "other difficulty": ("has another difficulty", "have another difficulty"),
    "claimed": ("is claimed", "are claimed"),
    "assigned": ("is assigned", "are assigned"),
    "not a fixable bug": ("is not a bug report", "are not bug reports"),
    "closed off by labels": ("is closed off by labels", "are closed off by labels"),
    "locked": ("is locked", "are locked"),
    "below minimum score": ("scored below the minimum", "scored below the minimum"),
    "archived repository": ("is in an archived repo", "are in an archived repo"),
    "skipped by AI policy filter": ("skipped by your AI policy filter", "skipped by your AI policy filter"),
    "project takes no outside pull requests": (
        "is in a project that takes no outside pull requests",
        "are in a project that takes no outside pull requests",
    ),
}


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def hidden_text(hidden: Dict[str, int]) -> str:
    parts = []
    for key, count in sorted(hidden.items(), key=lambda kv: -kv[1]):
        one, many = HIDDEN_WORDS.get(key, (key, key))
        parts.append(f"{count} {one if count == 1 else many}")
    return ", ".join(parts)


LEVEL_COLORS = {"easy": "32", "normal": "33", "hard": "31"}


def ref(issue: dict) -> str:
    return issue.get("ref") or f"#{issue.get('number')}"


def level_of(issue: dict) -> str:
    return (issue.get("difficulty") or {}).get("level") or "normal"


def level_text(issue: dict) -> str:
    difficulty = issue.get("difficulty") or {}
    return level_of(issue) + ("" if difficulty.get("explicit") else "?")


def where(r: dict) -> str:
    """Host for projects outside github.com."""
    return "" if r.get("source", "github") == "github" else r.get("host", "")


def health_text(health: Optional[dict]) -> str:
    if not health:
        return ""
    what = health.get("what", "PRs")
    if health.get("outside_prs_90d") is not None:
        return (
            f"Outside {what} merged in 90 days: {health.get('outside_prs_90d', 0)}"
            f" by {_plural(health.get('outside_authors') or 0, 'person', 'people')}"
            f" (all merged: {health.get('merged_prs_90d', 0)})"
        )
    merged = health.get("merged_prs_90d", 0)
    more = "+" if merged and merged >= 100 else ""
    return f"{what} merged in 90 days: {merged}{more} by {_plural(health.get('authors') or 0, 'person', 'people')}"


def _people(people: List[str], shown: int, link: bool = False) -> str:
    def name(login: str) -> str:
        return f'<a href="https://github.com/{_e(login)}">@{_e(login)}</a>' if link else "@" + login

    more = f" and {len(people) - shown} more" if len(people) > shown else ""
    return ", ".join(name(p) for p in people[:shown]) + more


def via_text(r: dict, shown: int = 3, link: bool = False) -> str:
    """Who led to a project found through people: who worked on it, and who starred it."""
    parts = []
    if r.get("via"):
        parts.append(f"Found through {_people(r['via'], shown, link)}")
    if r.get("starred_by"):
        parts.append(f"{'starred' if parts else 'Starred'} by {_people(r['starred_by'], shown, link)}")
    return ", ".join(parts)


def stars(n: Optional[int]) -> str:
    n = n or 0
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def sort_repos(repos: List[dict]) -> List[dict]:
    rank = {name: i for i, name in enumerate(ORDER)}

    def key(r: dict):
        best = max((i["score"] for i in r.get("issues") or []), default=-1)
        return (1 if r.get("error") else 0, -best, rank.get((r.get("policy") or {}).get("label"), 9), r.get("repo", "").lower())

    return sorted(repos, key=key)


def policy_source(policy: dict) -> str:
    evidence = policy.get("evidence") or []
    if not evidence:
        checked = policy.get("files_checked") or []
        if checked:
            return f"checked {', '.join(checked)}"
        return "no repository files on this tracker, curated list checked" if policy.get("note") else "no contribution docs found"
    first = evidence[0]
    return first["file"] if not first.get("line") else f"{first['file']} line {first['line']}"


# Terminal ----------------------------------------------------------------


def to_terminal(report: dict, top: int = 5, color: Optional[bool] = None, width: int = 100) -> str:
    if report.get("kind") == "bounties":
        return bounty_report.to_terminal(report, color=color)
    if color is None:
        color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")

    def paint(text: str, code: str) -> str:
        return f"\033[{code}m{text}\033[0m" if color else text

    lines = []
    totals = report.get("totals", {})
    lines.append(
        paint(
            f"{report['tool']} · {_plural(totals.get('repos', 0), 'project', 'projects')} · "
            f"{_plural(totals.get('candidates', 0), 'issue', 'issues')} worth a look · {report['generated'][:10]}",
            "1",
        )
    )
    for repo in sort_repos(report["repos"]):
        lines.append("")
        if repo.get("error"):
            lines.append(paint(f"▸ {repo['repo']}", "1") + paint(f"  could not scan: {repo['error']}", "31"))
            continue
        star = f"★ {stars(repo.get('stars'))}" if repo.get("stars") is not None else ""
        meta = " · ".join(x for x in (where(repo), star, repo.get("language") or "") if x)
        lines.append(paint(f"▸ {repo['repo']}", "1") + f"  {meta}" + ("  (archived)" if repo.get("archived") else ""))
        policy = repo.get("policy") or {}
        label = policy.get("label", "none")
        lines.append(f"  AI policy  {paint(LABELS[label][0], COLORS[label] + ';1')}  ({policy_source(policy)})")
        evidence = [e for e in policy.get("evidence") or [] if e["signal"] == label and (e.get("line") or e.get("curated"))]
        if evidence:
            quote = textwrap.shorten(evidence[0]["text"], width - 6, placeholder="…")
            lines.append(paint(f"    “{quote}”", "2"))
            if evidence[0].get("curated") and evidence[0].get("url"):
                lines.append(paint(f"    {evidence[0]['url']}", "2"))
        health = health_text(repo.get("health"))
        if health:
            lines.append(f"  {health}")
        if repo.get("via") or repo.get("starred_by"):
            lines.append(paint(f"  {via_text(repo)}", "2"))
        issues = repo.get("issues") or []
        for issue in issues[:top]:
            level = level_text(issue)
            title = textwrap.shorten(issue["title"], width - 26, placeholder="…")
            lines.append(
                f"  {paint(str(issue['score']).rjust(3), '1')}  {paint(level.ljust(7), LEVEL_COLORS[level_of(issue)])}"
                f" {ref(issue)}  {title}"
            )
            why = " · ".join(issue["reasons"][:5])
            if issue["flags"]:
                why = " · ".join(issue["flags"]) + (" · " + why if why else "")
            hint = (issue.get("difficulty") or {}).get("reasons") or []
            if hint:
                why += f" · {level_of(issue)}: " + ", ".join(hint[:2])
            lines.append(textwrap.indent(textwrap.fill(why, width - 10), " " * 9))
            lines.append(paint(f"         {issue['url']}", "2"))
        if len(issues) > top:
            lines.append(f"  … and {len(issues) - top} more")
        if not issues:
            lines.append("  No open bug looks ready to pick up.")
        if repo.get("hidden"):
            lines.append(paint(f"  hidden: {hidden_text(repo['hidden'])}", "2"))
        for caveat in repo.get("caveats") or []:
            lines.append(paint(f"  note: {caveat}", "2"))
    lines.append("")
    lines.append(
        paint(
            "Difficulty with a ? is estimated by fixhunt; without it the project set it. "
            "Check every label yourself before you start. Use --include-taken to see claimed issues.",
            "2",
        )
    )
    return "\n".join(lines)


# Markdown ----------------------------------------------------------------


def _title(r: dict) -> str:
    host = where(r)
    return f"{r['repo']} ({host})" if host else r["repo"]


def _md(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def to_markdown(report: dict, top: int = 10) -> str:
    if report.get("kind") == "bounties":
        return bounty_report.to_markdown(report)
    out = [
        "# fixhunt report",
        "",
        f"Generated {report['generated'][:10]} by {report['tool']} for {report.get('source', 'a custom list')}. "
        f"{_plural(report['totals']['candidates'], 'issue', 'issues')} worth a look in "
        f"{_plural(report['totals']['repos'], 'project', 'projects')}.",
        "",
        "Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.",
        "",
        "Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, "
        "keyword or tag.",
        "",
        "| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |",
        "|---|---|---|---|---|---|",
    ]
    repos = sort_repos(report["repos"])
    for r in repos:
        if r.get("error"):
            out.append(f"| [{_md(r['repo'])}]({r['url']}) | could not scan | | | | |")
            continue
        label = (r.get("policy") or {}).get("label", "none")
        anchor = "".join(c for c in _title(r).lower().replace(" ", "-") if c.isalnum() or c in "-_")
        health = r.get("health") or {}
        outside = health.get("outside_prs_90d")
        merged = "" if not health else (str(outside) if outside is not None else f"{health.get('merged_prs_90d', 0)} (all)")
        levels = [sum(1 for i in r.get("issues") or [] if level_of(i) == level) for level in LEVELS]
        out.append(f"| [{_md(_title(r))}](#{anchor}) | {LABELS[label][0]} | {merged} | " + " | ".join(map(str, levels)) + " |")
    for r in repos:
        if r.get("error"):
            continue
        policy = r.get("policy") or {}
        label = policy.get("label", "none")
        out += ["", f"## {_title(r)}", ""]
        if r.get("via") or r.get("starred_by"):
            out += [_md(via_text(r, shown=10)) + ".", ""]
        out += [f"**AI policy: {LABELS[label][0].lower()}.** {LABELS[label][1]}", ""]
        for e in [e for e in policy.get("evidence") or [] if e["signal"] == label][:2]:
            place = e["file"] + (f" line {e['line']}" if e.get("line") else "")
            link = f"[{place}]({e['url']})" if e.get("url") else place
            out.append(f"> {_md(e['text'])}  ")
            out.append(f"> from {link}")
            out.append("")
        issues = r.get("issues") or []
        if issues:
            out += ["| Score | Difficulty | Issue | Why |", "|---|---|---|---|"]
            for i in issues[:top]:
                why = ", ".join(i["flags"] + i["reasons"][:4])
                hint = ", ".join(((i.get("difficulty") or {}).get("reasons") or [])[:2])
                out.append(
                    f"| {i['score']} | {level_text(i)}{(' (' + _md(hint) + ')') if hint else ''} | "
                    f"[{_md(ref(i))} {_md(i['title'])}]({i['url']}) | {_md(why)} |"
                )
        else:
            out.append("No open bug looks ready to pick up.")
        if r.get("hidden"):
            out += ["", f"Hidden: {hidden_text(r['hidden'])}."]
        for caveat in r.get("caveats") or []:
            out += ["", f"Note: {caveat}."]
    out.append("")
    return "\n".join(out)


# Web page ----------------------------------------------------------------

def _e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def long_date(stamp: str) -> str:
    """2026-12-21 as 21 December 2026."""
    months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December")
    try:
        year, month, day = (int(x) for x in stamp[:10].split("-"))
        return f"{day} {months[month - 1]} {year}"
    except (ValueError, IndexError):
        return stamp[:10]


def _policy_details(policy: dict) -> str:
    label = policy.get("label", "none")
    evidence = policy.get("evidence") or []
    if not evidence:
        checked = ", ".join(policy.get("files_checked") or []) or policy.get("note") or "no contribution docs found"
        return f'<details class="why"><summary>What was checked</summary><p class="quote">{_e(checked)}</p></details>'
    quotes = []
    for item in evidence[:4]:
        place = item["file"] + (f" line {item['line']}" if item.get("line") else "")
        link = f'<a href="{_e(item["url"])}">{_e(place)}</a>' if item.get("url") else _e(place)
        tag = '<span class="tag">curated</span>' if item.get("curated") else ""
        quotes.append(
            f'<blockquote class="quote"><span class="policy {_e(item["signal"])}">{_e(LABELS[item["signal"]][0])}</span>'
            f'<p>{_e(item["text"])}</p><span class="source">{link}{tag}</span></blockquote>'
        )
    return f'<details class="why"><summary>Why “{_e(LABELS[label][0])}”</summary>{"".join(quotes)}</details>'


def _facts(r: dict) -> str:
    facts = []
    if r.get("stars") is not None:
        facts.append(f'<li title="{_e(r.get("stars"))} stars">{web.ICONS["star"]}{_e(stars(r.get("stars")))}</li>')
    if r.get("language"):
        facts.append(f"<li>{_e(r['language'])}</li>")
    if where(r):
        facts.append(f'<li class="host">{_e(where(r))}</li>')
    if r.get("archived"):
        facts.append("<li>archived</li>")
    return f'<ul class="facts">{"".join(facts)}</ul>' if facts else ""


def _issue_row(i: dict, index: int) -> str:
    difficulty = i.get("difficulty") or {}
    level = level_of(i)
    how = "set by the project" if difficulty.get("explicit") else "estimated by fixhunt"
    hint = f"{level}, {how}: " + "; ".join(difficulty.get("reasons") or [])
    est = "" if difficulty.get("explicit") else " est"
    extra = " extra" if index >= web.FIRST else ""
    flags = "".join(f'<span class="flag">{_e(f)}</span>, ' for f in i["flags"])
    labels = " ".join(i.get("labels") or []).lower()
    return (
        f'<li class="issue lvl-{_e(level)}{est}{extra}" data-difficulty="{_e(level)}" data-labels="{_e(labels)}">'
        f'<span class="score" title="Score {_e(i["score"])} out of 100">{_e(i["score"])}</span>'
        f'<div><a class="issue-title" href="{_e(i["url"])}"><span class="ref">{_e(ref(i))}</span>{_e(i["title"])}</a>'
        f'<p class="reasons">{flags}{_e(", ".join(i["reasons"][:6]))}</p></div>'
        f'<span class="lvl {_e(level)}{est}" title="{_e(hint)}">{_e(level_text(i))}</span></li>'
    )


def _repo_card(r: dict, top: Optional[int]) -> str:
    policy = r.get("policy") or {}
    label = policy.get("label", "none")
    owner, _, name = r["repo"].rpartition("/")
    shown_name = f"{_e(owner)}/<b>{_e(name)}</b>" if owner else f"<b>{_e(name)}</b>"
    parts = [
        f'<article class="card" data-lang="{_e((r.get("language") or "").lower())}" data-policy="{_e(label)}" '
        f'data-source="{_e(r.get("source", "github"))}">',
        '<div class="card-head">',
        f'<h2><a href="{_e(r["url"])}">{shown_name}</a></h2>',
        f'<span class="policy {_e(label)}" title="{_e(LABELS[label][1])}">{_e(LABELS[label][0])}</span>',
        "</div>",
        _facts(r),
    ]
    if r.get("description"):
        parts.append(f'<p class="desc">{_e(r["description"])}</p>')
    facts = [health_text(r.get("health")), f"{r.get('open_issues', 0)} open issues"]
    parts.append(f'<p class="meta">{_e(". ".join(f for f in facts if f))}.</p>')
    if r.get("via") or r.get("starred_by"):
        parts.append(f'<p class="meta via">{via_text(r, shown=5, link=True)}.</p>')
    parts.append(_policy_details(policy))
    issues = (r.get("issues") or [])[:top]
    if issues:
        parts.append('<ol class="issues">')
        parts += [_issue_row(i, n) for n, i in enumerate(issues)]
        parts.append("</ol>")
        more = len(issues) - web.FIRST
        if more > 0:
            label_more = f"Show {more} more {'bug' if more == 1 else 'bugs'}"
            parts.append(
                f'<button class="more" type="button" aria-expanded="false" data-label="{_e(label_more)}">{_e(label_more)}</button>'
            )
    else:
        parts.append('<p class="none-ready">No open bug looks ready to pick up right now.</p>')
    if r.get("hidden"):
        parts.append(f'<p class="note">Not shown: {_e(hidden_text(r["hidden"]))}.</p>')
    for caveat in r.get("caveats") or []:
        parts.append(f'<p class="note">Note: {_e(caveat)}.</p>')
    parts.append("</article>")
    return "\n".join(parts)


def to_html(
    report: dict,
    top: Optional[int] = None,
    title: Optional[str] = None,
    root: Optional[str] = None,
    in_site: Optional[bool] = None,
    with_font: bool = True,
) -> str:
    """The web page for a scan report.

    ``root`` is the way from the page to the site root ("" or "../"), and
    ``in_site`` says whether the page sits in the multi page site, so the
    navigation can use relative links.
    """
    if report.get("kind") == "bounties":
        return bounty_report.to_html(report, root=root, in_site=in_site, with_font=with_font, title=title)
    preset = report.get("preset")
    page = web.page_for(preset) or web.GENERIC
    if root is None:
        root = "../" if page.path else ""
    if in_site is None:
        in_site = page is not web.GENERIC
    repos = [r for r in sort_repos(report["repos"]) if not r.get("error")]
    policies: Dict[str, int] = {}
    languages: Dict[str, int] = {}
    sources: Dict[str, int] = {}
    for r in repos:
        label = (r.get("policy") or {}).get("label", "none")
        policies[label] = policies.get(label, 0) + 1
        if r.get("language"):
            languages[r["language"]] = languages.get(r["language"], 0) + 1
        sources[r.get("source", "github")] = sources.get(r.get("source", "github"), 0) + 1
    shown = [i for r in repos for i in (r.get("issues") or [])[:top]]  # top=None shows every issue
    levels = {level: sum(1 for i in shown if level_of(i) == level) for level in LEVELS}
    allowed = sum(policies.get(k, 0) for k in ("disclosure", "conditions", "agents"))
    version = report["tool"].split(" ")[-1]
    generated = report.get("generated") or ""

    hero = (
        '<section class="hero"><div>'
        f"<h1>{_e(page.h1)}</h1>"
        f'<p class="lead">{_e(page.lead)}</p>'
        f'<p class="stats"><strong>{len(shown)}</strong> {"bug" if len(shown) == 1 else "bugs"} ready to pick up in '
        f'<strong>{len(repos)}</strong> {"project" if len(repos) == 1 else "projects"}. '
        f'<strong>{allowed}</strong> of the projects allow AI help, some with rules. '
        f'Updated <time datetime="{_e(generated)}">{_e(long_date(generated))}</time>.</p>'
        "</div>"
        + web.how_to(
            [
                "Narrow the list: pick a difficulty, a language or an AI policy, or search for a word.",
                "Open a bug and read all of it, every comment and the project's contribution guide.",
                "Reproduce it, fix it and test it. Say in the pull request how you tested.",
            ],
            "A solid edge on a bug means the project set its difficulty. A dashed edge and a ? mean fixhunt estimated "
            "it, so hover it to see why.",
        )
        + "</section>"
    )
    pickers = []
    if len(languages) > 1:
        pickers.append(web.select("language", "Language", "Every language",
                                  [(k.lower(), f"{k} ({n})") for k, n in sorted(languages.items(), key=lambda kv: (-kv[1], kv[0]))]))
    pickers.append(web.select("policy", "AI policy", "Any AI policy", web.policy_options(policies)))
    if len(sources) > 1:
        pickers.append(web.select("source", "Tracker", "Every tracker",
                                  [(k, f"{web.SOURCE_NAMES.get(k, k)} ({n})") for k, n in sorted(sources.items(), key=lambda kv: -kv[1])]))
    pickers.append('<button class="reset" type="button" hidden>Clear filters</button>')
    filters = (
        '<form class="filters" role="search" aria-label="Filter the bugs">'
        + web.search_html("Search projects, bugs and labels")
        + web.levels_html(levels, len(shown))
        + f'<div class="pickers">{"".join(pickers)}</div></form>'
    )
    body = [
        filters,
        f'<p class="count" aria-live="polite" data-count>Showing <strong data-n>{len(shown)}</strong> '
        f'<span data-u>{"bug" if len(shown) == 1 else "bugs"}</span> in <strong data-m>{len(repos)}</strong> '
        f'<span data-p>{"project" if len(repos) == 1 else "projects"}</span>.</p>',
        '<div id="results" class="results" data-unit="bugs" data-unit-one="bug">',
        "\n".join(_repo_card(r, top) for r in repos),
        "</div>",
        '<div class="empty" data-empty hidden><p>No bug matches these filters.</p>'
        '<button type="button">Clear the filters</button></div>',
        web.legend_html(),
    ]
    return web.layout(
        preset=preset,
        page=page,
        hero=hero,
        body="\n".join(body),
        generated=generated,
        version=version,
        root=root,
        in_site=in_site,
        with_font=with_font,
        json_ld=web.json_ld(page, generated, in_site),
        title=title,
    )


def site_position(report: dict, folder: str):
    """Where a page sits: (way to the site root, whether it is part of the site)."""
    page = web.page_for(report.get("preset"))
    if page is None:
        return "", False
    if not page.path:
        return "", True
    if os.path.basename(os.path.normpath(folder)) == page.path.strip("/"):
        return "../", True
    return "", False

def to_json(report: dict) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False) + "\n"


def write_site(report: dict, folder: str) -> bool:
    """Write index.html, report.json and report.md, and the font next to them.

    Returns False and leaves the files alone when nothing but the date changed,
    so a daily job only commits real changes.
    """
    root, in_site = site_position(report, folder)
    if report.get("kind") == "bounties":
        return bounty_report.write_site(report, folder, root, in_site)
    os.makedirs(folder, exist_ok=True)
    web.write_assets(os.path.normpath(os.path.join(folder, root)))

    def page(data: dict) -> str:
        return to_html(data, root=root, in_site=in_site)

    path = os.path.join(folder, "report.json")
    try:
        with open(path, encoding="utf-8") as fh:
            old = json.load(fh)
        same = {**old, "generated": "", "tool": ""} == {**report, "generated": "", "tool": ""}
        if same:
            # the data is the same, but the page may look different in a newer version
            dated = {**report, "generated": old.get("generated"), "tool": old.get("tool")}
            with open(os.path.join(folder, "index.html"), encoding="utf-8") as fh:
                same = fh.read() == page(dated)
        if same:
            return False
    except (OSError, ValueError):
        pass
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(to_json(report))
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page(report))
    with open(os.path.join(folder, "report.md"), "w", encoding="utf-8") as fh:
        fh.write(to_markdown(report))
    return True
