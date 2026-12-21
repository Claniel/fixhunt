"""Scan projects on any supported tracker and build one report."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from http.client import HTTPException
from typing import Callable, Dict, List, Optional

from . import __version__
from .difficulty import LEVELS, assess
from .github import GitHubError
from .http import SourceError
from .issues import days_between, pick, score_issue
from .sources import Context, fetch, name_of

ORDER = {level: i for i, level in enumerate(LEVELS)}


def finish(record: dict, items: List[dict], open_count: int, options: dict) -> dict:
    """Score, sort and filter the issues of one project."""
    now = options.get("now") or datetime.now(timezone.utc)
    max_age = options.get("days", 365)
    scored = []
    for issue in items:
        age = days_between(issue.get("updated"), now)
        if age is not None and age > max_age:
            continue
        item = score_issue(issue, now=now, claim_days=options.get("claim_days", 90))
        item["difficulty"] = assess(issue, now)
        scored.append(item)
    record["open_issues"] = open_count
    record["scanned_issues"] = len(scored)
    if record.get("archived"):
        record["issues"], record["hidden"] = [], {"archived repository": len(scored)}
        return record
    issues, hidden = pick(
        scored,
        include_taken=options.get("include_taken", False),
        include_all=options.get("include_all", False),
        min_score=options.get("min_score", 0),
        levels=options.get("difficulty"),
    )
    sort_issues(issues, options.get("sort", "score"))
    if issues and (record.get("policy") or {}).get("closed") and not options.get("include_taken", False):
        hidden["project takes no outside pull requests"] = len(issues)
        issues = []
    record["issues"], record["hidden"] = issues, hidden
    return record


def sort_issues(issues: List[dict], how: str = "score") -> None:
    if how == "difficulty":
        issues.sort(key=lambda i: (ORDER.get((i.get("difficulty") or {}).get("level"), 1), -i["score"]))
    elif how == "updated":
        issues.sort(key=lambda i: i.get("updated") or "", reverse=True)
    else:
        issues.sort(key=lambda i: -i["score"])


def scan_one(ctx: Context, target: dict, options: dict) -> dict:
    record = _scan_one(ctx, target, options)
    # the people who led to this project, for --contributors-of and --following-of
    for field in ("via", "starred_by"):
        if target.get(field):
            record[field] = list(target[field])
    return record


def _scan_one(ctx: Context, target: dict, options: dict) -> dict:
    if target.get("max_issues"):
        options = dict(options, max_issues=max(5, min(int(target["max_issues"]), 100)))
    try:
        record, items, open_count = fetch(ctx, target, options)
    except (SourceError, GitHubError, HTTPException, OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
        # one project that cannot be read never stops the whole report
        return error_record(target, str(error) or type(error).__name__)
    if record.get("error"):
        record.setdefault("issues", [])
        record.setdefault("hidden", {})
        return record
    return finish(record, items, open_count, options)


def error_record(target: dict, message: str) -> dict:
    name = name_of(target)
    host = target.get("host", "")
    url = f"https://github.com/{name}" if target["source"] == "github" else f"https://{host}"
    return {"source": target["source"], "host": host, "repo": name, "url": url, "error": message, "issues": [], "hidden": {}}


def scan(
    ctx: Context,
    targets: List[dict],
    options: dict,
    progress: Optional[Callable[[int, int, str], None]] = None,
) -> dict:
    now = datetime.now(timezone.utc)
    options = dict(options, now=now)
    results: List[Optional[dict]] = [None] * len(targets)

    def run(index: int) -> None:
        results[index] = scan_one(ctx, targets[index], options)
        if progress:
            progress(sum(r is not None for r in results), len(targets), name_of(targets[index]))

    with ThreadPoolExecutor(max_workers=max(1, options.get("jobs", 4))) as pool:
        list(pool.map(run, range(len(targets))))

    report = {
        "tool": f"fixhunt {__version__}",
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": options.get("source", "custom list"),
        "preset": options.get("preset"),
        "settings": {
            "max_issues": options.get("max_issues", 40),
            "days": options.get("days", 365),
            "include_taken": options.get("include_taken", False),
            "include_all": options.get("include_all", False),
            "min_score": options.get("min_score", 0),
            "difficulty": sorted(options.get("difficulty") or [], key=lambda l: ORDER.get(l, 9)),
            "sort": options.get("sort", "score"),
        },
        "repos": [r for r in results if r],
    }
    skip = set(options.get("skip_policy") or [])
    if skip:
        for r in report["repos"]:
            if (r.get("policy") or {}).get("label") in skip:
                hidden = r.setdefault("hidden", {})
                hidden["skipped by AI policy filter"] = len(r.get("issues") or [])
                r["issues"] = []
    report["totals"] = totals(report["repos"])
    return report


def totals(repos: List[dict]) -> Dict[str, object]:
    levels = {level: 0 for level in LEVELS}
    sources: Dict[str, int] = {}
    for r in repos:
        for issue in r.get("issues") or []:
            level = (issue.get("difficulty") or {}).get("level")
            if level in levels:
                levels[level] += 1
        key = r.get("source", "github")
        sources[key] = sources.get(key, 0) + len(r.get("issues") or [])
    return {
        "repos": len(repos),
        "candidates": sum(len(r.get("issues") or []) for r in repos),
        "errors": sum(1 for r in repos if r.get("error")),
        "difficulty": levels,
        "sources": sources,
    }
