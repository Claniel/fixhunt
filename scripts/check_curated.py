"""Download every curated policy page and confirm each quote is still on it.

Run from the repository root:  python scripts/check_curated.py
"""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from fixhunt.curated import CURATED  # noqa: E402
from fixhunt.http import Http  # noqa: E402
from fixhunt.policy import html_to_text  # noqa: E402


def normal(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", text).strip().lower()


def main() -> int:
    http = Http(cache_dir=None, min_interval=1.0)
    failed = 0
    for entry in CURATED:
        page = http.get(entry.url, accept="text/html")
        if not page:
            print(f"MISSING  {entry.project}: {entry.url}")
            failed += 1
            continue
        text = normal(html_to_text(page))
        for quote in entry.quotes:
            ok = normal(quote) in text
            failed += not ok
            print(f"{'ok      ' if ok else 'CHANGED '} {entry.project}: {quote[:70]}")
    print(f"\n{len(CURATED)} projects, {failed} problem(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
