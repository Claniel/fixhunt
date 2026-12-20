import json
import tempfile
import unittest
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
        self.assertIn("| [owner/plugin](#ownerplugin) | Forbids AI | 3 | 1 |", text)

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


if __name__ == "__main__":
    unittest.main()
