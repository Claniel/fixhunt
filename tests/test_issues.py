import unittest
from datetime import datetime, timezone

import _path  # noqa: F401
from fixhunt.issues import pick
from fixhunt.issues import score_issue as score_shared
from fixhunt.sources.github import to_issue


def score_issue(node, repo, now):
    return score_shared(to_issue(node, repo), now)

NOW = datetime(2026, 12, 20, tzinfo=timezone.utc)
REPO = "owner/plugin"


def issue(number=1, title="Crash when opening a chest", labels=(), body="", comments=(), prs=(), refs=(), assignees=0,
          updated="2026-12-15T10:00:00Z", locked=False, issue_type=None):
    return {
        "number": number,
        "title": title,
        "url": f"https://github.com/{REPO}/issues/{number}",
        "createdAt": "2026-11-01T10:00:00Z",
        "updatedAt": updated,
        "locked": locked,
        "body": body,
        "author": {"login": "reporter", "__typename": "User"},
        "issueType": {"name": issue_type} if issue_type else None,
        "labels": {"nodes": [{"name": l} for l in labels]},
        "assignees": {"totalCount": assignees},
        "comments": {"totalCount": len(comments), "nodes": list(comments)},
        "closedByPullRequestsReferences": {"nodes": list(prs)},
        "timelineItems": {"nodes": list(refs)},
    }


def comment(body, association="NONE", login="someone", created="2026-12-10T10:00:00Z"):
    return {"body": body, "authorAssociation": association, "createdAt": created, "author": {"login": login, "__typename": "User"}}


def pr(number, state, repo=REPO):
    return {"__typename": "PullRequest", "number": number, "url": f"https://github.com/{repo}/pull/{number}",
            "state": state, "isDraft": False, "author": {"login": "dev"}, "repository": {"nameWithOwner": repo}}


TRACE = "java.lang.NullPointerException: boom\n    at com.example.Plugin.onEnable(Plugin.java:10)\n"
REPRO = "### Steps to reproduce\n1. Place a chest\n2. Open it\n"


def referenced(sha, cross=False):
    return {"__typename": "ReferencedEvent", "isCrossRepository": cross,
            "commit": {"abbreviatedOid": sha, "url": f"https://github.com/{REPO}/commit/{sha}",
                       "committedDate": "2026-12-14T22:46:23Z"}}


