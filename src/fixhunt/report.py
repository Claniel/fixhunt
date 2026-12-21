"""Turn a scan report into a terminal table, Markdown or a static web page."""

from __future__ import annotations

import html
import json
import os
import sys
import textwrap
from typing import Dict, List, Optional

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

PAGES = {
    "minecraft": (
        "fixhunt: Minecraft plugin bugs worth fixing",
        "Open bugs in popular Minecraft plugins that look ready to fix, scored, sorted by difficulty and explained, "
        "with what each project says about using AI tools.",
    ),
    "newcomers": (
        "fixhunt: newcomer friendly bugs outside GitHub",
        "Open bugs from newcomer friendly projects on GitLab, Codeberg, Bugzilla, Jira and Launchpad, "
        "scored, sorted by difficulty and explained, with each project's AI policy.",
    ),
    "popular": (
        "fixhunt: bugs in popular projects that ask for help",
        "Open bugs in well known projects whose maintainers label issues as help wanted, across ten languages, "
        "scored, sorted by difficulty and explained, with what each project says about using AI tools.",
    ),
    "people": (
        "fixhunt: bugs in projects found through people",
        "Open bugs in the projects of people that well known open source maintainers follow, found by walking "
        "who follows whom, scored, sorted by difficulty and explained, with what each project says about AI tools.",
    ),
}
NAV = (
    ("minecraft", "Minecraft plugins", ""),
    ("newcomers", "Newcomer bugs outside GitHub", "newcomers/"),
    ("popular", "Popular projects asking for help", "popular/"),
    ("people", "Found through people", "people/"),
)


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

