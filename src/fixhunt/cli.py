"""Command line interface."""

from __future__ import annotations

import argparse
import os
import re
import sys
from datetime import date, timedelta
from typing import List, Optional

from . import __version__, bounties
from .difficulty import wanted
from .github import Client, GitHubError, find_token
from .http import Http, default_cache_dir
from .people import LOGIN, find_through_following, find_through_people, is_seed
from .policy import LABELS, ORDER
from .presets import PRESETS
from .report import to_html, to_json, to_markdown, to_terminal, write_site
from .scan import scan
from .sources import DEFAULT_HOSTS, NAMES, Context, make_target, name_of
from .sources.github import search_repos

REPO_NAME = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

EXAMPLES = """examples:
  fixhunt --preset minecraft
  fixhunt --preset newcomers --difficulty easy
  fixhunt --repo dmulloy2/ProtocolLib --repo lucko/spark
  fixhunt --search "topic:minecraft-plugin stars:>300" --limit 15
  fixhunt --contributors-of SkinsRestorer/SkinsRestorer --people 15
  fixhunt --contributors-of @your-login
  fixhunt --following-of @your-login --max-people 30
  fixhunt scan --source gitlab --host gitlab.gnome.org --project GNOME/gnome-calculator
  fixhunt scan --source gitea --project forgejo/forgejo --label "good first issue"
  fixhunt scan --source bugzilla --host bugzilla.mozilla.org --product Firefox --keyword good-first-bug
  fixhunt scan --source bugzilla --host bugs.kde.org --product okular
  fixhunt scan --source jira --project KAFKA --label newbie
  fixhunt scan --source launchpad --project nova --label low-hanging-fruit
  fixhunt --preset minecraft --skip-policy forbids,disclosure --markdown > bugs.md
  fixhunt --bounties --min-amount 100 --difficulty easy,normal
"""

# who led to a project found through people: they never make two targets different
PEOPLE_FIELDS = ("via", "starred_by")

