import http.client
import io
import json
import os
import tempfile
import unittest
import urllib.request
from unittest import mock

import _path  # noqa: F401
from fixhunt import github
from fixhunt.http import USER_AGENT, Http
from fixhunt.scan import scan_one
from fixhunt.sources import Context, make_target


class FakeResponse(io.BytesIO):
    headers = mock.Mock(get_content_charset=lambda: "utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class HttpTest(unittest.TestCase):
    def test_tokens_only_go_to_their_host_and_answers_are_cached(self):
        seen = []

        def urlopen(request, timeout=0):
            seen.append(request)
            return FakeResponse(json.dumps({"ok": request.full_url}).encode())

        with tempfile.TemporaryDirectory() as folder, mock.patch.object(urllib.request, "urlopen", urlopen):
            http = Http(cache_dir=folder, min_interval=0, tokens={"gitlab.com": {"PRIVATE-TOKEN": "secret"}})
            http.json("https://gitlab.com/api/v4/projects/1")
            http.json("https://gitlab.gnome.org/api/v4/projects/1", {"a": "b c"})
            again = http.json("https://gitlab.gnome.org/api/v4/projects/1", {"a": "b c"})
            self.assertEqual(again, {"ok": "https://gitlab.gnome.org/api/v4/projects/1?a=b+c"})
            self.assertEqual(len(seen), 2)
            self.assertEqual(http.cached, 1)
            self.assertEqual(seen[0].get_header("Private-token"), "secret")
            self.assertIsNone(seen[1].get_header("Private-token"))
            self.assertEqual(seen[1].get_header("User-agent"), USER_AGENT)
            self.assertTrue(os.listdir(folder))

    def test_user_agent_has_no_personal_details(self):
        self.assertRegex(USER_AGENT, r"^fixhunt/[\d.]+ \(\+https://github\.com/Claniel/fixhunt\)$")

    def test_no_cache(self):
        calls = []

        def urlopen(request, timeout=0):
            calls.append(1)
            return FakeResponse(b"[]")

        with mock.patch.object(urllib.request, "urlopen", urlopen):
            http = Http(cache_dir=None, min_interval=0)
            http.json("https://codeberg.org/api/v1/x")
            http.json("https://codeberg.org/api/v1/x")
        self.assertEqual(len(calls), 2)



class CutOff(FakeResponse):
    """An answer that stops half way, like a dropped connection."""

    headers = mock.Mock(get_content_charset=lambda: "utf-8", get=lambda key, default=None: "text/plain")

    def read(self, *args):
        raise http.client.IncompleteRead(b"{\"data\": ", 100)


def flaky(good, failures=1):
    calls = []

    def urlopen(request, timeout=0):
        calls.append(request.full_url)
        return CutOff(b"") if len(calls) <= failures else FakeResponse(good)

    return urlopen, calls


class CutOffAnswerTest(unittest.TestCase):
    def test_trackers_ask_again(self):
        urlopen, calls = flaky(b'{"ok": true}')
        with mock.patch.object(urllib.request, "urlopen", urlopen), mock.patch("time.sleep"):
            self.assertEqual(Http(cache_dir=None, min_interval=0).json("https://codeberg.org/api/v1/x"), {"ok": True})
        self.assertEqual(len(calls), 2)

    def test_github_asks_again(self):
        urlopen, calls = flaky(b'{"data": {"viewer": {"login": "x"}}}')
        with mock.patch.object(urllib.request, "urlopen", urlopen), mock.patch("time.sleep"):
            data, errors = github.Client("token").graphql("query { viewer { login } }")
        self.assertEqual(data, {"viewer": {"login": "x"}})
        self.assertEqual(len(calls), 2)

    def test_github_gives_up_with_a_clear_error(self):
        urlopen, calls = flaky(b"{}", failures=99)
        with mock.patch.object(urllib.request, "urlopen", urlopen), mock.patch("time.sleep"):
            with self.assertRaises(github.GitHubError):
                github.Client("token").graphql("query { viewer { login } }")
        self.assertEqual(len(calls), 5)

    def test_a_cut_off_page_is_skipped(self):
        urlopen, _ = flaky(b"", failures=99)
        with mock.patch.object(urllib.request, "urlopen", urlopen):
            self.assertIsNone(github.fetch_page("https://example.org/CONTRIBUTING"))

    def test_one_project_that_fails_does_not_stop_the_report(self):
        class Broken:
            def graphql(self, query, variables=None):
                raise http.client.IncompleteRead(b"", 10)

        record = scan_one(Context(None, Broken()), make_target("github", project="a/b"), {"max_issues": 5})
        self.assertEqual(record["repo"], "a/b")
        self.assertTrue(record["error"])


if __name__ == "__main__":
    unittest.main()
