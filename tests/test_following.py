import contextlib
import io
import unittest
from datetime import datetime, timezone

import _path  # noqa: F401
from fixhunt import cli
from fixhunt.github import GitHubError
from fixhunt.people import PERSON_QUERY, find_through_following
from fixhunt.report import to_html, to_markdown, to_terminal
from fixhunt.scan import scan_one
from fixhunt.sources import Context, make_target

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
    """People, who they follow and their projects from a table. No network.

    Logins missing from the table answer like GitHub does for organizations: no user, NOT_FOUND.
    """

    def __init__(self, people, remaining=None, broken=False):
        self.people = people
        self.remaining = remaining
        self.broken = broken
        self.asked = []
        self.variables = []

    def graphql(self, query, variables):
        if self.broken:
            raise GitHubError("GitHub rejected the token (401).")
        login = variables["login"]
        self.asked.append(login)
        self.variables.append(variables)
        entry = self.people.get(login)
        if entry is None:
            return {"user": None}, [{"type": "NOT_FOUND", "message": f"Could not resolve to a User with the login of '{login}'."}]

        def users(logins):
            return {"nodes": [{"login": l, "followers": {"totalCount": self.people.get(l, {}).get("fans", 0)}} for l in logins]}

        user = {"login": login}
        if variables["expand"]:
            user["following"] = users(entry.get("follows", []))
        if variables["followers"]:
            user["followers"] = users(entry.get("followed_by", []))
        data = {"user": user}
        if variables["collect"]:
            user["repositories"] = {"nodes": entry.get("own", [])}
            data["search"] = {"nodes": [{"repository": r} for r in entry.get("merged", [])]}
        if variables["starred"]:
            user["starredRepositories"] = {"nodes": entry.get("starred", [])[: variables["stars"]]}
        return data, []


def walk(client, seeds=("@seed",), **options):
    options.setdefault("now", NOW)
    options.setdefault("jobs", 1)
    return find_through_following(client, list(seeds), **options)