HOST_FLAGS = {"gitlab_host": "gitlab", "gitea_host": "gitea", "bugzilla_host": "bugzilla", "jira_host": "jira"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fixhunt",
        description="Find open bugs worth fixing in other people's projects, sorted by difficulty, "
        "and see what each project says about AI help. With --bounties, find paid bounties on GitHub issues "
        "with scams filtered out.",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    pick = parser.add_argument_group("what to scan")
    pick.add_argument("--preset", choices=sorted(PRESETS), help="scan a ready made list of projects")
    pick.add_argument("--repo", action="append", default=[], metavar="OWNER/NAME", help="scan this GitHub repository (repeatable)")
    pick.add_argument(
        "--search",
        metavar="QUERY",
        action="append",
        help='scan repositories from a GitHub search, like "topic:minecraft-plugin stars:>300" (repeat it to combine searches)',
    )
    pick.add_argument(
        "--limit", type=int, default=None, help="how many repositories to take from --search, --contributors-of or --following-of (default 20)"
    )
    pick.add_argument(
        "--contributors-of",
        action="append",
        default=[],
        metavar="OWNER/NAME|@LOGIN",
        help="scan the projects where the contributors of this repository also got pull requests merged in the last "
        "year (repeatable). @LOGIN starts from the projects that person contributed to",
    )
    pick.add_argument("--people", type=int, default=10, help="contributors to follow per repository for --contributors-of (default 10)")
    pick.add_argument(
        "--following-of",
        action="append",
        default=[],
        metavar="@LOGIN",
        help="scan the projects of the people this person follows, and of the people they follow (repeatable). "
        "Each person counts once and each project is listed once",
    )
    pick.add_argument("--with-followers", action="store_true", help="for --following-of, also walk the people who follow them (noisier)")
    stars = pick.add_mutually_exclusive_group()
    stars.add_argument(
        "--with-stars", dest="with_stars", action="store_const", const=True, default=None,
        help="for --following-of, also take the projects each person starred last (they count half as much)",
    )
    stars.add_argument("--no-stars", dest="with_stars", action="store_const", const=False, help="leave starred projects out, even for a preset")
    pick.add_argument("--depth", type=int, default=None, help="how many steps --following-of walks from each seed (default 2)")
    pick.add_argument("--max-people", type=int, default=None, help="most people --following-of looks at, seeds not counted (default 60)")
    pick.add_argument(
        "--min-stars", type=int, default=None, help="skip projects with fewer stars for --contributors-of and --following-of (default 50)"
    )
    pick.add_argument(
        "--bounties", action="store_true",
        help="find open GitHub issues with a paid bounty (Algora, Opire, BountyHub, IssueHunt and more), hiding "
        "the ones that break a scam or junk rule. Same as --preset bounties",
    )
    pick.add_argument("--list-presets", action="store_true", help="show the presets and exit")

    other = parser.add_argument_group("other trackers")
    other.add_argument("--source", choices=NAMES, default=None, help="tracker type for --project, --product and --jql (default github)")
    other.add_argument("--host", help="tracker host, for example gitlab.gnome.org or bugs.kde.org")
    other.add_argument("--gitlab-host", metavar="HOST", help="same as --source gitlab --host HOST")
    other.add_argument("--gitea-host", metavar="HOST", help="same as --source gitea --host HOST")
    other.add_argument("--bugzilla-host", metavar="HOST", help="same as --source bugzilla --host HOST")
    other.add_argument("--jira-host", metavar="HOST", help="same as --source jira --host HOST (include the path, like issues.apache.org/jira)")
    other.add_argument("--project", action="append", default=[], metavar="NAME",
                       help="project to scan: group/name on GitLab and Gitea, a key on Jira, a name on Launchpad (repeatable)")
    other.add_argument("--product", action="append", default=[], help="Bugzilla product (repeatable)")
    other.add_argument("--component", help="Bugzilla component")
    other.add_argument("--keyword", action="append", default=[], help="Bugzilla keyword, like good-first-bug (repeatable, any of them)")
    other.add_argument("--label", action="append", default=[], help="only issues with this label (tag on Launchpad, repeatable)")
    other.add_argument("--jql", help="Jira search in JQL")

    tune = parser.add_argument_group("filters")
    tune.add_argument("--difficulty", action="append", metavar="LEVEL", help="only show easy, normal or hard issues (repeatable or comma separated)")
    tune.add_argument("--sort", choices=("score", "difficulty", "updated"), default="score", help="order of issues in each project (default score)")
    tune.add_argument("--max-issues", type=int, default=40, help="recently updated open issues to read per project (default 40)")
    tune.add_argument("--days", type=int, default=None, help="ignore issues with no activity for this many days (default 365)")
    tune.add_argument("--min-score", type=int, default=0, help="hide issues that score below this (0 to 100)")
    tune.add_argument("--include-taken", action="store_true", help="also list issues that have an open PR or patch, are claimed or assigned")
    tune.add_argument("--all", dest="include_all", action="store_true", help="also list issues that do not look like fixable bugs")
    tune.add_argument(
        "--skip-policy",
        metavar="LABELS",
        help=f"hide issues from projects with these AI policy labels, comma separated: {','.join(ORDER)}",
    )
    tune.add_argument("--no-follow", action="store_true", help="do not read contribution guides linked from a repository")
    tune.add_argument("--min-amount", type=float, default=0, metavar="DOLLARS", help="for --bounties, hide bounties worth less")
    tune.add_argument(
        "--platform", action="append", metavar="NAME",
        help=f"for --bounties, only these platforms (repeatable or comma separated): {','.join(bounties.PLATFORMS)}",
    )
    tune.add_argument("--claim-days", type=int, default=90, help="a claim older than this no longer blocks an issue (default 90)")

    out = parser.add_argument_group("output")
    fmt = out.add_mutually_exclusive_group()
    fmt.add_argument("--json", action="store_true", help="print the full report as JSON")
    fmt.add_argument("--markdown", action="store_true", help="print a Markdown report")
    fmt.add_argument("--html", metavar="FILE", help="write a single page HTML report")
    fmt.add_argument("--site", metavar="DIR", help="write index.html, report.json and report.md into DIR")
    out.add_argument("--top", type=int, default=5, help="issues to show per project in the table (default 5)")
    out.add_argument("--no-color", action="store_true", help="plain text output")
    out.add_argument("--jobs", type=int, default=4, help="projects to scan at the same time (default 4)")
    out.add_argument("--quiet", action="store_true", help="no progress messages")
    out.add_argument("--no-cache", action="store_true", help="do not reuse answers from other trackers saved in the last 30 minutes")
    out.add_argument("--token", help="GitHub token (default: GITHUB_TOKEN, GH_TOKEN or `gh auth token`)")
    parser.add_argument("--version", action="version", version=f"fixhunt {__version__}")
    return parser


def _targets_from_flags(args, parser) -> List[dict]:
    source, host = args.source, args.host
    for flag, kind in HOST_FLAGS.items():
        value = getattr(args, flag)
        if value:
            if source and source != kind:
                parser.error(f"--{flag.replace('_', '-')} does not go with --source {source}")
            source, host = kind, value
    wants_other = args.project or args.product or args.jql or args.keyword
    if not wants_other:
        if source and source != "github":
            needs = {"bugzilla": "--product or --keyword", "jira": "--project or --jql"}.get(source, "--project")
            parser.error(f"--source {source} needs {needs}")
        return []
    source = source or "github"
    targets = []
    if source == "github":
        for project in args.project:
            if not REPO_NAME.match(project):
                parser.error(f"a GitHub project is OWNER/NAME, got {project!r}")
            targets.append(make_target("github", project=project))
    elif source == "bugzilla":
        for product in (args.product + args.project) or [None]:
            targets.append(make_target("bugzilla", host, product=product, component=args.component, keywords=args.keyword))
    elif source == "jira":
        if args.jql:
            targets.append(make_target("jira", host, jql=args.jql))
        for project in args.project:
            targets.append(make_target("jira", host, project=project.upper(), labels=args.label))
    else:
        if not args.project:
            parser.error(f"--source {source} needs --project")
        for project in args.project:
            if source in ("gitlab", "gitea") and "/" not in project:
                parser.error(f"a {source} project is GROUP/NAME, got {project!r}")
            targets.append(make_target(source, host, project=project.strip("/"), labels=args.label))
    return targets


def preset_targets(name: str) -> List[dict]:
    return [make_target("github", project=e) if isinstance(e, str) else make_target(**e) for e in PRESETS[name]["targets"]]


def preset_following(name: str) -> dict:
    """The walk over who follows whom of a preset, if it has one."""
    return dict(PRESETS[name].get("following") or {})


def following_text(seeds: List[str], depth: int, with_followers: bool, with_stars: bool = False) -> str:
    who = ", ".join("@" + LOGIN.match(s).group(1) for s in seeds)
    text = f"the projects of the people {who} follow{'s' if len(seeds) == 1 else ''}"
    if with_followers:
        text += " or who follow them"
    if depth > 1:
        text += f", up to {depth} steps away"
    if with_stars:
        text += ", and the projects they starred"
    return text


def preset_searches(name: str, today: Optional[date] = None) -> List[str]:
    """The GitHub searches of a preset, one per language, with the date filled in."""
    spec = PRESETS[name].get("search")
    if not spec:
        return []
    since = ((today or date.today()) - timedelta(days=spec.get("pushed_days", 14))).isoformat()
    return [spec["query"].format(language=language, since=since) for language in spec["languages"]]


def main(argv: Optional[List[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["scan"]:
        argv = argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_presets:
        for name, preset in sorted(PRESETS.items()):
            searches = preset_searches(name)
            walk = preset_following(name)
            if preset.get("bounties"):
                print(f"{name}: {preset['title']} ({len(bounties.SEARCHES)} GitHub searches)")
                continue
            if walk:
                size = f"up to {walk.get('limit', 20)} projects through people"
            else:
                size = f"{len(searches)} searches" if searches else f"{len(preset['targets'])} projects"
            print(f"{name}: {preset['title']} ({size})")
            for target in preset_targets(name):
                where = "" if target["source"] == "github" else f"  ({target['source']} on {target['host']})"
                print(f"  {name_of(target)}{where}")
            for query in searches:
                print(f"  search: {query}")
            if walk:
                text = following_text(walk["seeds"], walk.get("depth", 2), walk.get("with_followers", False), walk.get("with_stars", False))
                print(f"  following: {text}")
        return 0

    for repo in args.repo:
        if not REPO_NAME.match(repo):
            parser.error(f"--repo expects OWNER/NAME, got {repo!r}")
    for seed in args.contributors_of:
        if not is_seed(seed):
            parser.error(f"--contributors-of expects OWNER/NAME or @LOGIN, got {seed!r}")
    for seed in args.following_of:
        if not LOGIN.match(seed):
            parser.error(f"--following-of expects @LOGIN, got {seed!r}")
    for flag in ("limit", "depth", "max_people", "min_stars"):
        value = getattr(args, flag)
        if value is not None and value < (0 if flag == "min_stars" else 1):
            parser.error(f"--{flag.replace('_', '-')} must be at least {0 if flag == 'min_stars' else 1}")
    try:
        levels = wanted(args.difficulty)
    except ValueError as error:
        parser.error(str(error))

    if args.bounties or (args.preset and PRESETS[args.preset].get("bounties")):
        return run_bounties(args, parser, levels)

    targets: List[dict] = []
    sources = []
    days = args.days
    if args.preset:
        targets += preset_targets(args.preset)
        sources.append(f"the {args.preset} preset")
        if days is None:
            days = PRESETS[args.preset].get("days")
    targets += [make_target("github", project=r) for r in args.repo]
    if args.repo:
        sources.append("repositories given on the command line")
    flagged = _targets_from_flags(args, parser)
    if flagged:
        targets += flagged
        sources.append("projects given on the command line")
    limit = args.limit if args.limit is not None else 20
    searches = [(q, PRESETS[args.preset]["search"].get("limit", limit)) for q in preset_searches(args.preset)] if args.preset else []
    searches += [(q, limit) for q in args.search or []]
    walk = preset_following(args.preset) if args.preset else {}
    following = list(walk.get("seeds") or []) + args.following_of

    def pick(flag: str, default: int) -> int:
        """A value given on the command line wins over the preset, which wins over the default."""
        value = getattr(args, flag)
        return value if value is not None else walk.get(flag, default)

    if not (targets or searches or args.contributors_of or following):
        parser.error("tell me what to scan: --preset, --repo, --search, --contributors-of, --following-of or --source with --project")

    skip = []
    if args.skip_policy:
        skip = [s.strip() for s in args.skip_policy.split(",") if s.strip()]
        unknown = [s for s in skip if s not in LABELS]
        if unknown:
            parser.error(f"unknown policy label {unknown[0]!r}, use: {', '.join(ORDER)}")

    client = None
    if searches or args.contributors_of or following or any(t["source"] == "github" for t in targets):
        token = find_token(args.token)
        if not token:
            print(
                "fixhunt needs a GitHub token to use the GitHub API (no scopes needed).\n"
                "Set GITHUB_TOKEN, or log in with the GitHub CLI: gh auth login",
                file=sys.stderr,
            )
            return 2
        client = Client(token)
    for query, limit in searches:
        try:
            found = search_repos(client, query, limit)
        except GitHubError as error:
            print(f"Search failed: {error}", file=sys.stderr)
            return 1
        targets += [make_target("github", project=r) for r in found]
        if query in (args.search or []):
            sources.append(f'the search "{query}"')

    def say(message: str) -> None:
        if not args.quiet:
            print(f"\rLooking at {message[:60]:<60}", end="", file=sys.stderr, flush=True)

    def names(people: List[str]) -> str:
        return ", ".join(people[:3]) + (f" and {len(people) - 3} more" if len(people) > 3 else "")

    def show(found: List[str], via: dict, what: str, starred: Optional[dict] = None) -> None:
        if args.quiet:
            return
        print(f"\r{what}{' ' * 50}", file=sys.stderr)
        for name in found:
            why = [f"via {names(via[name])}"] if via.get(name) else []
            if (starred or {}).get(name):
                why.append(f"starred by {names(starred[name])}")
            print(f"  {name}  {', '.join(why)}", file=sys.stderr)

    if args.contributors_of:
        try:
            found, via = find_through_people(
                client, args.contributors_of, people=max(1, args.people), limit=limit,
                min_stars=args.min_stars if args.min_stars is not None else 50, progress=say,
            )
        except GitHubError as error:
            print(f"\nSearch failed: {error}", file=sys.stderr)
            return 1
        show(found, via, f"Found {len(found)} projects through their contributors")
        targets += [make_target("github", project=r, via=via[r]) for r in found]
        sources.append(f"projects where the contributors of {', '.join(args.contributors_of)} got pull requests merged")
    if following:
        depth = pick("depth", 2)
        with_followers = args.with_followers or bool(walk.get("with_followers"))
        with_stars = bool(pick("with_stars", False))
        try:
            found, via, summary = find_through_following(
                client,
                following,
                depth=depth,
                max_people=pick("max_people", 60),
                with_followers=with_followers,
                with_stars=with_stars,
                limit=pick("limit", 20),
                min_stars=pick("min_stars", 50),
                jobs=args.jobs,
                progress=say,
            )
        except GitHubError as error:
            print(f"\nSearch failed: {error}", file=sys.stderr)
            return 1
        starred = summary.get("starred_by") or {}
        show(found, via, f"Found {len(found)} of {summary['projects']} projects through {len(summary['people'])} people", starred)
        if not args.quiet:
            if summary["not_people"]:
                print(f"  skipped, not a person: {', '.join(summary['not_people'][:5])}", file=sys.stderr)
            if summary["failed"]:
                print(f"  could not look up {len(summary['failed'])} people", file=sys.stderr)
            if summary["stopped"]:
                print(f"  stopped early: {summary['stopped']}", file=sys.stderr)
        targets += [make_target("github", project=r, via=via[r], starred_by=starred.get(r)) for r in found]
        if args.following_of:
            sources.append(following_text(following, depth, with_followers, with_stars))

    seen = {}
    unique = []
    for target in targets:
        key = repr(sorted((k, str(v).lower()) for k, v in target.items() if k not in PEOPLE_FIELDS))
        if key not in seen:
            seen[key] = target
            unique.append(target)
            continue
        # the same project found in two ways: keep everyone who led to it
        first = seen[key]
        for field in PEOPLE_FIELDS:
            if target.get(field):
                first[field] = sorted(set(first.get(field) or []) | set(target[field]), key=str.lower)
        if first.get("via") and first.get("starred_by"):
            first["starred_by"] = [p for p in first["starred_by"] if p not in first["via"]]
    if not unique:
        print("Nothing to scan.", file=sys.stderr)
        return 1

    tokens = {}
    if os.environ.get("GITLAB_TOKEN"):
        # sent only to one GitLab host: gitlab.com unless GITLAB_TOKEN_HOST names another
        host = (os.environ.get("GITLAB_TOKEN_HOST") or DEFAULT_HOSTS["gitlab"]).strip().lower()
        tokens[host] = {"PRIVATE-TOKEN": os.environ["GITLAB_TOKEN"]}
    http = Http(cache_dir=None if args.no_cache else default_cache_dir(), tokens=tokens)

    def progress(done: int, total: int, name: str) -> None:
        if not args.quiet:
            print(f"\r[{done}/{total}] {name[:60]:<60}", end="" if done < total else "\n", file=sys.stderr, flush=True)

    options = {
        "max_issues": max(5, min(args.max_issues, 100)),
        "days": days or 365,
        "min_score": args.min_score,
        "include_taken": args.include_taken,
        "include_all": args.include_all,
        "skip_policy": skip,
        "follow_links": not args.no_follow,
        "claim_days": args.claim_days,
        "jobs": args.jobs,
        "difficulty": sorted(levels) if levels else None,
        "sort": args.sort,
        "source": " and ".join(sources),
        "preset": args.preset if args.preset and len(sources) == 1 else None,
    }
    report = scan(Context(http, client), unique, options, progress)

    if args.json:
        sys.stdout.write(to_json(report))
    elif args.markdown:
        sys.stdout.write(to_markdown(report, top=max(args.top, 10)))
    elif args.html:
        with open(args.html, "w", encoding="utf-8") as fh:
            fh.write(to_html(report, root="", in_site=False, with_font=False))
        print(f"Wrote {args.html}", file=sys.stderr)
    elif args.site:
        changed = write_site(report, args.site)
        print(f"{'Updated' if changed else 'No changes in'} {args.site}", file=sys.stderr)
    else:
        print(to_terminal(report, top=args.top, color=False if args.no_color else None))
    if not args.quiet:
        if client is not None and client.remaining is not None:
            print(f"GitHub API: used {client.cost} points, {client.remaining} left this hour.", file=sys.stderr)
        if http.calls or http.cached:
            print(f"Other trackers: {http.calls} requests, {http.cached} answered from the cache.", file=sys.stderr)
    return 0


def run_bounties(args, parser, levels) -> int:
    """--bounties: search GitHub for paid bounties and check every one."""
    platforms: List[str] = []
    for value in args.platform or []:
        platforms += [p.strip().lower() for p in value.split(",") if p.strip()]
    unknown = [p for p in platforms if p not in bounties.PLATFORMS]
    if unknown:
        parser.error(f"unknown platform {unknown[0]!r}, use: {', '.join(bounties.PLATFORMS)}")
    if args.include_all or args.include_taken:
        parser.error("--all and --include-taken do not apply to --bounties")
    skip = [s.strip() for s in (args.skip_policy or "").split(",") if s.strip()]
    unknown = [s for s in skip if s not in LABELS]
    if unknown:
        parser.error(f"unknown policy label {unknown[0]!r}, use: {', '.join(ORDER)}")
    token = find_token(args.token)
    if not token:
        print("fixhunt needs a GitHub token to search for bounties (no scopes needed).\n"
              "Set GITHUB_TOKEN, or log in with the GitHub CLI: gh auth login", file=sys.stderr)
        return 2
    client = Client(token)

    def say(message: str) -> None:
        if not args.quiet:
            print(f"\rLooking at {message[:60]:<60}", end="", file=sys.stderr, flush=True)

    options = {
        "platforms": platforms,
        "min_amount": args.min_amount,
        "skip_policy": skip,
        "follow_links": not args.no_follow,
        "jobs": args.jobs,
        "preset": "bounties" if (args.preset == "bounties" or args.bounties) else args.preset,
    }
    report = bounties.collect(client, options, say)
    if levels:
        report["bounties"] = [i for i in report["bounties"] if (i.get("difficulty") or {}).get("level") in levels]
        report["totals"]["shown"] = len(report["bounties"])
    if not args.quiet:
        print("\r" + " " * 72 + "\r", end="", file=sys.stderr)
    if args.json:
        sys.stdout.write(to_json(report))
    elif args.markdown:
        sys.stdout.write(to_markdown(report))
    elif args.html:
        with open(args.html, "w", encoding="utf-8") as fh:
            fh.write(to_html(report, root="", in_site=False, with_font=False))
        print(f"Wrote {args.html}", file=sys.stderr)
    elif args.site:
        changed = write_site(report, args.site)
        print(f"{'Updated' if changed else 'No changes in'} {args.site}", file=sys.stderr)
    else:
        print(to_terminal(report, color=False if args.no_color else None))
    if not args.quiet and client.remaining is not None:
        print(f"GitHub API: used {client.cost} points, {client.remaining} left this hour.", file=sys.stderr)
    return 0
