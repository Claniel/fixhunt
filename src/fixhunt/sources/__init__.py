"""Bug trackers fixhunt can read. Each one turns its issues into the shared
shape from :mod:`fixhunt.issues` so they are all scored the same way."""

from __future__ import annotations

from typing import Optional

NAMES = ("github", "gitlab", "gitea", "bugzilla", "jira", "launchpad")

DEFAULT_HOSTS = {
    "github": "github.com",
    "gitlab": "gitlab.com",
    "gitea": "codeberg.org",
    "bugzilla": "bugzilla.mozilla.org",
    "jira": "issues.apache.org/jira",
    "launchpad": "launchpad.net",
}


class Context:
    """What a source needs: polite HTTP for public trackers and, for GitHub, a client."""

    def __init__(self, http, github=None):
        self.http = http
        self.github = github


def make_target(source: str = "github", host: Optional[str] = None, **fields) -> dict:
    source = source.lower()
    if source not in NAMES:
        raise ValueError(f"unknown source {source!r}, use one of: {', '.join(NAMES)}")
    host = (host or DEFAULT_HOSTS[source]).strip().rstrip("/")
    for prefix in ("https://", "http://"):
        if host.startswith(prefix):
            host = host[len(prefix):]
    target = {"source": source, "host": host}
    target.update({k: v for k, v in fields.items() if v not in (None, "", [], ())})
    return target


def name_of(target: dict) -> str:
    """A short readable name for a target."""
    if target.get("name"):
        return target["name"]
    source = target["source"]
    if source == "bugzilla":
        name = target.get("product") or "all products"
        if target.get("component"):
            name += f" / {target['component']}"
        return name
    if source == "jira":
        return target.get("project") or "JQL search"
    return target.get("project") or ""


def fetch(ctx: Context, target: dict, options: dict):
    """Return (record, issues in the shared shape, open issue count)."""
    source = target["source"]
    if source == "github":
        from . import github

        if ctx.github is None:
            raise RuntimeError("a GitHub token is needed to scan GitHub")
        return github.fetch(ctx.github, target["project"], options)
    if source == "gitlab":
        from . import gitlab as module
    elif source == "gitea":
        from . import gitea as module
    elif source == "bugzilla":
        from . import bugzilla as module
    elif source == "jira":
        from . import jira as module
    else:
        from . import launchpad as module
    return module.fetch(ctx.http, target, options)
