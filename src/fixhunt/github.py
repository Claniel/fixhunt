"""A small GitHub API client on the standard library."""

from __future__ import annotations

import http.client
import json
import os
import re
import shutil
import subprocess
import threading
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

from . import __version__

API = "https://api.github.com"
USER_AGENT = f"fixhunt/{__version__} (+https://github.com/Claniel/fixhunt)"


class GitHubError(Exception):
    pass


def find_token(explicit: Optional[str] = None) -> Optional[str]:
    """Token from the argument, GITHUB_TOKEN, GH_TOKEN or the gh CLI."""
    for value in (explicit, os.environ.get("GITHUB_TOKEN"), os.environ.get("GH_TOKEN")):
        if value and value.strip():
            return value.strip()
    gh = shutil.which("gh")
    if gh:
        try:
            out = subprocess.run([gh, "auth", "token"], capture_output=True, text=True, timeout=15)
        except (OSError, subprocess.SubprocessError):
            return None
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    return None


class Client:
    def __init__(self, token: str, timeout: int = 60):
        self.token = token
        self.timeout = timeout
        self.lock = threading.Lock()
        self.cost = 0
        self.remaining: Optional[int] = None
        self.reset_at: Optional[str] = None

    def _request(self, url: str, payload: Optional[dict] = None, with_headers: bool = False) -> Any:
        data = json.dumps(payload).encode() if payload is not None else None
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if data is not None:
            headers["Content-Type"] = "application/json"
        last = "unknown error"
        for attempt in range(5):
            request = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    raw = response.read()
                    body = json.loads(raw) if raw.strip() else None
                    return (body, response.headers) if with_headers else body
            except urllib.error.HTTPError as error:
                body = error.read().decode("utf-8", "replace")
                last = f"HTTP {error.code}: {body[:200]}"
                if error.code == 401:
                    raise GitHubError("GitHub rejected the token (401). Check GITHUB_TOKEN or GH_TOKEN.") from None
                retry_after = error.headers.get("retry-after")
                limited = error.code in (403, 429) and (
                    retry_after or "rate limit" in body.lower() or error.headers.get("x-ratelimit-remaining") == "0"
                )
                if error.code in (502, 503, 504) or limited:
                    wait = int(retry_after) if retry_after and retry_after.isdigit() else 5 * 2 ** attempt
                    if error.headers.get("x-ratelimit-remaining") == "0" and error.headers.get("x-ratelimit-reset"):
                        wait = max(1, int(error.headers["x-ratelimit-reset"]) - int(time.time()) + 1)
                        if wait > 900:
                            raise GitHubError("GitHub rate limit reached. Try again later.") from None
                    time.sleep(min(wait, 120))
                    continue
                raise GitHubError(last) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException) as error:
                # HTTPException covers an answer cut off half way (IncompleteRead): ask again
                last = str(error) or type(error).__name__
                time.sleep(3 * (attempt + 1))
        raise GitHubError(f"GitHub kept failing: {last}")

    def graphql(self, query: str, variables: Optional[dict] = None) -> Tuple[dict, List[dict]]:
        result = self._request(f"{API}/graphql", {"query": query, "variables": variables or {}})
        data = result.get("data") or {}
        rate = data.get("rateLimit")
        if rate:
            with self.lock:
                self.cost += rate.get("cost") or 0
                self.remaining = rate.get("remaining")
                self.reset_at = rate.get("resetAt")
        return data, result.get("errors") or []

    def rest(self, path: str) -> Any:
        return self._request(path if path.startswith("http") else f"{API}{path}")

    def count(self, path: str) -> int:
        """How long a REST list is: ask for one item per page and read the number of the last page."""
        body, headers = self._request(path if path.startswith("http") else f"{API}{path}", with_headers=True)
        last = re.search(r'[?&]page=(\d+)[^>]*>;\s*rel="last"', headers.get("Link") or "")
        if last:
            return int(last.group(1))
        return len(body) if isinstance(body, list) else 0


def fetch_page(url: str, timeout: int = 15, limit: int = 600_000) -> Optional[str]:
    """Fetch a public web page without any credentials. Returns None on failure."""
    if not url.startswith(("https://", "http://")):
        return None
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,text/plain,*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            kind = response.headers.get("content-type", "")
            if not any(t in kind for t in ("text/", "html", "markdown", "xml")):
                return None
            raw = response.read(limit)
            charset = response.headers.get_content_charset() or "utf-8"
            return raw.decode(charset, "replace")
    except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError, OSError, http.client.HTTPException):
        return None


def blob_to_raw(url: str) -> str:
    """Turn a github.com blob link into its raw file link."""
    marker = "github.com/"
    if marker in url and "/blob/" in url:
        path = url.split(marker, 1)[1].split("#", 1)[0].split("?", 1)[0]
        owner_repo, rest = path.split("/blob/", 1)
        return f"https://raw.githubusercontent.com/{owner_repo}/{rest}"
    return url


Json = Dict[str, Any]
