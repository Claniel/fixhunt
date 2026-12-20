import unittest

import _path  # noqa: F401
from fixhunt.curated import CURATED, find
from fixhunt.policy import LABELS, classify


class CuratedTest(unittest.TestCase):
    def test_entries_are_complete(self):
        names = set()
        for entry in CURATED:
            with self.subTest(project=entry.project):
                self.assertNotIn(entry.project, names)
                names.add(entry.project)
                self.assertIn(entry.label, LABELS)
                self.assertTrue(entry.url.startswith("https://"))
                self.assertTrue(entry.quotes and all(len(q) > 20 for q in entry.quotes))
                self.assertTrue(entry.matches)
                self.assertRegex(entry.checked, r"^\d{4}-\d\d-\d\d$")

    def test_matching(self):
        self.assertEqual([e.project for e in find("bugzilla", "bugs.gentoo.org", "Gentoo Linux")], ["Gentoo"])
        self.assertEqual([e.project for e in find("github", "github.com", "Gentoo/gentoo")], ["Gentoo"])
        self.assertEqual([e.project for e in find("gitlab", "gitlab.com", "qemu-project/qemu")], ["QEMU"])
        self.assertEqual([e.project for e in find("launchpad", "launchpad.net", "nova")], ["OpenStack (OpenInfra Foundation)"])
        self.assertEqual([e.project for e in find("launchpad", "launchpad.net", "oslo.config")], ["OpenStack (OpenInfra Foundation)"])
        self.assertEqual([e.project for e in find("jira", "issues.apache.org", "KAFKA")], ["Apache Software Foundation"])
        self.assertEqual([e.project for e in find("bugzilla", "bugzilla.mozilla.org", "Firefox")], ["Firefox (Mozilla)"])
        self.assertEqual([e.project for e in find("gitea", "codeberg.org", "ziglang/zig")], ["Zig"])
        self.assertEqual(find("bugzilla", "bugzilla.mozilla.org", "Thunderbird"), [])
        self.assertEqual(find("launchpad", "launchpad.net", "ubuntu"), [])
        self.assertEqual(find("github", "github.com", "PaperMC/Paper"), [])

    def test_curated_evidence_in_a_policy(self):
        policy = classify({}, {}, find("bugzilla", "bugs.gentoo.org", "Portage")).to_dict()
        self.assertEqual(policy["label"], "forbids")
        first = policy["evidence"][0]
        self.assertTrue(first["curated"])
        self.assertEqual(first["url"], "https://wiki.gentoo.org/wiki/Project:Council/AI_policy")
        self.assertEqual(first["file"], "Gentoo policy (curated)")

    def test_repository_files_and_curated_policy_together(self):
        files = {"CONTRIBUTING.md": "# AI\n\nYou must disclose any use of AI tools in the pull request."}
        policy = classify(files, {}, find("github", "github.com", "curl/curl")).to_dict()
        self.assertEqual(policy["label"], "disclosure")  # the stronger signal wins
        self.assertTrue(any(e.get("curated") for e in policy["evidence"]))


if __name__ == "__main__":
    unittest.main()
