"""Terminal, Markdown and web output for a bounty report (see bounties.py)."""

from __future__ import annotations

import html
import json
import os
import shutil
import textwrap
from typing import Dict, List, Optional

from . import web
from .bounties import PLATFORMS, RULES
from .difficulty import LEVELS
from .policy import LABELS

# What each rule means, in the order the page lists them.
RULE_TEXT = {
    "no-platform": "No bounty platform: the money is only promised in the issue text.",
    "unpaid-platform": "A platform that no longer pays: Bountysource and Polar issue funding.",
    "paid-out": "Already paid out.",
    "ended": "Over: the bounty comment and label are gone, or every backer cancelled.",
    "young-repo": f"A repository younger than {RULES['min_repo_days']} days.",
    "few-stars": f"A repository with fewer than {RULES['min_stars']} stars.",
    "few-contributors": f"A repository with fewer than {RULES['min_contributors']} contributors.",
    "young-owner": f"An owner account younger than {RULES['min_owner_days']} days.",
    "bounty-farm": "A repository made only to hand out bounties, younger than a year or with under "
                   f"{RULES['farm_stars']} stars.",
    "ai-only": "A bounty only for AI agents.",
    "off-platform": "Asks you to talk on Telegram, WhatsApp, a Discord DM or similar.",
    "wallet": "Asks for a wallet address, a seed phrase or a private key.",
    "fee": "Asks you to pay a fee or a deposit.",
    "run-unknown": "Asks you to download and run a file from outside the repository.",
    "crypto": "Pays in crypto tokens or an airdrop.",
    "archived": "An archived repository.",
    "locked": "A locked issue.",
    "amount": f"An amount out of proportion: zero, ${RULES['big_amount']:,} or more in a repository with under "
              f"{RULES['big_amount_stars']} stars, or ${RULES['easy_amount']:,} or more for an easy issue.",
}
SORTS = (("best", "Best first"), ("amount", "Biggest amount"), ("newest", "Newest"), ("attempts", "Fewest attempts"))
AMOUNTS = (0, 50, 100, 250, 500, 1000)


def _e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def _plural(n: int, one: str, many: str) -> str:
    return f"{n:,} {one if n == 1 else many}"


def level(item: dict) -> str:
    return (item.get("difficulty") or {}).get("level") or "normal"


def ready(item: dict) -> bool:
    """Nobody seems close: no open pull request and only a few attempts."""
    return not open_prs(item) and (item.get("attempts") or 0) < RULES["crowded_attempts"]


def best_order(items: List[dict]) -> List[dict]:
    """Bounties nobody is close to first, then the biggest."""
    return sorted(items, key=lambda i: (0 if ready(i) else 1, -(i.get("amount") or 0), i.get("attempts") or 0, i["url"]))


def open_prs(item: dict) -> int:
    return item.get("open_pr_count", len(item.get("open_prs") or []))


def attempts_text(item: dict) -> str:
    n = item.get("attempts") or 0
    plus = "+" if item.get("attempts_capped") and n else ""
    return "no attempts yet" if not n else f"{n}{plus} {'attempt' if n == 1 else 'attempts'}"


def prs_text(item: dict) -> str:
    n = open_prs(item)
    return "no open pull request" if not n else f"{n} open pull {'request' if n == 1 else 'requests'}"


def platform_link(key: str) -> str:
    info = PLATFORMS.get(key)
    return f'<a href="{_e(info.url)}">{_e(info.name)}</a>' if info else "no platform"


def summary(report: dict) -> str:
    totals = report["totals"]
    return (f"{_plural(totals['shown'], 'bounty', 'bounties')} passed the checks, "
            f"{_plural(totals['hidden'], 'was', 'were')} hidden because {'it' if totals['hidden'] == 1 else 'they'} broke a rule.")


def hidden_summary(report: dict, limit: int = 4) -> str:
    rules = report["totals"].get("hidden_by_rule") or {}
    words = {
        "no-platform": "no bounty platform", "few-stars": "too few stars", "bounty-farm": "a bounty farm",
        "young-owner": "a new owner account", "young-repo": "a new repository", "ai-only": "for AI agents only",
        "amount": "an odd amount", "crypto": "paid in crypto tokens", "paid-out": "already paid", "ended": "over", "wallet": "asks for a wallet",
        "fee": "asks for a fee", "off-platform": "asks to chat off GitHub", "run-unknown": "asks to run a download",
        "few-contributors": "too few contributors", "locked": "locked", "archived": "archived",
        "unpaid-platform": "a platform that stopped paying",
    }
    parts = [f"{n:,} {words.get(rule, rule)}" for rule, n in list(rules.items())[:limit]]
    return ", ".join(parts)


# Terminal and Markdown -------------------------------------------------------