STYLE = """
:root { --bg:#0d1117; --panel:#161b22; --line:#30363d; --text:#e6edf3; --muted:#8b949e; --accent:#7ee787; --link:#58a6ff;
  --forbids:#f85149; --disclosure:#d29922; --conditions:#39c5cf; --agents:#3fb950; --mentions:#bc8cff; --none:#8b949e; }
@media (prefers-color-scheme: light) { :root { --bg:#f6f8fa; --panel:#ffffff; --line:#d0d7de; --text:#1f2328; --muted:#59636e;
  --link:#0969da; --accent:#1a7f37; --forbids:#cf222e; --disclosure:#9a6700; --conditions:#1b7c83; --agents:#1a7f37;
  --mentions:#8250df; --none:#59636e; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--text); font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
a { color:var(--link); text-decoration:none; } a:hover { text-decoration:underline; }
header { padding:48px 20px 24px; text-align:center; }
header h1 { margin:0; font-size:44px; letter-spacing:-1px; }
header h1 span { color:var(--accent); }
header p { margin:10px auto 0; max-width:720px; color:var(--muted); font-size:17px; }
.stats { display:flex; gap:12px; justify-content:center; flex-wrap:wrap; margin-top:22px; }
.stat { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:10px 18px; min-width:130px; }
.stat b { display:block; font-size:24px; } .stat small { color:var(--muted); }
main { max-width:1000px; margin:0 auto; padding:0 16px 60px; }
.tools { position:sticky; top:0; z-index:2; background:var(--bg); padding:12px 0; display:flex; gap:8px; flex-wrap:wrap;
  align-items:center; border-bottom:1px solid var(--line); margin-bottom:18px; }
.tools input { flex:1 1 220px; padding:9px 12px; border-radius:8px; border:1px solid var(--line); background:var(--panel);
  color:var(--text); font:inherit; }
.chip { border:1px solid var(--line); background:var(--panel); border-radius:999px; padding:6px 12px; font:inherit;
  font-size:13px; cursor:pointer; }
.chip[aria-pressed="false"] { opacity:.4; }
@media (max-width: 640px) { .tools { position:static; } }
.repo { background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:18px 20px; margin:0 0 16px; }
.repo h2 { margin:0; font-size:19px; display:flex; gap:10px; align-items:baseline; flex-wrap:wrap; }
.repo h2 small { color:var(--muted); font-weight:400; font-size:13px; }
.desc { color:var(--muted); margin:4px 0 10px; font-size:14px; }
.badge { display:inline-block; border-radius:999px; padding:2px 10px; font-size:12px; font-weight:600; border:1px solid currentColor; }
.forbids { color:var(--forbids); } .disclosure { color:var(--disclosure); } .conditions { color:var(--conditions); }
.agents { color:var(--agents); } .mentions { color:var(--mentions); } .none { color:var(--none); }
.meta { color:var(--muted); font-size:13px; margin:6px 0 0; }
details { margin:8px 0 0; font-size:13px; } summary { cursor:pointer; color:var(--muted); }
blockquote { margin:8px 0; padding:6px 12px; border-left:3px solid var(--line); color:var(--text); }
ol { list-style:none; padding:0; margin:14px 0 0; }
li.issue { display:grid; grid-template-columns:44px 1fr; gap:10px; padding:10px 0; border-top:1px solid var(--line); }
.score { font-weight:700; font-size:18px; text-align:center; border-radius:10px; padding:4px 0; background:var(--bg);
  border:1px solid var(--line); align-self:start; }
.why { color:var(--muted); font-size:13px; }
.flag { color:var(--disclosure); font-weight:600; }
.hidden { color:var(--muted); font-size:13px; margin-top:8px; }
.empty { color:var(--muted); font-size:14px; margin-top:10px; }
.note { background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:16px 20px; margin:0 0 20px; font-size:14px; }
.note h3 { margin:0 0 6px; font-size:15px; }
.legend { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:8px 16px; margin-top:10px; }
.legend div { color:var(--muted); }
footer { text-align:center; color:var(--muted); font-size:13px; padding:20px; }
nav.pages { display:flex; gap:8px; justify-content:center; flex-wrap:wrap; margin-top:18px; }
nav.pages a { border:1px solid var(--line); border-radius:999px; padding:6px 14px; font-size:14px; color:var(--text); }
nav.pages a[aria-current="page"] { border-color:var(--accent); color:var(--accent); font-weight:600; }
.tabs { display:flex; gap:6px; flex-wrap:wrap; width:100%; }
.tab { border:1px solid var(--line); background:var(--panel); color:var(--text); border-radius:10px; padding:7px 14px;
  font:inherit; font-size:14px; cursor:pointer; }
.tab[aria-selected="true"] { border-color:var(--accent); box-shadow:inset 0 -2px 0 var(--accent); font-weight:600; }
.tab b { font-weight:600; color:var(--muted); margin-left:4px; }
.lvl { display:inline-block; border-radius:6px; padding:0 7px; font-size:12px; font-weight:600; margin-right:6px;
  border:1px solid currentColor; vertical-align:1px; }
.lvl.est { border-style:dashed; }
.lvl.easy { color:var(--agents); } .lvl.normal { color:var(--disclosure); } .lvl.hard { color:var(--forbids); }
.host { font-size:12px; color:var(--muted); border:1px solid var(--line); border-radius:6px; padding:0 6px; }
.curated { font-size:11px; color:var(--muted); border:1px dashed var(--line); border-radius:6px; padding:0 5px; margin-left:4px; }
"""

SCRIPT = """
(() => {
  const q = document.getElementById('q');
  const chips = [...document.querySelectorAll('.chip')];
  const tabs = [...document.querySelectorAll('.tab')];
  const repos = [...document.querySelectorAll('.repo')];
  let level = (location.hash.match(/^#(easy|normal|hard)$/) || [])[1] || 'all';
  function apply() {
    const on = new Set(chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.dataset.label));
    const term = q.value.trim().toLowerCase();
    tabs.forEach(t => t.setAttribute('aria-selected', String(t.dataset.level === level)));
    for (const repo of repos) {
      let shown = 0;
      const repoMatch = repo.dataset.name.includes(term);
      for (const li of repo.querySelectorAll('li.issue')) {
        const ok = (!term || repoMatch || li.dataset.title.includes(term)) && (level === 'all' || li.dataset.difficulty === level);
        li.hidden = !ok; if (ok) shown++;
      }
      repo.hidden = !on.has(repo.dataset.label) || ((term || level !== 'all') && shown === 0);
    }
  }
  chips.forEach(c => c.addEventListener('click', () => {
    c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); apply();
  }));
  tabs.forEach(t => t.addEventListener('click', () => {
    level = t.dataset.level;
    history.replaceState(null, '', level === 'all' ? location.pathname : '#' + level);
    apply();
  }));
  q.addEventListener('input', apply);
  apply();
})();
"""


