import json
import re
import unittest
from datetime import datetime, timezone
from pathlib import Path

import _path  # noqa: F401
from fixhunt.scan import finish
from fixhunt.sources import bugzilla, gitea, gitlab, jira, launchpad, make_target, name_of

NOW = datetime(2026, 12, 20, tzinfo=timezone.utc)
OPTIONS = {"now": NOW, "max_issues": 40, "days": 730, "follow_links": False}
FIXTURES = Path(__file__).parent / "fixtures"


def load(name):
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


class FakeHttp:
    """Answers from recorded responses and remembers every call. No network."""

    def __init__(self, routes, tokens=None):
        self.routes = routes
        self.tokens = tokens or {}
        self.calls = []

    def _find(self, url, params):
        self.calls.append((url, dict(params or {})))
        for test, answer in self.routes:
            if test(url, params or {}):
                return answer(url, params or {}) if callable(answer) else answer
        return None

    def json(self, url, params=None):
        return self._find(url, params)

    def get(self, url, params=None, accept="application/json"):
        return self._find(url, params)


def ends(suffix):
    return lambda url, params: url.endswith(suffix)


def by_issue(record):
    return {i["ref"]: i for i in record["issues"]}


class GitLabTest(unittest.TestCase):
    def setUp(self):
        data = load("gitlab")
        self.data = data
        self.http = FakeHttp(
            [
                (ends("/issues/543/related_merge_requests"), data["related_merge_requests"]),
                (ends("/issues/543/notes"), data["notes"]),
                (ends("/issues"), data["issues"]),
                (ends("/merge_requests"), data["merged"]),
                (lambda u, p: u.endswith("/repository/tree") and p.get("path") == "", data["tree_root"]),
                (lambda u, p: u.endswith("/repository/tree") and p.get("path") == ".gitlab", data["tree_gitlab"]),
                (lambda u, p: u.endswith("/repository/tree") and p.get("path") == ".gitlab/merge_request_templates", data["tree_templates"]),
                (ends("/CONTRIBUTING.md/raw"), data["contributing"]),
                (ends("Default.md/raw"), data["template"]),
                (ends("/projects/GNOME%2Fgnome-example"), data["project"]),
            ]
        )

    def scan(self, **options):
        target = make_target("gitlab", "gitlab.example.org", project="GNOME/gnome-example")
        record, items, count = gitlab.fetch(self.http, target, dict(OPTIONS, **options))
        return finish(record, items, count, dict(OPTIONS, **options))

    def test_issues_policy_and_health(self):
        record = self.scan(include_taken=True)
        self.assertEqual(record["repo"], "GNOME/gnome-example")
        self.assertEqual(record["stars"], 52)
        self.assertEqual(record["open_issues"], 61)
        self.assertEqual(record["health"]["merged_prs_90d"], 3)
        self.assertEqual(record["health"]["authors"], 2)
        self.assertIsNone(record["health"]["outside_prs_90d"])
        self.assertEqual(record["policy"]["label"], "forbids")
        self.assertIn(".gitlab/merge_request_templates/Default.md", record["policy"]["files_checked"])
        self.assertTrue(record["policy"]["evidence"][0]["url"].endswith("/-/blob/main/CONTRIBUTING.md#L5"))
        issues = by_issue(record)
        self.assertNotIn("#530", issues)  # confidential issues are never shown
        self.assertNotIn("#540", issues)  # feature request
        self.assertIn("has open PR", issues["#543"]["flags"])
        self.assertEqual(len(issues["#543"]["pull_requests"]), 2)
        self.assertEqual(issues["#543"]["difficulty"], {"level": "easy", "explicit": True, "reasons": ["marked 4. Newcomers by the project"]})
        self.assertIn("assigned", issues["#538"]["flags"])

    def test_comments_need_a_token_for_that_host(self):
        record = self.scan()
        self.assertFalse(any(url.endswith("/notes") for url, _ in self.http.calls))
        self.assertTrue(record["caveats"])
        self.http.tokens = {"gitlab.example.org": {"PRIVATE-TOKEN": "x"}}
        record = self.scan(include_taken=True)
        claim = by_issue(record)["#543"]["claim"]
        self.assertEqual(claim["days"], 17)
        self.assertIsNone(claim["by"])  # no identities from other trackers

    def test_taken_issues_are_hidden_by_default(self):
        record = self.scan()
        self.assertEqual(record["hidden"].get("has open PR"), 1)
        self.assertEqual(record["hidden"].get("assigned"), 1)

    def test_missing_project(self):
        http = FakeHttp([])
        record, items, count = gitlab.fetch(http, make_target("gitlab", project="nobody/nothing"), OPTIONS)
        self.assertEqual(record["error"], "project not found")


