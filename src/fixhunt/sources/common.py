"""Helpers shared by the sources outside GitHub."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Callable, Dict, List, Optional, Tuple

from .. import curated
from ..github import fetch_page
from ..policy import classify, html_to_text, is_policy_file, policy_links

POLICY_DIRS = (".github", ".gitlab", ".gitea", ".forgejo", "docs")
TEMPLATE_DIRS = ("merge_request_templates", "pull_request_template", "PULL_REQUEST_TEMPLATE", "issue_template")


def since(options: dict, days: Optional[int] = None) -> str:
    now = options.get("now") or datetime.now(timezone.utc)
    return (now - timedelta(days=days if days is not None else options.get("days", 365))).strftime("%Y-%m-%dT%H:%M:%SZ")


def record(source: str, host: str, name: str, url: str, **fields) -> dict:
    data = {
        "source": source,
        "host": host,
        "repo": name,
        "url": url,
        "description": "",
        "stars": None,
        "language": None,
        "archived": False,
        "pushed": "",
        "health": None,
        "policy": None,
        "error": None,
    }
    data.update(fields)
    return data


def read_policy(
    list_dir: Callable[[str], List[Tuple[str, str, bool]]],
    read_file: Callable[[str], Optional[str]],
    file_url: Callable[[str], str],
    source: str,
    host: str,
    project: str,
    follow_links: bool = True,
) -> dict:
    """Find and classify policy files in a repository on GitLab, Gitea or Forgejo.

    ``list_dir(path)`` returns ``(name, path, is_file)`` entries.
    """
    wanted: List[str] = []
    try:
        root = list_dir("")
    except Exception:  # a missing or private tree just means nothing to read
        root = []
    dirs = [path for name, path, is_file in root if not is_file and name in POLICY_DIRS]
    for name, path, is_file in root:
        if is_file and is_policy_file(name):
            wanted.append(path)
    for folder in dirs:
        try:
            entries = list_dir(folder)
        except Exception:
            continue
        for name, path, is_file in entries:
            if is_file and is_policy_file(name):
                wanted.append(path)
            elif not is_file and name in TEMPLATE_DIRS and name != "issue_template":
                try:
                    for sub_name, sub_path, sub_file in list_dir(path):
                        if sub_file and sub_name.lower().endswith((".md", ".markdown", ".txt")):
                            wanted.append(sub_path)
                except Exception:
                    continue
    texts: Dict[str, str] = {}
    urls: Dict[str, str] = {}
    for path in sorted(set(wanted))[:14]:
        try:
            texts[path] = read_file(path) or ""
        except Exception:
            texts[path] = ""
        urls[path] = file_url(path)
    if follow_links:
        pages = 0
        for path, text in list(texts.items()):
            if "contributing" not in path.lower():
                continue
            for link in policy_links(text):
                if pages >= 2 or link in texts:
                    break
                page = fetch_page(link)
                if not page:
                    continue
                if "<html" in page[:2000].lower() or "<body" in page.lower():
                    page = html_to_text(page)
                texts[link] = page
                urls[link] = link
                pages += 1
    return classify(texts, urls, curated.find(source, host, project)).to_dict()


def curated_policy(source: str, host: str, project: str) -> dict:
    """Policy for trackers that have no repository files to read."""
    policy = classify({}, {}, curated.find(source, host, project)).to_dict()
    policy["note"] = "This tracker has no repository files to read, so only curated project policies are checked."
    return policy
