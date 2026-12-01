"""Tests for US-HOST-13 (HOST-R26, DEC-HOST-01): a host CLI that exits 0 but prints output that is not
JSON, when an adapter lists the branches of open change requests or reads a change request, raises a
HostError naming the command, not a traceback.

The fake `gh` and `glab` (tests/fakes/fake_cli.py) answer with exit 0 and the output under test. The
adapters are used through `get_host(...)`, as the scripts do. Empty list output is not an error (the
ticket's open question, SPK-HOST-01: until decided it counts as no open change requests), nor is an
empty jobs call.

Run: python3 -m unittest tests.test_host_unreadable_output -v
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_hosts  # noqa: E402  (imported as a module: a TestCase bound by name here would be collected again)

import hosts  # noqa: E402  (test_hosts has put template/scripts on the path)

HostCase = test_hosts.HostCase  # has no tests of its own

# Output a CLI may print that is not JSON.
UNREADABLE = [
    "gh: warning: a new release is available\n",
    "<html><body>502 Bad Gateway</body></html>",
    '[{"headRefName": "a"',                       # truncated
    '[{"headRefName": "a"}]\nsome trailing text',  # JSON, then text
    "not json at all",
]
MR = json.dumps(test_hosts.GitLabTest.MR)
# A change request's view is one JSON document: text after it, or a second value, is no document.
NOT_ONE_DOCUMENT = UNREADABLE + ["", "   \n", '{"number": 7}\nwarning: x', '{"number": 7}\n{"number": 8}']


class OutputCase(HostCase):
    def assertUnreadable(self, error, command):
        """The HostError names the command and is not the failed-exit one (`... failed: ...`, US-HOST-03)."""
        self.assertIn(command, str(error))
        self.assertNotIn(" failed: ", str(error))
        self.assertTrue(any(" ".join(c["args"]).startswith(command.split(" ", 1)[1]) for c in self.p.calls()),
                        "the fake CLI was never called: the rule did not match")


class OpenBranchesTest(OutputCase):
    def test_us_host_13_ac1_a_list_command_printing_output_that_is_not_json_raises_a_host_error(self):
        for out in UNREADABLE:
            with self.subTest(host="github", out=out):
                self.p.rules([{"cli": "gh", "args": ["pr", "list"], "stdout": out}])
                with self.assertRaises(hosts.HostError) as e:
                    self.host("github").open_branches()
                self.assertUnreadable(e.exception, "gh pr list")
            with self.subTest(host="gitlab", out=out):
                self.p.rules([{"cli": "glab", "args": ["mr", "list"], "stdout": out}])
                with self.assertRaises(hosts.HostError) as e:
                    self.host("gitlab").open_branches()
                self.assertUnreadable(e.exception, "glab mr list")

    def test_us_host_13_ac1_a_later_page_that_is_not_json_raises_a_host_error(self):
        page1 = [{"source_branch": f"b{i}"} for i in range(100)]
        args = ["mr", "list", "--output", "json", "--per-page", "100", "--page"]
        self.p.rules([{"cli": "glab", "args": args + ["1"], "stdout": json.dumps(page1)},
                      {"cli": "glab", "args": args + ["2"], "stdout": "warning: rate limited\n"}])
        with self.assertRaises(hosts.HostError) as e:
            self.host("gitlab").open_branches()
        self.assertUnreadable(e.exception, "glab mr list")
        self.assertIn("--page 2", str(e.exception))

    def test_us_host_13_ac1_empty_or_valid_list_output_is_not_an_error(self):
        pushed = {"main", "us-pay-09-pushed"}
        for out, extra in [("", set()), ("  \n", set()), ("[]", set()),
                           (json.dumps([{"headRefName": "us-pay-02-open", "source_branch": "us-pay-02-open"}]),
                            {"us-pay-02-open"})]:
            for name, cli in (("github", "gh"), ("gitlab", "glab")):
                with self.subTest(host=name, out=out):
                    self.p.rules([{"cli": cli, "args": ["pr" if cli == "gh" else "mr", "list"], "stdout": out}])
                    self.assertEqual(self.host(name).open_branches(), pushed | extra)


class GitHubViewTest(OutputCase):
    def unreadable(self, out):
        self.p.rules([{"cli": "gh", "args": ["pr", "view", "7", "--json", hosts.GITHUB_FIELDS], "stdout": out}])
        with self.assertRaises(hosts.HostError) as e:
            self.host("github").view(7)
        return e.exception

    def test_us_host_13_ac2_a_view_printing_output_that_is_not_json_raises_a_host_error(self):
        for out in NOT_ONE_DOCUMENT:
            with self.subTest(out=out):
                self.assertUnreadable(self.unreadable(out), "gh pr view")


class GitLabViewTest(OutputCase):
    JOBS = test_hosts.GitLabTest.JOBS

    def rules(self, view_out, jobs_out):
        self.p.rules([{"cli": "glab", "args": ["mr", "view", "7", "--output", "json"], "stdout": view_out},
                      {"cli": "glab", "args": ["api", "--paginate", self.JOBS], "stdout": jobs_out}])

    def test_us_host_13_ac2_a_view_printing_output_that_is_not_json_raises_a_host_error(self):
        for out in NOT_ONE_DOCUMENT:
            with self.subTest(out=out):
                self.rules(out, "[]")
                with self.assertRaises(hosts.HostError) as e:
                    self.host("gitlab").view(7)
                self.assertUnreadable(e.exception, "glab mr view")

    def test_us_host_13_ac2_a_jobs_call_printing_output_that_is_not_json_raises_a_host_error(self):
        for out in UNREADABLE + ['[{"id": 1}]\nwarning: x']:
            with self.subTest(out=out):
                self.rules(MR, out)
                with self.assertRaises(hosts.HostError) as e:
                    self.host("gitlab").view(7)
                self.assertUnreadable(e.exception, "glab api --paginate")
                self.assertIn(self.JOBS, str(e.exception))

    def test_us_host_13_ac2_an_empty_jobs_call_is_not_an_error(self):
        for out in ("", "  \n", "[]"):
            with self.subTest(out=out):
                self.rules(MR, out)
                self.assertEqual(self.host("gitlab").view(7).number, 7)  # a pipeline with no jobs yet


if __name__ == "__main__":
    unittest.main()
