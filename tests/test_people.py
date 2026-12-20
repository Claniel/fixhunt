import contextlib
import io
import re
import unittest
from datetime import datetime, timezone

import _path  # noqa: F401
from fixhunt import cli
from fixhunt.people import find_through_people, is_seed

NOW = datetime(2026, 12, 20, tzinfo=timezone.utc)


def repo(name, stars=500, **extra):
    node = {
        "nameWithOwner": name,
        "stargazerCount": stars,
        "isArchived": False,
        "isFork": False,
        "isPrivate": False,
        "hasIssuesEnabled": True,
        "owner": {"login": name.split("/")[0]},
    }
    node.update(extra)
    return node


class FakeClient:
    """Contributors and merged pull requests from a table. No network."""

    def __init__(self, contributors, merged):
        self.contributors = contributors
        self.merged = merged
        self.queries = []

    def rest(self, path):
        name = re.match(r"/repos/([^?]+)/contributors", path).group(1)
        return self.contributors[name]

    def graphql(self, query, variables):
        self.queries.append(variables["q"])
        login = re.search(r"author:(\S+)", variables["q"]).group(1)
        nodes = [{"repository": r} for r in self.merged.get(login, [])]
        return {"search": {"nodes": nodes}}, []


def user(login, kind="User"):
    return {"login": login, "type": kind}


class PeopleTest(unittest.TestCase):
    def setUp(self):
        self.client = FakeClient(
            contributors={
                "seed/one": [user("alice"), user("renovate[bot]"), user("dependabot", "Bot"), user("bob"), user("carol"), user("dave")],
                "seed/two": [user("bob"), user("erin")],
            },
            merged={
                "alice": [repo("big/shared", 9000), repo("small/tiny", 3), repo("seed/two")],
                "bob": [repo("big/shared", 9000), repo("other/lib", 800), repo("old/gone", 900, isArchived=True)],
                "carol": [repo("other/lib", 800), repo("secret/app", 5000, isPrivate=True), repo("carol2/fork", 700, isFork=True)],
                "dave": [repo("noissues/x", 900, hasIssuesEnabled=False), repo("big/shared", 9000)],
                "erin": [repo("erin/elsewhere", 100)],
                "me": [repo("seed/one"), repo("seed/two"), repo("private/thing", isPrivate=True)],
            },
        )

    def test_ranks_by_people_then_stars(self):
        found, via = find_through_people(self.client, ["seed/one"], people=4, now=NOW)

        self.assertEqual(found, ["big/shared", "other/lib", "seed/two"])
        self.assertEqual(via["big/shared"], ["alice", "bob", "dave"])
        self.assertEqual(via["other/lib"], ["bob", "carol"])

    def test_skips_bots_and_respects_the_people_limit(self):
        find_through_people(self.client, ["seed/one"], people=2, now=NOW)

        asked = [re.search(r"author:(\S+)", q).group(1) for q in self.client.queries]
        self.assertEqual(asked, ["alice", "bob"])

    def test_never_returns_private_archived_forked_or_small_projects(self):
        found, _ = find_through_people(self.client, ["seed/one"], people=10, min_stars=50, now=NOW)

        for name in ("secret/app", "old/gone", "carol2/fork", "noissues/x", "small/tiny"):
            self.assertNotIn(name, found)

    def test_seed_projects_are_not_suggested_again(self):
        found, _ = find_through_people(self.client, ["seed/one", "seed/two"], people=10, now=NOW)

        self.assertNotIn("seed/two", found)
        self.assertIn("erin/elsewhere", found)

    def test_start_from_a_person(self):
        found, via = find_through_people(self.client, ["@me"], people=10, now=NOW)

        self.assertEqual(found[0], "big/shared")
        self.assertNotIn("me", [p for people in via.values() for p in people])
        self.assertIn("is:pr is:merged author:me -user:me merged:>=2025-12-20 archived:false", self.client.queries)

    def test_limit(self):
        found, _ = find_through_people(self.client, ["seed/one"], people=10, limit=1, now=NOW)

        self.assertEqual(found, ["big/shared"])

    def test_seed_format(self):
        for good in ("owner/name", "@someone", "@a-b"):
            self.assertTrue(is_seed(good), good)
        for bad in ("someone", "@", "@-x", "a/b/c", "@bad name"):
            self.assertFalse(is_seed(bad), bad)

    def test_cli_rejects_a_bad_seed(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            cli.main(["--contributors-of", "not a repo"])


if __name__ == "__main__":
    unittest.main()