def _e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def _repo_block(r: dict, top: Optional[int]) -> str:
    policy = r.get("policy") or {}
    label = policy.get("label", "none")
    meta = []
    if where(r):
        meta.append(f'<span class="host">{_e(where(r))}</span>')
    if r.get("stars") is not None:
        meta.append(f"★ {_e(stars(r.get('stars')))}")
    if r.get("language"):
        meta.append(_e(r["language"]))
    parts = [
        f'<section class="repo" data-label="{_e(label)}" data-name="{_e(_title(r).lower())}">',
        f'<h2><a href="{_e(r["url"])}">{_e(r["repo"])}</a> <small>{" · ".join(meta)}</small>'
        f' <span class="badge {_e(label)}" title="{_e(LABELS[label][1])}">{_e(LABELS[label][0])}</span></h2>',
    ]
    if r.get("description"):
        parts.append(f'<div class="desc">{_e(r["description"])}</div>')
    facts = [health_text(r.get("health")), f"{r.get('open_issues', 0)} open issues"]
    parts.append(f'<div class="meta">{_e(" · ".join(f for f in facts if f))}</div>')
    if r.get("via") or r.get("starred_by"):
        parts.append(f'<div class="meta via">{via_text(r, shown=5, link=True)}</div>')
    evidence = policy.get("evidence") or []
    if evidence:
        quotes = []
        for e in evidence[:4]:
            place = e["file"] + (f" line {e['line']}" if e.get("line") else "")
            link = f'<a href="{_e(e["url"])}">{_e(place)}</a>' if e.get("url") else _e(place)
            tag = '<span class="curated">curated</span>' if e.get("curated") else ""
            quotes.append(
                f'<blockquote><span class="badge {_e(e["signal"])}">{_e(LABELS[e["signal"]][0])}</span> '
                f'{_e(e["text"])}<br>{link}{tag}</blockquote>'
            )
        parts.append(f'<details><summary>Why “{_e(LABELS[label][0])}”</summary>{"".join(quotes)}</details>')
    else:
        checked = ", ".join(policy.get("files_checked") or []) or policy.get("note") or "no contribution docs found"
        parts.append(f"<details><summary>What was checked</summary><p>{_e(checked)}</p></details>")
    issues = r.get("issues") or []
    if issues:
        parts.append("<ol>")
        for i in issues[:top]:
            flags = "".join(f'<span class="flag">{_e(f)}</span> · ' for f in i["flags"])
            difficulty = i.get("difficulty") or {}
            level = level_of(i)
            how = "set by the project" if difficulty.get("explicit") else "estimated by fixhunt"
            hint = f"{level}, {how}: " + "; ".join(difficulty.get("reasons") or [])
            est = "" if difficulty.get("explicit") else " est"
            parts.append(
                f'<li class="issue" data-title="{_e(i["title"].lower())}" data-difficulty="{_e(level)}">'
                f'<div class="score" title="score out of 100">{_e(i["score"])}</div>'
                f'<div><span class="lvl {_e(level)}{est}" title="{_e(hint)}">{_e(level_text(i))}</span>'
                f'<a href="{_e(i["url"])}">{_e(ref(i))} {_e(i["title"])}</a>'
                f'<div class="why">{flags}{_e(" · ".join(i["reasons"][:6]))}</div></div></li>'
            )
        parts.append("</ol>")
    else:
        parts.append('<div class="empty">No open bug looks ready to pick up right now.</div>')
    if r.get("hidden"):
        parts.append(f'<div class="hidden">Not shown: {_e(hidden_text(r["hidden"]))}.</div>')
    for caveat in r.get("caveats") or []:
        parts.append(f'<div class="hidden">Note: {_e(caveat)}.</div>')
    parts.append("</section>")
    return "\n".join(parts)


def _nav(preset: Optional[str]) -> str:
    if preset not in dict((p, 1) for p, _, _ in NAV):
        return ""
    base = "../" if dict((p, path) for p, _, path in NAV)[preset] else ""
    links = []
    for name, text, path in NAV:
        current = ' aria-current="page"' if name == preset else ""
        links.append(f'<a href="{_e(base + path) or "./"}"{current}>{_e(text)}</a>')
    return f'<nav class="pages">{"".join(links)}</nav>'