class ScoreTest(unittest.TestCase):
    def test_commit_that_mentions_the_issue_means_maybe_fixed(self):
        clean = score_issue(issue(labels=["bug"], body=REPRO), REPO, NOW)
        item = score_issue(issue(labels=["bug"], body=REPRO, refs=[referenced("6e1cac8")]), REPO, NOW)
        self.assertIn("maybe fixed", item["flags"])
        self.assertIn("commit 6e1cac8 mentions it, it may be fixed on a branch already", item["reasons"])
        self.assertLess(item["score"], clean["score"])

    def test_commit_from_another_repository_is_ignored(self):
        item = score_issue(issue(labels=["bug"], body=REPRO, refs=[referenced("abc1234", cross=True)]), REPO, NOW)
        self.assertNotIn("maybe fixed", item["flags"])


    def test_good_bug_scores_high_and_explains_why(self):
        item = score_issue(issue(labels=["bug", "confirmed"], body=REPRO + TRACE), REPO, NOW)
        self.assertIsNone(item["skip"])
        self.assertEqual(item["flags"], [])
        self.assertGreaterEqual(item["score"], 80)
        for reason in ("labelled bug", "maintainers marked it confirmed", "has steps to reproduce",
                       "has an error log or stack trace", "active in the last 2 weeks"):
            self.assertIn(reason, item["reasons"])

    def test_bug_without_label_from_template(self):
        item = score_issue(issue(body="### Describe the bug\nIt breaks.\n" + REPRO), REPO, NOW)
        self.assertIsNone(item["skip"])
        self.assertIn("filed with a bug template", item["reasons"])

    def test_issue_type_bug(self):
        item = score_issue(issue(title="Something", issue_type="Bug"), REPO, NOW)
        self.assertIn("issue type is Bug", item["reasons"])

    def test_labels_that_only_look_like_bugs(self):
        for label in ("good-first-bug", "bugzilla", "good first bug"):
            item = score_issue(issue(title="Add a new command", labels=[label]), REPO, NOW)
            self.assertEqual(item["skip"], "not a bug report", label)

    def test_feature_request_is_skipped(self):
        item = score_issue(issue(title="Add a new command", labels=["enhancement"]), REPO, NOW)
        self.assertEqual(item["skip"], "not a bug report")

    def test_wontfix_and_locked(self):
        self.assertEqual(score_issue(issue(labels=["bug", "wontfix"]), REPO, NOW)["skip"], "labelled wontfix")
        self.assertEqual(score_issue(issue(labels=["bug"], locked=True), REPO, NOW)["skip"], "locked")

    def test_open_pr_is_flagged(self):
        item = score_issue(issue(labels=["bug"], refs=[{"__typename": "CrossReferencedEvent", "source": pr(4985, "OPEN")}]), REPO, NOW)
        self.assertIn("has open PR", item["flags"])
        self.assertEqual(item["pull_requests"][0]["number"], 4985)

    def test_pr_in_other_repo_does_not_block(self):
        item = score_issue(issue(labels=["bug"], refs=[{"__typename": "CrossReferencedEvent", "source": pr(7, "OPEN", "fork/plugin")}]), REPO, NOW)
        self.assertNotIn("has open PR", item["flags"])

    def test_merged_pr_means_maybe_fixed(self):
        item = score_issue(issue(labels=["bug"], prs=[pr(12, "MERGED")]), REPO, NOW)
        self.assertIn("maybe fixed", item["flags"])

    def test_claims(self):
        fresh = score_issue(issue(labels=["bug"], comments=[comment("Hi! I'd like to work on this one.")]), REPO, NOW)
        self.assertIn("claimed", fresh["flags"])
        old = score_issue(issue(labels=["bug"], comments=[comment("Can I take this?", created="2026-01-01T00:00:00Z")]), REPO, NOW)
        self.assertIn("old claim", old["flags"])
        self.assertNotIn("claimed", old["flags"])
        thanked = score_issue(issue(labels=["bug"], comments=[comment("Thanks @someone for picking this up, looking forward to the PR.")]), REPO, NOW)
        self.assertIn("claimed", thanked["flags"])
        for text in ("Mind if I take this and open a PR?",
                     "Hi! I'd like to pick this up and open a PR for it if it's still available."):
            asked = score_issue(issue(labels=["bug"], comments=[comment(text)]), REPO, NOW)
            self.assertIn("claimed", asked["flags"], text)
        for text in ("I have a small fix with tests and can open a PR.",
                     "Would you prefer the check there? I'd like to work on this."):
            reporter = score_issue(issue(labels=["bug"], body="Steps to reproduce:\n1. run it\n\n" + text), REPO, NOW)
            self.assertIn("claimed", reporter["flags"], text)
        plain = score_issue(issue(labels=["bug"], body="How can I make it work? I will try again tomorrow."), REPO, NOW)
        self.assertNotIn("claimed", plain["flags"])
        for text in ("Can someone take a look?", "Would you mind if I share my logs?"):
            other = score_issue(issue(labels=["bug"], comments=[comment(text)]), REPO, NOW)
            self.assertNotIn("claimed", other["flags"], text)
        not_claim = score_issue(issue(labels=["bug"], comments=[comment("I can confirm this, let me know if you need logs.")]), REPO, NOW)
        self.assertNotIn("claimed", not_claim["flags"])
        self.assertIn("other people hit it too", not_claim["reasons"])

    def test_maintainer_comments(self):
        item = score_issue(issue(labels=["bug"], comments=[comment("Confirmed, PRs welcome!", "MEMBER", "maint")]), REPO, NOW)
        self.assertIn("a maintainer confirmed it in a comment", item["reasons"])
        self.assertIn("a maintainer said a PR is welcome", item["reasons"])
        fixed = score_issue(issue(labels=["bug"], comments=[comment("This is fixed in 2.1", "OWNER", "maint")]), REPO, NOW)
        self.assertIn("maybe fixed", fixed["flags"])

    def test_waiting_and_old_issues_score_lower(self):
        good = score_issue(issue(labels=["bug"], body=REPRO), REPO, NOW)["score"]
        waiting = score_issue(issue(labels=["bug", "Needs More Info"], body=REPRO), REPO, NOW)["score"]
        old = score_issue(issue(labels=["bug"], body=REPRO, updated="2025-01-01T00:00:00Z"), REPO, NOW)["score"]
        self.assertLess(waiting, good)
        self.assertLess(old, good)

    def test_pick_hides_taken_but_counts_them(self):
        items = [
            score_issue(issue(1, labels=["bug"], body=REPRO), REPO, NOW),
            score_issue(issue(2, labels=["bug"], assignees=1), REPO, NOW),
            score_issue(issue(3, labels=["bug"], refs=[{"__typename": "CrossReferencedEvent", "source": pr(9, "OPEN")}]), REPO, NOW),
            score_issue(issue(4, title="Idea", labels=["enhancement"]), REPO, NOW),
        ]
        shown, hidden = pick(items)
        self.assertEqual([i["number"] for i in shown], [1])
        self.assertEqual(hidden, {"assigned": 1, "has open PR": 1, "not a fixable bug": 1})
        shown, hidden = pick(items, include_taken=True)
        self.assertEqual(sorted(i["number"] for i in shown), [1, 2, 3])
        shown, _ = pick(items, include_taken=True, include_all=True)
        self.assertEqual(len(shown), 4)


if __name__ == "__main__":
    unittest.main()
