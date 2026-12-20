import io
import json
import os
import tempfile
import unittest
import urllib.request
from unittest import mock

import _path  # noqa: F401
from fixhunt.http import USER_AGENT, Http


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


if __name__ == "__main__":
    unittest.main()
