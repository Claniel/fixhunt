"""Command line interface."""

from __future__ import annotations

import argparse
import re
import sys
from typing import List, Optional

from . import __version__
from .github import Client, GitHubError, find_token
from .policy import LABELS, ORDER
from .presets import PRESETS
from .report import to_html, to_json, to_markdown, to_terminal, write_site
from .scan import scan, search_repos

REPO_NAME = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

EXAMPLES = """examples:
  fixhunt --preset minecraft
  fixhunt --repo dmulloy2/ProtocolLib --repo lucko/spark
  fixhunt --search "topic:minecraft-plugin stars:>300" --limit 15
  fixhunt --preset minecraft --skip-policy forbids,disclosure --markdown > bugs.md
  fixhunt --preset minecraft --json --include-taken > report.json
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fixhunt",
        description="Find open bugs worth fixing in other people's repositories, "
        "and see what each project says about AI help.",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    pick = parser.add_argument_group("what to scan")
    pick.add_argument("--preset", choices=sorted(PRESETS), help="scan a ready made list of repositories")
    pick.add_argument("--repo", action="append", default=[], metavar="OWNER/NAME", help="scan this repository (repeatable)")
    pick.add_argument("--search", metavar="QUERY", help='scan repositories from a GitHub search, like "topic:minecraft-plugin stars:>300"')
    pick.add_argument("--limit", type=int, default=20, help="how many repositories to take from --search (default 20)")
    pick.add_argument("--list-presets", action="store_true", help="show the presets and exit")

    tune = parser.add_argument_group("filters")
    tune.add_argument("--max-issues", type=int, default=40, help="recently updated open issues to read per repository (default 40)")
    tune.add_argument("--days", type=int, default=365, help="ignore issues with no activity for this many days (default 365)")
    tune.add_argument("--min-score", type=int, default=0, help="hide issues that score below this (0 to 100)")
    tune.add_argument("--include-taken", action="store_true", help="also list issues that have an open PR, are claimed or assigned")
    tune.add_argument("--all", dest="include_all", action="store_true", help="also list issues that do not look like fixable bugs")
    tune.add_argument(
        "--skip-policy",
        metavar="LABELS",
        help=f"hide issues from repositories with these AI policy labels, comma separated: {','.join(ORDER)}",
    )
    tune.add_argument("--no-follow", action="store_true", help="do not read contribution guides linked outside GitHub")
    tune.add_argument("--claim-days", type=int, default=90, help="a claim older than this no longer blocks an issue (default 90)")

    out = parser.add_argument_group("output")
    fmt = out.add_mutually_exclusive_group()
    fmt.add_argument("--json", action="store_true", help="print the full report as JSON")
    fmt.add_argument("--markdown", action="store_true", help="print a Markdown report")
    fmt.add_argument("--html", metavar="FILE", help="write a single page HTML report")
    fmt.add_argument("--site", metavar="DIR", help="write index.html, report.json and report.md into DIR")
    out.add_argument("--top", type=int, default=5, help="issues to show per repository in the table (default 5)")
    out.add_argument("--no-color", action="store_true", help="plain text output")
    out.add_argument("--jobs", type=int, default=4, help="repositories to scan at the same time (default 4)")
    out.add_argument("--quiet", action="store_true", help="no progress messages")
    out.add_argument("--token", help="GitHub token (default: GITHUB_TOKEN, GH_TOKEN or `gh auth token`)")
    parser.add_argument("--version", action="version", version=f"fixhunt {__version__}")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_presets:
        for name, preset in sorted(PRESETS.items()):
            print(f"{name}: {preset['title']} ({len(preset['repos'])} repositories)")
            for repo in preset["repos"]:
                print(f"  {repo}")
        return 0

    for repo in args.repo:
        if not REPO_NAME.match(repo):
            parser.error(f"--repo expects OWNER/NAME, got {repo!r}")
    if not (args.preset or args.repo or args.search):
        parser.error("tell me what to scan: --preset, --repo or --search")

    skip = []
    if args.skip_policy:
        skip = [s.strip() for s in args.skip_policy.split(",") if s.strip()]
        unknown = [s for s in skip if s not in LABELS]
        if unknown:
            parser.error(f"unknown policy label {unknown[0]!r}, use: {', '.join(ORDER)}")

    token = find_token(args.token)
    if not token:
        print(
            "fixhunt needs a GitHub token to use the API (no scopes needed).\n"
            "Set GITHUB_TOKEN, or log in with the GitHub CLI: gh auth login",
            file=sys.stderr,
        )
        return 2
    client = Client(token)

    repos: List[str] = []
    sources = []
    if args.preset:
        repos += PRESETS[args.preset]["repos"]
        sources.append(f"the {args.preset} preset")
    repos += args.repo
    if args.repo:
        sources.append("repositories given on the command line")
    try:
        if args.search:
            found = search_repos(client, args.search, args.limit)
            repos += found
            sources.append(f'the search "{args.search}"')
    except GitHubError as error:
        print(f"Search failed: {error}", file=sys.stderr)
        return 1
    seen = set()
    repos = [r for r in repos if not (r.lower() in seen or seen.add(r.lower()))]
    if not repos:
        print("Nothing to scan.", file=sys.stderr)
        return 1

    def progress(done: int, total: int, repo: str) -> None:
        if not args.quiet:
            print(f"\r[{done}/{total}] {repo[:60]:<60}", end="" if done < total else "\n", file=sys.stderr, flush=True)

    options = {
        "max_issues": max(5, min(args.max_issues, 100)),
        "days": args.days,
        "min_score": args.min_score,
        "include_taken": args.include_taken,
        "include_all": args.include_all,
        "skip_policy": skip,
        "follow_links": not args.no_follow,
        "claim_days": args.claim_days,
        "jobs": args.jobs,
        "source": " and ".join(sources),
    }
    try:
        report = scan(client, repos, options, progress)
    except GitHubError as error:
        print(f"Scan failed: {error}", file=sys.stderr)
        return 1

    if args.json:
        sys.stdout.write(to_json(report))
    elif args.markdown:
        sys.stdout.write(to_markdown(report, top=max(args.top, 10)))
    elif args.html:
        with open(args.html, "w", encoding="utf-8") as fh:
            fh.write(to_html(report))
        print(f"Wrote {args.html}", file=sys.stderr)
    elif args.site:
        changed = write_site(report, args.site)
        print(f"{'Updated' if changed else 'No changes in'} {args.site}", file=sys.stderr)
    else:
        print(to_terminal(report, top=args.top, color=False if args.no_color else None))
    if not args.quiet and client.remaining is not None:
        print(f"GitHub API: used {client.cost} points, {client.remaining} left this hour.", file=sys.stderr)
    return 0