def to_terminal(report: dict, color: Optional[bool] = None, width: Optional[int] = None) -> str:
    width = width or min(100, shutil.get_terminal_size((100, 20)).columns)
    lines = [
        f"Paid bounties on GitHub issues ({report['tool']}, {report['generated'][:10]})",
        summary(report),
        "",
    ]
    for item in best_order(report["bounties"]):
        policy = (item.get("policy") or {}).get("label", "none")
        lines.append(f"{item['amount_text']:>10}  {item['repo']}#{item['number']}  {item['platform_name']}, "
                     f"{level(item)}, AI: {LABELS[policy][0]}")
        lines += textwrap.wrap(item["title"], width - 12, initial_indent=" " * 12, subsequent_indent=" " * 12)
        lines.append(" " * 12 + f"posted {item['posted']}, {attempts_text(item)}, {prs_text(item)}")
        for warning in item["trust"]["warnings"]:
            lines += textwrap.wrap(f"! {warning}", width - 12, initial_indent=" " * 12, subsequent_indent=" " * 14)
        lines.append(" " * 12 + item["url"])
        lines.append("")
    if report["hidden"]:
        lines.append(f"Hidden: {hidden_summary(report, limit=8)}. See --json for every reason.")
    lines.append("fixhunt only reads bounties. Read the issue and the platform's rules before you start.")
    return "\n".join(lines)


