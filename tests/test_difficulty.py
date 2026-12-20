import unittest
from datetime import datetime, timezone

import _path  # noqa: F401
from fixhunt.difficulty import assess, wanted
from fixhunt.issues import new_issue

NOW = datetime(2026, 12, 20, tzinfo=timezone.utc)


def level(title="Something is wrong", labels=(), body="", **fields):
    fields.setdefault("created", "2026-11-01T00:00:00Z")
    issue = new_issue(title=title, labels=list(labels), body=body, **fields)
    return assess(issue, NOW)


class ExplicitTest(unittest.TestCase):
    def test_labels_set_by_projects(self):
        cases = {
            "good first issue": "easy", "Good First Issue": "easy", "good-first-bug": "easy", "bitesize": "easy",
            "newbie": "easy", "newbie++": "easy", "beginner": "easy", "starter": "easy", "easy": "easy",
            "low-hanging-fruit": "easy", "junior-jobs": "easy", "4. Newcomers": "easy", "E-easy": "easy",
            "difficulty: easy": "easy", "difficulty/easy": "easy", "E-medium": "normal", "difficulty: medium": "normal",
            "good-next-bug": "normal", "E-hard": "hard", "difficulty: hard": "hard", "E-expert": "hard",
        }
        for label, expected in cases.items():
            with self.subTest(label=label):
                result = level(title="Race condition in the scheduler", labels=[label])
                self.assertEqual(result["level"], expected)
                self.assertTrue(result["explicit"])
                self.assertIn(label, result["reasons"][0])

    def test_mentored(self):
        self.assertEqual(level(labels=["E-mentor"]), {"level": "easy", "explicit": True,
                                                       "reasons": ["mentored: someone offered to guide you through it"]})
        result = level(labels=["good-first-bug"], mentored=True)
        self.assertIn("a mentor offered to help", result["reasons"])

    def test_words_that_are_not_levels(self):
        for label in ("bug", "easyconfig", "hardware", "priority: high", "Medium Priority"):
            with self.subTest(label=label):
                self.assertFalse(level(labels=[label])["explicit"])


class EstimateTest(unittest.TestCase):
    def test_easy(self):
        self.assertEqual(level("Typo in the help text")["level"], "easy")
        self.assertEqual(level("Tab completion misses player names")["level"], "easy")
        self.assertEqual(level("Wrong error message when the config is missing")["level"], "easy")
        trace = "### Steps to reproduce\n1. Join\n\njava.lang.NullPointerException: x\n    at a.b.Listener.onJoin(Listener.java:12)\n"
        result = level("Error when a player joins", body=trace)
        self.assertEqual(result["level"], "easy")
        self.assertIn("stack trace points at one file", result["reasons"])
        self.assertFalse(result["explicit"])

    def test_normal(self):
        result = level("NullPointerException when opening the shop")
        self.assertEqual(result["level"], "normal")
        self.assertIn("a crash in one known place", result["reasons"])
        self.assertEqual(level("Wrong item count in /pay")["level"], "normal")

    def test_hard(self):
        for title in (
            "Server lag when many chunks load",
            "Memory leak after reload",
            "Race condition between async tasks",
            "Deadlock on shutdown",
            "Security: permission bypass",
            "Regression since 1.21: packets dropped by the protocol layer",
            "Needs design: rework the storage layer",
        ):
            with self.subTest(title=title):
                self.assertEqual(level(title)["level"], "hard")

    def test_long_threads_and_old_failed_attempts(self):
        result = level(comment_count=40, prs=[{"state": "CLOSED"}], created="2020-01-01T00:00:00Z")
        self.assertEqual(result["level"], "hard")
        self.assertTrue(any("closed attempt" in r for r in result["reasons"]))

    def test_body_words_need_to_be_strong(self):
        body = "For security reasons the compositor blocks this. A rewrite of the input code may help later."
        self.assertEqual(level("Mouse edge warping broken on Wayland", body=body)["level"], "normal")
        self.assertEqual(level("Login form problem", body="This is an XSS vulnerability.")["level"], "hard")

    def test_body_stack_threads_do_not_make_it_hard(self):
        body = 'Exception in thread "main" java.lang.IllegalStateException\n    at a.B.c(B.java:1)\n'
        self.assertNotEqual(level("Error on startup", body=body)["level"], "hard")


class FilterTest(unittest.TestCase):
    def test_wanted(self):
        self.assertEqual(wanted(["easy,normal"]), {"easy", "normal"})
        self.assertEqual(wanted(["hard", "Easy"]), {"hard", "easy"})
        self.assertIsNone(wanted(None))
        with self.assertRaises(ValueError):
            wanted(["medium"])


if __name__ == "__main__":
    unittest.main()
