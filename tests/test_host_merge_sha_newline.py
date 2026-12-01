"""Tests for US-HOST-14 (HOST-R27, DEC-HOST-02): the commit sha check for a merge command matches the
whole value, so a 40-character sha followed by a newline raises ValueError before any host CLI runs.

The adapters are used through `get_host(...)` with the fake `gh` and `glab` first on PATH. The
ValueError is the proof that no command is built; the empty fake-CLI log is only a guard against a
future `merge_argv` that runs a CLI (today it builds a list and runs nothing). The shapes that already raise (other whitespace, wrong length,
uppercase) stay in the same test, so a fix cannot loosen them. The exact sha still builds the
command unchanged (US-HOST-07/AC1, AC2).

Run: python3 -m unittest tests.test_host_merge_sha_newline -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_hosts  # noqa: E402  (imported as a module: a TestCase bound by name here would be collected again)

import hosts  # noqa: E402  (test_hosts has put template/scripts on the path)

SHA = test_hosts.SHA  # 40 lowercase hexadecimal characters
COMMANDS = {
    "github": ["gh", "pr", "merge", "7", "--merge", "--match-head-commit", SHA],
    "gitlab": ["glab", "mr", "merge", "7", "--sha", SHA, "--auto-merge=false", "--yes"],
}
# Values that are not exactly 40 lowercase hexadecimal characters.
REFUSED = [
    SHA + "\n",                # the case of the criterion
    SHA + "\n\n", SHA + " \n", SHA + "\r\n", SHA + "\r", SHA + " ", SHA + "\t",
    "\n" + SHA, SHA[:20] + "\n" + SHA[20:],
    SHA[:-1], SHA + "a", SHA.upper(), "", "HEAD",
]


class MergeShaTest(test_hosts.HostCase):
    def test_us_host_14_ac1_a_sha_followed_by_a_newline_raises_before_any_cli_runs(self):
        for name in COMMANDS:
            for sha in REFUSED:
                with self.subTest(host=name, sha=sha):
                    with self.assertRaises(ValueError):
                        self.host(name).merge_argv(7, sha)
        self.assertEqual(self.p.calls(), [], "a host CLI ran")

    def test_us_host_14_ac1_the_exact_sha_still_builds_the_command(self):
        for name, argv in COMMANDS.items():
            with self.subTest(host=name):
                self.assertEqual(self.host(name).merge_argv(7, SHA), argv)
        self.assertEqual(self.p.calls(), [], "a host CLI ran")


if __name__ == "__main__":
    unittest.main()