class GiteaTest(unittest.TestCase):
    def setUp(self):
        data = load("gitea")
        self.http = FakeHttp(
            [
                (ends("/issues/14641/timeline"), data["timeline"]),
                (ends("/issues"), lambda u, p: data["issues"] if p.get("page") == 1 else []),
                (lambda u, p: u.endswith("/pulls") and p.get("state") == "open", data["pulls_open"]),
                (lambda u, p: u.endswith("/pulls") and p.get("state") == "closed", data["pulls_closed"]),
                (ends("/contents"), data["contents_root"]),
                (ends("/contents/.forgejo"), data["contents_forgejo"]),
                (ends("/raw/CONTRIBUTING.md"), data["contributing"]),
                (ends("/raw/.forgejo/pull_request_template.md"), data["template"]),
                (ends("/repos/forge/example"), data["repo"]),
            ]
        )

    def test_issues_policy_and_health(self):
        target = make_target("gitea", "codeberg.example", project="forge/example")
        options = dict(OPTIONS, include_taken=True, include_all=True)
        record = finish(*gitea.fetch(self.http, target, options), options)
        self.assertEqual(record["source"], "gitea")
        self.assertEqual(record["policy"]["label"], "forbids")
        self.assertTrue(record["policy"]["evidence"][0]["url"].endswith("/src/branch/forgejo/CONTRIBUTING.md#L5"))
        self.assertEqual(record["health"]["merged_prs_90d"], 2)
        issues = by_issue(record)
        self.assertNotIn("#14599", issues)  # pull requests are not issues
        self.assertEqual(issues["#14742"]["difficulty"]["level"], "easy")
        self.assertIn("maybe fixed", issues["#14641"]["flags"])  # merged PR in the timeline
        self.assertIn("has open PR", issues["#14600"]["flags"])  # "Closes #14600" in an open PR
        self.assertEqual(issues["#14600"]["skip"], "not a bug report")

    def test_timeline_tolerates_gaps(self):
        comments, prs = gitea.from_timeline([None, {"type": "comment", "body": "hi", "user": None}], "a/b")
        self.assertEqual(len(comments), 1)
        self.assertEqual(prs, [])


class BugzillaTest(unittest.TestCase):
    def setUp(self):
        data = load("bugzilla")
        self.http = FakeHttp(
            [
                (ends("/comment"), data["comments"]),
                (ends("/attachment"), data["attachments"]),
                (ends("/rest/bug"), lambda u, p: {"bugs": [b for b in data["bugs"]["bugs"] if b["product"] == p.get("product")]}),
            ]
        )

    def scan(self, host, product, **options):
        target = make_target("bugzilla", host, product=product, keywords=["good-first-bug"])
        options = dict(OPTIONS, **options)
        return finish(*bugzilla.fetch(self.http, target, options), options)

    def test_mozilla_bugs(self):
        record = self.scan("bugzilla.mozilla.org", "Firefox", include_taken=True, include_all=True)
        issues = by_issue(record)
        first = issues["bug 2086098"]
        self.assertEqual(first["url"], "https://bugzilla.mozilla.org/show_bug.cgi?id=2086098")
        self.assertIn("[lang=css]", first["labels"])
        self.assertIn("has a mentor", first["reasons"])
        self.assertIn("filed as a defect", first["reasons"])
        self.assertIn("status is Confirmed", first["reasons"])
        self.assertIn("has steps to reproduce", first["reasons"])
        self.assertIn("old claim", first["flags"])  # "Can I work on this?" 109 days ago
        self.assertEqual(first["difficulty"]["level"], "easy")
        self.assertTrue(first["difficulty"]["explicit"])
        self.assertIn("has patch", issues["bug 2103980"]["flags"])  # Phabricator request
        self.assertIn("assigned", issues["bug 2103980"]["flags"])
        self.assertEqual(issues["bug 2103980"]["skip"], "not a bug report")  # a task
        self.assertIn("has patch", issues["bug 2101699"]["flags"])  # pull request in See Also
        self.assertIn("not triaged yet", " ".join(issues["bug 2101699"]["reasons"]))
        self.assertEqual(record["policy"]["label"], "conditions")
        self.assertTrue(record["policy"]["evidence"][0]["curated"])

    def test_no_email_is_kept(self):
        record = self.scan("bugzilla.mozilla.org", "Firefox", include_taken=True, include_all=True)
        self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.\w+", json.dumps(record)))

    def test_kde_default_assignee_is_not_a_person(self):
        record = self.scan("bugs.kde.org", "plasmashell", include_all=True)
        issues = by_issue(record)
        self.assertNotIn("assigned", issues["bug 461285"]["flags"])
        self.assertIn("filed as a bug", issues["bug 461285"]["reasons"])
        self.assertEqual(issues["bug 461286"]["skip"], "not a bug report")  # wishlist
        self.assertEqual(record["policy"]["label"], "none")

    def test_needs_a_product_or_keyword(self):
        record, items, count = bugzilla.fetch(self.http, make_target("bugzilla"), OPTIONS)
        self.assertIn("product", record["error"])


