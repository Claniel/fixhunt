import base64
import hashlib
import json
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

import _path  # noqa: F401
from fixhunt.report import to_html, to_markdown, to_terminal, write_site

REPORT = {
    "tool": "fixhunt 0.1.0",
    "generated": "2026-12-20T05:00:00Z",
    "source": "a test",
    "totals": {"repos": 2, "candidates": 1, "errors": 1},
    "repos": [
        {
            "repo": "owner/plugin", "url": "https://github.com/owner/plugin", "description": "A <plugin>",
            "stars": 1234, "language": "Java", "archived": False, "open_issues": 10,
            "health": {"merged_prs_90d": 5, "outside_prs_90d": 3, "outside_authors": 2, "sampled": 5},
            "policy": {"label": "forbids", "evidence": [{"file": "CONTRIBUTING.md", "line": 3, "text": "No AI code.",
                       "signal": "forbids", "url": "https://github.com/owner/plugin/blob/main/CONTRIBUTING.md#L3"}],
                       "files_checked": ["CONTRIBUTING.md"]},
            "issues": [{"number": 7, "title": "Crash | on <join>", "url": "https://github.com/owner/plugin/issues/7",
                        "score": 70, "reasons": ["labelled bug"], "flags": [], "labels": ["bug"]}],
            "hidden": {"has open PR": 2, "claimed": 1},
        },
        {"repo": "owner/gone", "url": "https://github.com/owner/gone", "error": "repository not found"},
    ],
}


class _Inline(HTMLParser):
    """Collects the text of inline scripts (not JSON-LD data) and style blocks."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts, self.styles, self.inside = [], [], None

    def handle_starttag(self, tag, attrs):
        if tag == "style" or (tag == "script" and not dict(attrs).get("type")):
            self.inside = tag
            (self.scripts if tag == "script" else self.styles).append("")

    def handle_endtag(self, tag):
        if tag == self.inside:
            self.inside = None

    def handle_data(self, data):
        if self.inside:
            target = self.scripts if self.inside == "script" else self.styles
            target[-1] += data


def inline_blocks(page):
    parser = _Inline()
    parser.feed(page)
    return parser.scripts, parser.styles


class ReportTest(unittest.TestCase):
    def test_terminal(self):
        text = to_terminal(REPORT, color=False)
        self.assertIn("owner/plugin", text)
        self.assertIn("Forbids AI", text)
        self.assertIn("#7", text)
        self.assertIn("2 have an open PR, 1 is claimed", text)
        self.assertIn("could not scan: repository not found", text)

    def test_markdown_escapes_pipes(self):
        text = to_markdown(REPORT)
        self.assertIn("Crash \\| on <join>", text)
        self.assertIn("| [owner/plugin](#ownerplugin) | Forbids AI | 3 | 0 | 1 | 0 |", text)

    def test_html_escapes(self):
        page = to_html(REPORT)
        self.assertIn("Crash | on &lt;join&gt;", page)
        self.assertIn("A &lt;plugin&gt;", page)
        self.assertNotIn("<join>", page)

    def test_site_skips_date_only_changes(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertTrue(write_site(REPORT, folder))
            again = dict(REPORT, generated="2026-12-21T05:00:00Z")
            self.assertFalse(write_site(again, folder))
            changed = json.loads(json.dumps(REPORT))
            changed["repos"][0]["issues"][0]["score"] = 71
            self.assertTrue(write_site(changed, folder))
            self.assertTrue((Path(folder) / "index.html").exists())
            self.assertTrue((Path(folder) / "report.md").exists())
            # same data, but an older page layout: the page is rebuilt
            (Path(folder) / "index.html").write_text("<p>old layout</p>", encoding="utf-8")
            self.assertTrue(write_site(changed, folder))
            self.assertFalse(write_site(dict(changed, generated="2026-12-22T05:00:00Z", tool="fixhunt 9"), folder))

    def test_difficulty_and_sources_on_the_page(self):
        report = json.loads(json.dumps(REPORT))
        report["preset"] = "newcomers"
        repo = report["repos"][0]
        repo.update(source="bugzilla", host="bugs.kde.org", stars=None, health=None)
        repo["issues"][0].update(ref="bug 7", difficulty={"level": "easy", "explicit": False, "reasons": ["typo"]})
        page = to_html(report)
        self.assertIn('data-difficulty="easy"', page)
        self.assertIn('class="lvl easy est"', page)
        self.assertIn(">easy?<", page)
        self.assertIn('name="difficulty" value="hard"', page)
        self.assertIn('<li class="host">bugs.kde.org</li>', page)
        self.assertIn('href="../newcomers/" aria-current="page"', page)
        self.assertIn('href="../popular/"', page)
        report["preset"] = "popular"
        page = to_html(report)
        self.assertIn('href="../popular/" aria-current="page"', page)
        self.assertIn('href="../newcomers/"', page)
        self.assertIn("Popular projects asking for help", page)
        self.assertIn("bug 7", to_terminal(report, color=False))
        self.assertIn("| easy? (typo) |", to_markdown(report))

    def test_only_inline_blocks_with_a_hash_may_run(self):
        page = to_html(dict(REPORT, preset="minecraft"))
        csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', page).group(1).replace("&#x27;", "'")
        self.assertIn("default-src 'none'", csp)
        self.assertNotIn("unsafe-inline", csp)
        blocks, styles = inline_blocks(page)
        self.assertEqual((len(blocks), len(styles)), (2, 1))
        for text in blocks + styles:
            digest = base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()
            self.assertIn(f"'sha256-{digest}'", csp)
        self.assertNotIn(" style=", page)
        self.assertNotIn("https://fonts.", page)
        self.assertIn('<link rel="canonical" href="https://claniel.github.io/fixhunt/">', page)
        start = page.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
        data = json.loads(page[start:page.index("</script>", start)])
        self.assertEqual(data["about"]["codeRepository"], "https://github.com/Claniel/fixhunt")

    def test_a_custom_page_links_to_the_live_site(self):
        page = to_html(REPORT, root="", in_site=False, with_font=False)
        self.assertNotIn('rel="canonical"', page)
        self.assertNotIn("@font-face", page)
        self.assertIn('href="https://claniel.github.io/fixhunt/newcomers/"', page)
        self.assertNotIn('aria-current="page">', page)

    def test_site_writes_the_font_once_at_the_root(self):
        with tempfile.TemporaryDirectory() as folder:
            nested = Path(folder) / "popular"
            write_site(dict(REPORT, preset="popular"), str(nested))
            write_site(dict(REPORT, preset="minecraft"), folder)
            self.assertTrue((Path(folder) / "assets" / "atkinson-hyperlegible-next.woff2").exists())
            self.assertFalse((nested / "assets").exists())
            self.assertIn('href="../assets/atkinson-hyperlegible-next.woff2"', (nested / "index.html").read_text())
            # the popular page written anywhere else is not part of the site, so it links to the live one
            other = Path(folder) / "elsewhere"
            write_site(dict(REPORT, preset="popular"), str(other))
            self.assertIn('href="https://claniel.github.io/fixhunt/"', (other / "index.html").read_text())


if __name__ == "__main__":
    unittest.main()
