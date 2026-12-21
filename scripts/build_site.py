"""Rebuild the web pages from the reports already in site/, without scanning anything.

Handy after a change to the page design. Run from the repository root:

    python scripts/build_site.py            # rewrite the pages in site/
    python scripts/build_site.py site out   # write a copy of the site into out/
"""

import json
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from fixhunt import web  # noqa: E402
from fixhunt.report import write_site  # noqa: E402


def main(source: str = "site", target: str = "") -> int:
    target = target or source
    if os.path.abspath(target) != os.path.abspath(source):
        if os.path.exists(target):
            shutil.rmtree(target)
        shutil.copytree(source, target)
    for name in web.NAV:
        folder = os.path.join(target, web.PAGES[name].path)
        path = os.path.join(folder, "report.json")
        if not os.path.exists(path):
            print(f"skipped {name}: no report.json")
            continue
        with open(path, encoding="utf-8") as fh:
            report = json.load(fh)
        changed = write_site(report, folder)
        print(f"{'rebuilt' if changed else 'unchanged'} {folder}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:3]))