class JiraTest(unittest.TestCase):
    def setUp(self):
        self.http = FakeHttp([(ends("/rest/api/2/search"), load("jira")["search"])])

    def test_search(self):
        target = make_target("jira", jql="labels = newbie", name="Apache newcomer bugs")
        options = dict(OPTIONS, include_taken=True, include_all=True)
        record = finish(*jira.fetch(self.http, target, options), options)
        self.assertEqual(name_of(target), "Apache newcomer bugs")
        self.assertEqual(record["open_issues"], 909)
        issues = by_issue(record)
        first = issues["FOO-2682"]
        self.assertEqual(first["url"], "https://issues.apache.org/jira/browse/FOO-2682")
        self.assertEqual(first["created"], "2026-10-01")
        self.assertIn("filed as a Bug", first["reasons"])
        self.assertEqual(first["difficulty"]["level"], "easy")
        self.assertIn("has open PR", issues["FOO-2700"]["flags"])
        self.assertIn("assigned", issues["FOO-2710"]["flags"])
        self.assertEqual(issues["FOO-2710"]["skip"], "not a bug report")
        self.assertEqual(record["policy"]["label"], "conditions")
        self.assertNotIn("Dev", json.dumps(record["issues"]))

    def test_project_query(self):
        jql = jira.build_jql({"project": "KAFKA", "labels": ["newbie"]}, 90)
        self.assertEqual(
            jql,
            'project = "KAFKA" AND resolution = Unresolved AND issuetype = Bug AND updated >= -90d '
            'AND labels in ("newbie") ORDER BY updated DESC',
        )
        self.assertEqual(jira._iso("2021-01-29T17:24:01.192+0000"), "2021-01-29T17:24:01+00:00")


class LaunchpadTest(unittest.TestCase):
    def setUp(self):
        data = load("launchpad")
        self.http = FakeHttp(
            [
                (lambda u, p: p.get("ws.op") == "searchTasks", data["tasks"]),
                (lambda u, p: "/bugs/" in u, lambda u, p: data["bugs"][u.rsplit("/", 1)[1]]),
                (ends("/devel/neutron"), data["project"]),
            ]
        )

    def test_tasks(self):
        target = make_target("launchpad", project="neutron", labels=["low-hanging-fruit"])
        options = dict(OPTIONS, include_taken=True, include_all=True)
        record = finish(*launchpad.fetch(self.http, target, options), options)
        search = [p for _, p in self.http.calls if p.get("ws.op") == "searchTasks"][0]
        self.assertEqual(search["tags"], ["low-hanging-fruit"])
        issues = by_issue(record)
        first = issues["bug 2076181"]
        self.assertEqual(first["url"], "https://bugs.launchpad.net/neutron/+bug/2076181")
        self.assertEqual(first["comments"], 2)
        self.assertIn("status is Confirmed", first["reasons"])
        self.assertEqual(first["difficulty"]["level"], "easy")
        self.assertEqual(issues["bug 2191499"]["skip"], "not a bug report")  # Wishlist
        self.assertIn("assigned", issues["bug 2191500"]["flags"])  # In Progress
        self.assertEqual(record["policy"]["label"], "disclosure")
        self.assertEqual(record["policy"]["evidence"][0]["url"], "https://openinfra.org/legal/ai-policy/")


if __name__ == "__main__":
    unittest.main()


class ClosedProjectFinishTest(unittest.TestCase):
    def test_issues_of_a_closed_project_are_hidden(self):
        from fixhunt.issues import new_issue

        def record(closed):
            policy = {"label": "none", "evidence": []}
            if closed:
                policy["closed"] = {"file": "CONTRIBUTING.md", "line": 3, "text": "We do not accept pull requests.",
                                    "signal": "closed", "url": None}
            return {"source": "github", "repo": "owner/closed", "policy": policy}

        items = [new_issue(number=1, title="Crash on start", labels=["bug"], created="2026-12-01T00:00:00Z",
                           updated="2026-12-15T00:00:00Z", body="### Steps to reproduce\n1. Start it\n")]
        open_record = finish(record(False), items, 1, OPTIONS)
        self.assertEqual(len(open_record["issues"]), 1)
        closed = finish(record(True), items, 1, OPTIONS)
        self.assertEqual(closed["issues"], [])
        self.assertEqual(closed["hidden"].get("project takes no outside pull requests"), 1)
        shown = finish(record(True), items, 1, dict(OPTIONS, include_taken=True))
        self.assertEqual(len(shown["issues"]), 1)