class FollowingTest(unittest.TestCase):
    def setUp(self):
        self.people = {
            "seed": {"follows": ["alice", "bob", "deploy-bot"], "followed_by": ["fan"], "own": [repo("seed/mine", 9000)]},
            "alice": {
                "fans": 50,
                "follows": ["carol", "bob", "seed"],
                "own": [repo("alice/lib", 800), repo("alice/secret", 99999, isPrivate=True), repo("alice/fork", 900, isFork=True)],
                "merged": [repo("big/shared", 9000), repo("seed/mine", 9000), repo("Big/Shared", 9000)],
            },
            "bob": {
                "fans": 900,
                "follows": ["carol", "dave", "alice"],
                "own": [repo("bob/old", 700, isArchived=True), repo("bob/tiny", 3)],
                "merged": [repo("big/shared", 9000), repo("other/lib", 300), repo("hidden/app", 5000, isPrivate=True)],
            },
            "carol": {"fans": 10, "follows": ["erin"], "merged": [repo("other/lib", 300), repo("noissues/x", 900, hasIssuesEnabled=False)]},
            "dave": {"fans": 20, "follows": [], "own": [repo("dave/tool", 400)]},
            "erin": {"fans": 5, "own": [repo("erin/deep", 100)]},
            "fan": {"fans": 1, "own": [repo("fan/thing", 5000)]},
        }
        self.client = FakeClient(self.people)

    def test_breadth_first_with_ranking_and_who_led_there(self):
        found, via, summary = walk(self.client)

        # bob has more followers than alice, carol is followed by both of them
        self.assertEqual(self.client.asked, ["seed", "bob", "alice", "carol", "dave"])
        self.assertEqual(found, ["big/shared", "other/lib", "alice/lib", "dave/tool"])
        self.assertEqual(via["big/shared"], ["alice", "bob"])
        self.assertEqual(via["other/lib"], ["bob", "carol"])
        self.assertEqual(summary["people"], ["bob", "alice", "carol", "dave"])
        self.assertEqual(summary["projects"], 4)

    def test_nobody_is_looked_at_twice_and_no_project_is_listed_twice(self):
        found, _, _ = walk(self.client, seeds=["@seed", "seed", "@SEED"], depth=3)

        self.assertEqual(len(self.client.asked), len({login.lower() for login in self.client.asked}))
        self.assertEqual(self.client.asked.count("seed"), 1)
        self.assertEqual(len(found), len({name.lower() for name in found}))
        self.assertIn("erin/deep", found)

    def test_depth_limit(self):
        found, _, summary = walk(self.client, depth=1)

        self.assertEqual(summary["people"], ["bob", "alice"])
        self.assertNotIn("carol", self.client.asked)
        self.assertNotIn("dave/tool", found)
        # the last step does not ask who they follow
        self.assertEqual([v["expand"] for v in self.client.variables], [True, False, False])

    def test_cap_on_people(self):
        _, _, summary = walk(self.client, max_people=3, jobs=2)

        self.assertEqual(summary["people"], ["bob", "alice", "carol"])
        self.assertEqual(len(self.client.asked), 4)

    def test_followers_only_with_the_flag(self):
        found, _, summary = walk(self.client, depth=1)
        self.assertNotIn("fan", summary["people"])
        self.assertFalse(any(v["followers"] for v in self.client.variables))

        client = FakeClient(self.people)
        found, via, summary = walk(client, depth=1, with_followers=True)
        self.assertEqual(summary["people"], ["bob", "alice", "fan"])
        self.assertEqual(via["fan/thing"], ["fan"])
        self.assertTrue(client.variables[0]["followers"])

    def test_bots_and_organizations_are_skipped(self):
        self.people["seed"]["follows"].append("acme")  # GitHub has no user called acme: an organization
        _, via, summary = walk(self.client, seeds=["@seed", "@helper-bot"])

        self.assertNotIn("deploy-bot", self.client.asked)
        self.assertNotIn("helper-bot", self.client.asked)
        self.assertIn("acme", self.client.asked)
        self.assertNotIn("acme", summary["people"])
        self.assertEqual(summary["not_people"], ["helper-bot", "acme"])
        self.assertFalse(any("acme" in people for people in via.values()))

    def test_private_and_unfit_projects_are_never_listed(self):
        found, _, _ = walk(self.client, depth=3, max_people=100, limit=100, min_stars=50, with_followers=True)

        for name in ("alice/secret", "hidden/app", "alice/fork", "bob/old", "bob/tiny", "noissues/x"):
            self.assertNotIn(name, found)
        self.assertIn("privacy: PUBLIC", PERSON_QUERY)

    def test_projects_of_the_seeds_are_not_suggested(self):
        found, _, _ = walk(self.client, limit=100)

        self.assertNotIn("seed/mine", found)
        self.assertNotIn("seed", [v["login"] for v in self.client.variables if v["collect"]])

    def test_limit_and_min_stars(self):
        found, _, _ = walk(self.client, limit=1)
        self.assertEqual(found, ["big/shared"])

        found, _, _ = walk(FakeClient(self.people), min_stars=500, limit=100)
        self.assertEqual(found, ["big/shared", "alice/lib"])

    def test_merged_pull_requests_of_the_last_year(self):
        walk(self.client, depth=1)

        self.assertEqual(self.client.variables[1]["q"], "is:pr is:merged author:bob -user:bob merged:>=2025-12-20 archived:false")

    def test_stops_when_the_rate_limit_is_low(self):
        _, _, summary = walk(FakeClient(self.people, remaining=50), reserve=100)

        self.assertEqual(summary["people"], [])
        self.assertTrue(summary["stopped"])

    def test_raises_when_every_lookup_fails(self):
        with self.assertRaises(GitHubError):
            walk(FakeClient(self.people, broken=True))