def _md(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def to_markdown(report: dict, hidden: int = 30) -> str:
    out = [
        "# Paid bounties on GitHub issues",
        "",
        f"{summary(report)} Made by [fixhunt]({web.REPO_URL}) on {report['generated'][:10]}. fixhunt only reads "
        "bounties: read the issue and the platform's rules before you start.",
        "",
        "| Amount | Bounty | Platform | Posted | Attempts | Open PRs | Difficulty | AI policy | Watch out |",
        "| ---: | --- | --- | --- | ---: | ---: | --- | --- | --- |",
    ]
    for item in best_order(report["bounties"]):
        policy = (item.get("policy") or {}).get("label", "none")
        out.append(
            f"| {item['amount_text']} | [{_md(item['repo'])}#{item['number']}]({item['url']}) {_md(item['title'])} "
            f"| {item['platform_name']} | {item['posted']} | {item.get('attempts') or 0} | {open_prs(item)} "
            f"| {level(item)} | {LABELS[policy][0]} | {_md(' '.join(item['trust']['warnings'])) or 'nothing'} |"
        )
    if report["hidden"]:
        out += ["", f"## Hidden ({len(report['hidden'])})", "", f"Most common reasons: {hidden_summary(report, 8)}.", "",
                "| Bounty | Platform | Why it is hidden |", "| --- | --- | --- |"]
        for item in report["hidden"][:hidden]:
            out.append(f"| {_md(item['repo'])}#{item['number']} {_md(item['title'][:80])} | {item['platform_name']} "
                       f"| {_md(' '.join(item['trust']['reasons']))} |")
        if len(report["hidden"]) > hidden:
            out.append(f"\n{len(report['hidden']) - hidden} more are in report.json.")
    return "\n".join(out) + "\n"


# Web page --------------------------------------------------------------------


def _policy(item: dict) -> str:
    from .report import _policy_details

    return _policy_details(item.get("policy") or {"label": "none", "evidence": [], "files_checked": []})


def _card(item: dict) -> str:
    policy = (item.get("policy") or {}).get("label", "none")
    lvl = level(item)
    difficulty = item.get("difficulty") or {}
    est = "" if difficulty.get("explicit") else " est"
    hint = f"{lvl}, {'set by the project' if difficulty.get('explicit') else 'estimated by fixhunt'}: " + "; ".join(
        difficulty.get("reasons") or [])
    owner, _, name = item["repo"].partition("/")
    facts = [
        f'<li title="{_e(item.get("stars"))} stars">{web.ICONS["star"]}{_e(_stars(item.get("stars")))}</li>',
        f"<li>{_e(item['language'])}</li>" if item.get("language") else "",
        f'<li>posted <time datetime="{_e(item["posted"])}">{_e(_short_date(item["posted"]))}</time></li>',
        f"<li>{_e(attempts_text(item))}</li>",
        f'<li class="busy">{_e(prs_text(item))}</li>' if open_prs(item) else f"<li>{_e(prs_text(item))}</li>",
    ]
    warnings = "".join(f"<li>{_e(w)}</li>" for w in item["trust"]["warnings"])
    reasons = "".join(f"<li>{_e(r)}</li>" for r in item["trust"]["reasons"])
    return "\n".join([
        f'<article class="card bounty lvl-{_e(lvl)}{est}" data-difficulty="{_e(lvl)}" data-amount="{_e(item.get("amount") or 0)}" '
        f'data-posted="{_e(item["posted"])}" data-attempts="{_e(item.get("attempts") or 0)}" '
        f'data-lang="{_e((item.get("language") or "").lower())}" data-policy="{_e(policy)}" data-source="{_e(item["platform"])}">',
        f'<div class="prize"><span class="amount">{_e(item["amount_text"])}</span>'
        f'<span class="via">{platform_link(item["platform"])}</span></div>',
        '<div class="bounty-body">',
        f'<h2><a href="{_e(item["url"])}">{_e(item["title"])}</a></h2>',
        f'<p class="where"><a href="{_e(item["repo_url"])}">{_e(owner)}/<b>{_e(name)}</b></a> '
        f'<span class="ref">#{_e(item["number"])}</span></p>',
        f'<ul class="facts">{"".join(f for f in facts if f)}</ul>',
        f'<p class="desc">{_e(item["description"])}</p>' if item.get("description") else "",
        f'<div class="tags"><span class="policy {_e(policy)}" title="{_e(LABELS[policy][1])}">{_e(LABELS[policy][0])}</span>'
        f'<span class="lvl {_e(lvl)}{est}" title="{_e(hint)}">{_e(lvl + ("" if difficulty.get("explicit") else "?"))}</span></div>',
        f'<ul class="warnings">{warnings}</ul>' if warnings else "",
        f'<details class="why trust"><summary>Why it passed the checks</summary><ul class="trust-reasons good">{reasons}</ul></details>',
        _policy(item),
        "</div>",
        "</article>",
    ])


def _hidden_card(item: dict) -> str:
    link = (f'<a href="{_e(item["url"])}" rel="nofollow noopener ugc">{_e(item["title"])}</a>'
            if str(item.get("url", "")).startswith("https://github.com/") else _e(item["title"]))
    facts = ", ".join(x for x in (item["repo"], item["platform_name"], f"posted {item['posted']}" if item.get("posted") else "") if x)
    reasons = "".join(f"<li>{_e(r)}</li>" for r in item["trust"]["reasons"])
    return (f'<article class="card hidden-bounty"><div class="card-head"><h3>{link}</h3>'
            f'<span class="amount{"" if item.get("amount") is not None else " none"}">{_e(item["amount_text"])}</span></div>'
            f'<p class="meta">{_e(facts)}</p>'
            f'<ul class="trust-reasons bad">{reasons}</ul></article>')


def _stars(n: Optional[int]) -> str:
    from .report import stars

    return stars(n)


def _short_date(stamp: str) -> str:
    from .report import long_date

    return long_date(stamp)


def _rules_html(report: dict) -> str:
    counts = report["totals"].get("hidden_by_rule") or {}
    rules = "".join(
        f'<li><span>{_e(text)}</span><small>{counts.get(rule, 0):,} today</small></li>' for rule, text in RULE_TEXT.items()
    )
    platforms = "".join(
        f'<li><a href="{_e(p.url)}">{_e(p.name)}</a>: {_e(p.note)}</li>' for p in PLATFORMS.values()
    )
    return (
        '<section class="legend rules" aria-labelledby="rules-title"><h2 id="rules-title">How fixhunt checks a bounty</h2>'
        "<p>A bounty is hidden when it breaks any of these rules. The rules about scams read only what the issue author, "
        "the person who posted the bounty and the maintainers wrote, so a warning someone else posts does not count "
        "against a bounty.</p>"
        f'<ul class="rule-list">{rules}</ul>'
        "<p>Many attempts, open pull requests, claims and old bounties do not hide anything, but they are shown on the "
        "bounty so you can judge it.</p>"
        '<h3>The platforms</h3><ul class="platform-list">' + platforms + "</ul></section>"
    )


def to_html(report: dict, root: Optional[str] = None, in_site: Optional[bool] = None, with_font: bool = True,
            title: Optional[str] = None) -> str:
    page = web.PAGES["bounties"]
    if root is None:
        root = "../"
    if in_site is None:
        in_site = True
    items = best_order(report["bounties"])
    generated = report.get("generated") or ""
    version = report["tool"].split(" ")[-1]
    totals = report["totals"]
    policies: Dict[str, int] = {}
    languages: Dict[str, int] = {}
    platforms: Dict[str, int] = {}
    for item in items:
        label = (item.get("policy") or {}).get("label", "none")
        policies[label] = policies.get(label, 0) + 1
        if item.get("language"):
            languages[item["language"]] = languages.get(item["language"], 0) + 1
        platforms[item["platform"]] = platforms.get(item["platform"], 0) + 1
    levels = {lvl: sum(1 for i in items if level(i) == lvl) for lvl in LEVELS}
    amount = sum(i.get("amount") or 0 for i in items if i.get("currency", "USD") == "USD")
    hero = (
        '<section class="hero"><div>'
        f"<h1>{_e(page.h1)}</h1>"
        f'<p class="lead">{_e(page.lead)}</p>'
        f'<p class="stats"><strong>{len(items):,}</strong> {"bounty" if len(items) == 1 else "bounties"} worth '
        f'<strong>${amount:,.0f}</strong> passed the checks, from <strong>{len(platforms)}</strong> '
        f'{"platform" if len(platforms) == 1 else "platforms"}. <strong>{totals["hidden"]:,}</strong> more '
        f'{"was hidden because it" if totals["hidden"] == 1 else "were hidden because they"} broke a scam or junk rule. '
        f'Updated <time datetime="{_e(generated)}">{_e(_short_date(generated))}</time>.</p>'
        "</div>"
        + web.how_to(
            [
                "Pick a bounty and read the whole issue, every comment and the platform's page about it.",
                "Check the attempts and the open pull requests. If someone is close, pick another one.",
                "Follow the project's contribution guide and the platform's steps to claim it.",
            ],
            "fixhunt only reads bounties: it never claims, comments on or attempts one. A bounty pays only when the "
            "maintainers accept the fix, so ask them first on a big change.",
        )
        + "</section>"
    )
    pickers = []
    if len(platforms) > 1:
        pickers.append(web.select("source", "Platform", "Every platform",
                                  [(k, f"{PLATFORMS[k].name} ({n})") for k, n in sorted(platforms.items(), key=lambda kv: (-kv[1], kv[0]))
                                   if k in PLATFORMS]))
    if len(languages) > 1:
        pickers.append(web.select("language", "Language", "Every language",
                                  [(k.lower(), f"{k} ({n})") for k, n in sorted(languages.items(), key=lambda kv: (-kv[1], kv[0]))]))
    pickers.append(web.select("policy", "AI policy", "Any AI policy", web.policy_options(policies)))
    amounts = "".join(
        f'<option value="{a}">{"Any amount" if not a else f"${a:,} or more"}</option>' for a in AMOUNTS
    )
    pickers.append(f'<label class="picker"><span class="visually-hidden">Smallest amount</span>'
                   f'<select name="amount">{amounts}</select></label>')
    sorts = "".join(f'<option value="{v}">{_e(t)}</option>' for v, t in SORTS)
    pickers.append(f'<label class="picker sort"><span class="visually-hidden">Order</span>'
                   f'<select name="sort">{sorts}</select></label>')
    pickers.append('<button class="reset" type="button" hidden>Clear filters</button>')
    filters = (
        '<form class="filters" role="search" aria-label="Filter the bounties">'
        + web.search_html("Search bounties, projects and languages")
        + web.levels_html(levels, len(items))
        + f'<div class="pickers">{"".join(pickers)}</div></form>'
    )
    hidden_n = len(report["hidden"])
    if in_site:
        label_more = f"Show the {hidden_n:,} hidden {'bounty' if hidden_n == 1 else 'bounties'} and why"
        hidden_list = (
            f'<button class="more load-hidden" type="button" data-load-hidden data-src="report.json" '
            f'data-label="{_e(label_more)}" aria-expanded="false" aria-controls="hidden-results">{_e(label_more)}</button>'
            '<div id="hidden-results" class="results hidden-results" hidden></div>'
        )
    else:
        hidden_list = (f'<details class="hidden-box"><summary>Show the {hidden_n:,} hidden bounties and why</summary>'
                       f'<div class="results hidden-results">{"".join(_hidden_card(i) for i in report["hidden"])}</div></details>')
    body = [
        filters,
        f'<p class="count" aria-live="polite" data-count>Showing <strong data-n>{len(items):,}</strong> '
        f'<span data-u>{"bounty" if len(items) == 1 else "bounties"}</span>.</p>',
        '<div id="results" class="results" data-unit="bounties" data-unit-one="bounty">',
        "\n".join(_card(item) for item in items),
        "</div>",
        '<div class="empty" data-empty hidden><p>No bounty matches these filters.</p>'
        '<button type="button">Clear the filters</button></div>',
        f'<section class="hidden-section" aria-labelledby="hidden-title"><h2 id="hidden-title">Hidden today</h2>'
        f"<p>{_e(_plural(hidden_n, 'bounty', 'bounties'))} broke at least one rule"
        + (f": {_e(hidden_summary(report))}." if hidden_n else ".")
        + " They are not shown above, so you do not lose time or money on them.</p>"
        + (hidden_list if hidden_n else "")
        + "</section>",
        _rules_html(report),
        web.legend_html(),
    ]
    return web.layout(
        preset="bounties",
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


def to_json(report: dict) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False) + "\n"


def write_site(report: dict, folder: str, root: str, in_site: bool) -> bool:
    """Write index.html, report.json and report.md. False when only the date changed."""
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
