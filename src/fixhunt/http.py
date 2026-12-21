"""Polite HTTP for public bug trackers: one User-Agent, a pause between calls to
the same host, Retry-After support and a small on-disk cache."""

from __future__ import annotations

import hashlib
import http.client
import json
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

from . import __version__

USER_AGENT = f"fixhunt/{__version__} (+https://github.com/Claniel/fixhunt)"


class SourceError(Exception):
    pass


def default_cache_dir() -> str:
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "fixhunt")


class Http:
    """GET JSON or text from public APIs.

    ``tokens`` maps a host to extra headers. Headers are only ever sent to
    that exact host, never to another site.
    """

    def __init__(
        self,
        cache_dir: Optional[str] = None,
        ttl: int = 1800,
        min_interval: float = 0.35,
        tokens: Optional[Dict[str, Dict[str, str]]] = None,
        timeout: int = 45,
    ):
        self.cache_dir = cache_dir
        self.ttl = ttl
        self.min_interval = min_interval
        self.tokens = tokens or {}
        self.timeout = timeout
        self.calls = 0
        self.cached = 0
        self._last: Dict[str, float] = {}
        self._lock = threading.Lock()

    def _wait_turn(self, host: str) -> None:
        with self._lock:
            now = time.monotonic()
            wait = self._last.get(host, 0) + self.min_interval - now
            self._last[host] = max(now, self._last.get(host, 0) + self.min_interval)
        if wait > 0:
            time.sleep(wait)

    def _cache_path(self, url: str) -> Optional[str]:
        if not self.cache_dir or self.ttl <= 0:
            return None
        digest = hashlib.sha256(url.encode()).hexdigest()
        return os.path.join(self.cache_dir, digest[:2], digest + ".json")

    def get(self, url: str, params: Optional[dict] = None, accept: str = "application/json") -> Optional[str]:
        """Return the body as text, None for 404, or raise SourceError."""
        if params:
            query = urllib.parse.urlencode(params, doseq=True)
            url = f"{url}{'&' if '?' in url else '?'}{query}"
        path = self._cache_path(url)
        if path and os.path.exists(path) and time.time() - os.path.getmtime(path) < self.ttl:
            try:
                with open(path, encoding="utf-8") as fh:
                    self.cached += 1
                    return json.load(fh)["body"]
            except (OSError, ValueError, KeyError):
                pass

        host = urllib.parse.urlsplit(url).netloc.lower()
        headers = {"User-Agent": USER_AGENT, "Accept": accept}
        headers.update(self.tokens.get(host, {}))
        last = "unknown error"
        for attempt in range(4):
            self._wait_turn(host)
            request = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    self.calls += 1
                    charset = response.headers.get_content_charset() or "utf-8"
                    body = response.read().decode(charset, "replace")
                break
            except urllib.error.HTTPError as error:
                self.calls += 1
                if error.code == 404:
                    return None
                retry_after = error.headers.get("retry-after")
                if error.code in (429, 502, 503, 504):
                    wait = int(retry_after) if retry_after and retry_after.isdigit() else 4 * 2 ** attempt
                    time.sleep(min(wait, 90))
                    last = f"HTTP {error.code}"
                    continue
                raise SourceError(f"HTTP {error.code} from {host}") from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException) as error:
                # HTTPException covers an answer cut off half way (IncompleteRead): ask again
                last = str(getattr(error, "reason", error)) or type(error).__name__
                time.sleep(2 * (attempt + 1))
        else:
            raise SourceError(f"{host} kept failing: {last}")

        if path:
            try:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    json.dump({"url": url, "body": body}, fh)
            except OSError:
                pass
        return body

    def json(self, url: str, params: Optional[dict] = None) -> Any:
        body = self.get(url, params)
        if body is None:
            return None
        try:
            return json.loads(body)
        except ValueError:
            raise SourceError(f"{urllib.parse.urlsplit(url).netloc} did not return JSON") from None
