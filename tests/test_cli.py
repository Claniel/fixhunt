import contextlib
import io
import unittest

import _path  # noqa: F401
from fixhunt import cli
from fixhunt.presets import PRESETS


def targets(*argv):
    parser = cli.build_parser()
    args = parser.parse_args(list(argv))
    return cli._targets_from_flags(args, parser)


class CliTest(unittest.TestCase):
    def test_source_flags(self):
        self.assertEqual(
            targets("--source", "gitlab", "--host", "https://gitlab.gnome.org/", "--project", "GNOME/gnome-calculator"),
            [{"source": "gitlab", "host": "gitlab.gnome.org", "project": "GNOME/gnome-calculator"}],
        )
        self.assertEqual(
            targets("--gitea-host", "codeberg.org", "--project", "forgejo/forgejo", "--label", "good first issue"),
            [{"source": "gitea", "host": "codeberg.org", "project": "forgejo/forgejo", "labels": ["good first issue"]}],
        )
        self.assertEqual(
            targets("--source", "bugzilla", "--product", "Firefox", "--keyword", "good-first-bug"),
            [{"source": "bugzilla", "host": "bugzilla.mozilla.org", "product": "Firefox", "keywords": ["good-first-bug"]}],
        )
        self.assertEqual(
            targets("--jira-host", "issues.apache.org/jira", "--project", "kafka"),
            [{"source": "jira", "host": "issues.apache.org/jira", "project": "KAFKA"}],
        )
        self.assertEqual(targets("--source", "launchpad", "--project", "nova")[0]["host"], "launchpad.net")
        self.assertEqual(targets("--repo", "a/b"), [])

    def test_bad_combinations(self):
        for argv in (["--source", "gitlab"], ["--source", "gitlab", "--project", "nogroup"], ["--gitlab-host", "x", "--source", "gitea", "--project", "a/b"]):
            with self.subTest(argv=argv), self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                targets(*argv)

    def test_list_presets_and_scan_word(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cli.main(["scan", "--list-presets"]), 0)
        text = out.getvalue()
        self.assertIn("newcomers:", text)
        self.assertIn("(bugzilla on bugs.kde.org)", text)

    def test_presets_are_valid(self):
        for name, preset in PRESETS.items():
            for target in cli.preset_targets(name):
                with self.subTest(preset=name, target=target):
                    self.assertTrue(target.get("project") or target.get("product") or target.get("jql") or target.get("keywords"))

    def test_bad_difficulty(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            cli.main(["--repo", "a/b", "--difficulty", "medium"])

class PopularPresetTest(unittest.TestCase):
    def test_one_search_per_language_with_a_recent_date(self):
        queries = cli.preset_searches("popular", today=cli.date(2026, 12, 21))
        self.assertEqual(len(queries), 10)
        self.assertIn("language:C# stars:>3000 help-wanted-issues:>2 pushed:>2026-12-07 archived:false", queries)
        self.assertEqual(cli.preset_searches("minecraft"), [])

    def test_the_preset_runs_its_searches_and_keeps_its_name(self):
        seen = []

        def fake_search(client, query, limit):
            seen.append((query.split()[0], limit))
            return ["x/" + query.split()[0].split(":")[1]]

        def fake_scan(context, targets, options, progress):
            return {"preset": options["preset"], "count": len(targets)}

        saved = cli.find_token, cli.Client, cli.search_repos, cli.scan, cli.to_json
        cli.find_token, cli.Client = (lambda token: "token"), (lambda token: object())
        cli.search_repos, cli.scan = fake_search, fake_scan
        cli.to_json = lambda report: f"{report['preset']} {report['count']}"
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["--preset", "popular", "--json", "--no-cache", "--quiet"])
        finally:
            cli.find_token, cli.Client, cli.search_repos, cli.scan, cli.to_json = saved
        self.assertEqual(code, 0)
        self.assertEqual(seen[0], ("language:Python", 8))
        self.assertEqual(len(seen), 10)
        self.assertEqual(out.getvalue(), "popular 10")


class SearchTest(unittest.TestCase):
    def test_every_search_is_scanned(self):
        queries, scanned = [], []

        def fake_search(client, query, limit):
            queries.append(query)
            return {"language:go": ["a/go", "a/both"], "language:rust": ["a/rust", "a/both"]}[query]

        def fake_scan(context, targets, options, progress):
            scanned.extend(t["project"] for t in targets)
            return {"source": options["source"]}

        saved = cli.find_token, cli.Client, cli.search_repos, cli.scan, cli.to_json
        cli.find_token, cli.Client = (lambda token: "token"), (lambda token: object())
        cli.search_repos, cli.scan, cli.to_json = fake_search, fake_scan, (lambda report: report["source"])
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cli.main(["--search", "language:go", "--search", "language:rust", "--json", "--no-cache", "--quiet"])
        finally:
            cli.find_token, cli.Client, cli.search_repos, cli.scan, cli.to_json = saved
        self.assertEqual(code, 0)
        self.assertEqual(queries, ["language:go", "language:rust"])
        self.assertEqual(scanned, ["a/go", "a/both", "a/rust"])
        self.assertEqual(out.getvalue(), 'the search "language:go" and the search "language:rust"')


if __name__ == "__main__":
    unittest.main()