class StarsTest(unittest.TestCase):
    def setUp(self):
        self.people = {
            "seed": {"follows": ["alice", "bob", "carol"], "starred": [repo("seed/fav", 9000)]},
            "alice": {"fans": 30, "own": [repo("alice/lib", 800)], "starred": [repo("popular/thing", 90000), repo("big/shared", 9000)]},
            "bob": {
                "fans": 20,
                "merged": [repo("big/shared", 9000)],
                "starred": [
                    repo("big/shared", 9000),  # he also worked on it: counts once, as work
                    repo("popular/thing", 90000),
                    repo("lonely/star", 50000),
                    repo("seed/mine", 9000),
                    repo("secret/starred", 99999, isPrivate=True),
                    repo("old/starred", 9999, isArchived=True),
                    repo("fork/starred", 9999, isFork=True),
                    repo("noissues/starred", 9999, hasIssuesEnabled=False),
                    repo("tiny/starred", 3),
                ],
            },
            "carol": {"fans": 10, "own": [repo("carol/tool", 60)], "starred": [repo("popular/thing", 90000), repo("POPULAR/thing", 90000)]},
        }

    def test_off_by_default(self):
        client = FakeClient(self.people)
        found, _, summary = walk(client, limit=100)

        self.assertFalse(any(v["starred"] for v in client.variables))
        self.assertEqual(found, ["big/shared", "alice/lib", "carol/tool"])
        self.assertEqual(summary["starred_by"], {})

    def test_stars_count_half_as_much_as_work(self):
        client = FakeClient(self.people)
        found, via, summary = walk(client, limit=100, with_stars=True)

        # popular/thing: three stars (3) beat one contribution (2) and tie with big/shared (one contribution
        # and one star), where the contribution wins. lonely/star: one star (1) never beats a contribution,
        # however many stars it has on GitHub
        self.assertEqual(found, ["big/shared", "popular/thing", "alice/lib", "carol/tool", "lonely/star"])
        self.assertEqual(via["popular/thing"], [])
        self.assertEqual(via["big/shared"], ["bob"])
        self.assertEqual(summary["starred_by"], {"big/shared": ["alice"], "popular/thing": ["alice", "bob", "carol"], "lonely/star": ["bob"]})
        self.assertEqual(summary["projects"], 5)

    def test_starred_projects_follow_the_same_rules(self):
        client = FakeClient(self.people)
        found, _, summary = walk(client, limit=100, with_stars=True)

        for name in ("seed/fav", "seed/mine", "secret/starred", "old/starred", "fork/starred", "noissues/starred", "tiny/starred"):
            self.assertNotIn(name, found)
            self.assertNotIn(name, summary["starred_by"])
        self.assertEqual(len(found), len({name.lower() for name in found}))
        # the seed only shows the way, its stars are never asked for
        self.assertFalse(client.variables[0]["starred"])
        self.assertTrue(all(v["starred"] for v in client.variables[1:]))
        self.assertEqual(client.variables[1]["stars"], 20)

    def test_a_contributor_who_also_starred_counts_once(self):
        _, via, summary = walk(FakeClient(self.people), limit=100, with_stars=True)

        self.assertNotIn("bob", summary["starred_by"]["big/shared"])
        self.assertIn("bob", via["big/shared"])


class FollowingCliTest(unittest.TestCase):
    def run_cli(self, argv, walk_result):
        seen = {}

        def fake_walk(client, seeds, **options):
            seen["seeds"], seen["options"] = list(seeds), options
            return walk_result

        def fake_scan(context, targets, options, progress):
            seen["targets"] = targets
            return {"preset": options["preset"], "source": options["source"]}

        saved = cli.find_token, cli.Client, cli.find_through_following, cli.scan, cli.to_json
        cli.find_token, cli.Client = (lambda token: "token"), (lambda token: FakeClient({}))
        cli.find_through_following, cli.scan = fake_walk, fake_scan
        cli.to_json = lambda report: f"{report['preset']}|{report['source']}"
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                code = cli.main(argv + ["--json", "--no-cache"])
        finally:
            cli.find_token, cli.Client, cli.find_through_following, cli.scan, cli.to_json = saved
        return code, out.getvalue(), seen

    def test_options_reach_the_walk_and_the_people_reach_the_report(self):
        result = (["big/shared", "a/b"], {"big/shared": ["alice", "bob"], "a/b": ["carol"]},
                  {"people": ["alice", "bob", "carol"], "projects": 2, "not_people": ["acme"], "failed": [], "stopped": ""})
        code, out, seen = self.run_cli(
            ["--following-of", "@seed", "--following-of", "other", "--depth", "3", "--max-people", "9", "--with-followers",
             "--limit", "5", "--min-stars", "10", "--repo", "a/b"],
            result,
        )
        self.assertEqual(code, 0)
        self.assertEqual(seen["seeds"], ["@seed", "other"])
        options = seen["options"]
        self.assertEqual((options["depth"], options["max_people"], options["limit"], options["min_stars"]), (3, 9, 5, 10))
        self.assertTrue(options["with_followers"])
        # a/b came from --repo and from the walk: scanned once, with the person who led to it
        self.assertEqual([(t["project"], t.get("via")) for t in seen["targets"]], [("a/b", ["carol"]), ("big/shared", ["alice", "bob"])])
        self.assertEqual(
            out,
            "None|repositories given on the command line and the projects of the people @seed, @other follow "
            "or who follow them, up to 3 steps away",
        )

    def test_the_people_preset_keeps_its_name_and_settings(self):
        code, out, seen = self.run_cli(
            ["--preset", "people"], ([], {}, {"people": [], "projects": 0, "not_people": [], "failed": [], "stopped": ""})
        )
        self.assertEqual(code, 1)  # nothing found, nothing to scan
        self.assertEqual(seen["options"]["max_people"], 40)
        self.assertTrue(seen["options"]["with_stars"])
        self.assertTrue(all(s.startswith("@") for s in seen["seeds"]))

        result = (["x/y"], {"x/y": ["alice"]}, {"people": ["alice"], "projects": 1, "not_people": [], "failed": [], "stopped": ""})
        code, out, seen = self.run_cli(["--preset", "people", "--max-people", "5"], result)
        self.assertEqual(code, 0)
        self.assertEqual(seen["options"]["max_people"], 5)
        self.assertEqual(out, "people|the people preset")

    def test_stars_on_and_off(self):
        empty = ([], {}, {"people": [], "projects": 0, "not_people": [], "failed": [], "stopped": ""})
        for argv, wanted in (
            (["--following-of", "@a"], False),
            (["--following-of", "@a", "--with-stars"], True),
            (["--preset", "people", "--no-stars"], False),
        ):
            with self.subTest(argv=argv):
                _, _, seen = self.run_cli(argv, empty)
                self.assertIs(seen["options"]["with_stars"], wanted)
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            cli.main(["--following-of", "@a", "--with-stars", "--no-stars"])

    def test_who_starred_reaches_the_targets(self):
        result = (["big/shared", "popular/thing"], {"big/shared": ["alice"], "popular/thing": []},
                  {"people": ["alice", "bob"], "projects": 2, "starred_by": {"big/shared": ["bob"], "popular/thing": ["alice", "bob"]},
                   "not_people": [], "failed": [], "stopped": ""})
        code, out, seen = self.run_cli(["--following-of", "@seed", "--with-stars", "--repo", "popular/thing"], result)

        self.assertEqual(code, 0)
        self.assertEqual(
            [(t["project"], t.get("via"), t.get("starred_by")) for t in seen["targets"]],
            [("popular/thing", None, ["alice", "bob"]), ("big/shared", ["alice"], ["bob"])],
        )
        self.assertTrue(out.endswith("and the projects they starred"))

    def test_bad_seeds_and_values(self):
        for argv in (["--following-of", "owner/name"], ["--following-of", "@bad name"], ["--following-of", "@a", "--depth", "0"]):
            with self.subTest(argv=argv), self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                cli.main(argv)


