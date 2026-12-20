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


if __name__ == "__main__":
    unittest.main()