def to_html(report: dict, top: Optional[int] = None, title: Optional[str] = None) -> str:
    preset = report.get("preset")
    page_title, lead = PAGES.get(preset, ("fixhunt: bugs worth fixing", "Open bugs that look ready to fix, scored, "
                                          "sorted by difficulty and explained, with what each project says about AI tools."))
    title = title or page_title
    repos = [r for r in sort_repos(report["repos"]) if not r.get("error")]
    counts: Dict[str, int] = {}
    for r in repos:
        label = (r.get("policy") or {}).get("label", "none")
        counts[label] = counts.get(label, 0) + 1
    chips = "\n".join(
        f'<button class="chip {k}" data-label="{k}" aria-pressed="true">{_e(LABELS[k][0])} ({counts[k]})</button>'
        for k in ORDER
        if counts.get(k)
    )
    legend = "".join(f'<div><span class="badge {k}">{_e(LABELS[k][0])}</span> {_e(LABELS[k][1])}</div>' for k in ORDER)
    shown = [i for r in repos for i in (r.get("issues") or [])[:top]]  # top=None shows every issue
    tab_counts = {level: sum(1 for i in shown if level_of(i) == level) for level in LEVELS}
    tabs = f'<button class="tab" data-level="all" aria-selected="true">All<b>{len(shown)}</b></button>' + "".join(
        f'<button class="tab" data-level="{level}" aria-selected="false">{level.title()}<b>{tab_counts[level]}</b></button>'
        for level in LEVELS
    )
    allowed = sum(counts.get(k, 0) for k in ("disclosure", "conditions", "agents"))
    version = report["tool"].split(" ")[-1]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_e(title)}</title>
<meta name="description" content="{_e(lead)}">
<meta property="og:title" content="{_e(title)}">
<meta property="og:description" content="{_e(lead)}">
<meta name="color-scheme" content="dark light">
<style>{STYLE}</style>
</head>
<body>
<header>
<h1>fix<span>hunt</span></h1>
<p>{_e(lead)}</p>
<div class="stats">
<div class="stat"><b>{_e(report["totals"]["candidates"])}</b><small>issues worth a look</small></div>
<div class="stat"><b>{_e(report["totals"]["repos"])}</b><small>projects scanned</small></div>
<div class="stat"><b>{_e(allowed)}</b><small>allow AI help</small></div>
<div class="stat"><b>{_e(report["generated"][:10])}</b><small>last updated</small></div>
</div>
{_nav(preset)}
</header>
<main>
<div class="note">
<h3>Read this first</h3>
Scores and labels are a starting point, not a verdict. Before you start, read the issue and the project's
contribution guide, reproduce the bug and test your fix. One real fix beats ten claims.
Difficulty with a solid border was set by the project. A dashed border and a ? mean fixhunt estimated it from the
report, so hover it to see why.
<div class="legend">{legend}</div>
</div>
<div class="tools">
<div class="tabs" role="tablist" aria-label="Difficulty">{tabs}</div>
<input id="q" type="search" placeholder="Filter by project or issue title" aria-label="Filter">
{chips}
</div>
{"".join(_repo_block(r, top) for r in repos)}
</main>
<footer>Made with <a href="https://github.com/Claniel/fixhunt">fixhunt</a> {_e(version)}. Refreshed every day.
<a href="report.json">report.json</a> · <a href="report.md">report.md</a></footer>
<script>{SCRIPT}</script>
</body>
</html>
"""


def to_json(report: dict) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False) + "\n"


def write_site(report: dict, folder: str) -> bool:
    """Write index.html, report.json and report.md.

    Returns False and leaves the files alone when nothing but the date changed,
    so a daily job only commits real changes.
    """
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "report.json")
    try:
        with open(path, encoding="utf-8") as fh:
            old = json.load(fh)
        same = {**old, "generated": "", "tool": ""} == {**report, "generated": "", "tool": ""}
        if same:
            # the data is the same, but the page may look different in a newer version
            dated = {**report, "generated": old.get("generated"), "tool": old.get("tool")}
            with open(os.path.join(folder, "index.html"), encoding="utf-8") as fh:
                same = fh.read() == to_html(dated)
        if same:
            return False
    except (OSError, ValueError):
        pass
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(to_json(report))
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(to_html(report))
    with open(os.path.join(folder, "report.md"), "w", encoding="utf-8") as fh:
        fh.write(to_markdown(report))
    return True