class ViaInReportTest(unittest.TestCase):
    def test_scan_keeps_who_led_to_a_project(self):
        record = scan_one(Context(None, None), make_target("github", project="a/b", via=["alice"], starred_by=["bob"]), {})
        self.assertEqual(record["via"], ["alice"])
        self.assertEqual(record["starred_by"], ["bob"])

    def test_who_starred_it(self):
        report = {
            "tool": "fixhunt 0.2.0", "generated": "2026-12-21T05:00:00Z", "source": "a test", "preset": "people",
            "totals": {"repos": 2, "candidates": 0, "errors": 0},
            "repos": [
                {"repo": "big/shared", "url": "https://github.com/big/shared", "issues": [], "hidden": {}, "policy": {"label": "none"},
                 "via": ["alice"], "starred_by": ["bob", "carol"]},
                {"repo": "popular/thing", "url": "https://github.com/popular/thing", "issues": [], "hidden": {},
                 "policy": {"label": "none"}, "starred_by": ["dave"]},
            ],
        }
        text = to_terminal(report, color=False)
        self.assertIn("Found through @alice, starred by @bob, @carol", text)
        self.assertIn("Starred by @dave", text)
        self.assertIn("Starred by @dave.", to_markdown(report))
        page = to_html(report)
        self.assertIn('Found through <a href="https://github.com/alice">@alice</a>, starred by <a href="https://github.com/bob">@bob</a>', page)
        self.assertIn('<div class="meta via">Starred by <a href="https://github.com/dave">@dave</a></div>', page)

    def test_every_format_names_the_people(self):
        report = {
            "tool": "fixhunt 0.2.0", "generated": "2026-12-21T05:00:00Z", "source": "a test", "preset": "people",
            "totals": {"repos": 1, "candidates": 0, "errors": 0},
            "repos": [{"repo": "big/shared", "url": "https://github.com/big/shared", "stars": 9000, "issues": [], "hidden": {},
                       "policy": {"label": "none"}, "via": ["alice", "bob", "carol", "dave", "erin", "frank"]}],
        }
        self.assertIn("Found through @alice, @bob, @carol and 3 more", to_terminal(report, color=False))
        self.assertIn("Found through @alice, @bob, @carol, @dave, @erin, @frank.", to_markdown(report))
        page = to_html(report)
        self.assertIn('Found through <a href="https://github.com/alice">@alice</a>', page)
        self.assertIn(" and 1 more", page)
        self.assertIn('href="../people/" aria-current="page"', page)
        self.assertIn("projects found through people", page)


if __name__ == "__main__":
    unittest.main()
