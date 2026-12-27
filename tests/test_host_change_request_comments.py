"""Tests for US-HOST-16 (HOST-R32): each host adapter lists the open change requests with their comments,
through `get_host(...).open_change_requests()`, as the delivery scripts will.

The fake `gh` and `glab` (tests/fakes/fake_cli.py) answer with the output under test.

Run: python3 -m unittest tests.test_host_change_request_comments -v
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_hosts  # noqa: E402  (imported as a module: a TestCase bound by name here would be collected again)

import hosts  # noqa: E402  (test_hosts has put template/scripts on the path)

HostCase = test_hosts.HostCase  # has no tests of its own

ARGS = ["pr", "list", "--state", "open", "--json", "number,headRefName,comments", "--limit", "1000"]
COMMAND = "`gh " + " ".join(ARGS) + "`"


def comment(body, at="2026-01-01T10:00:00Z", **extra):
    return dict({"body": body, "createdAt": at}, **extra)


def request(number=1, branch="us-pay-01-x", comments=(), **extra):
    return dict({"number": number, "headRefName": branch, "comments": list(comments)}, **extra)


GOOD = request(9, "us-pay-09-good")  # a valid first entry, so a faulty one sits at position 2


class Case(HostCase):
    def answer(self, stdout="", stderr="", exit=0):
        self.p.rules([{"cli": "gh", "args": ARGS, "stdout": stdout, "stderr": stderr, "exit": exit}])

    def listed(self, out):
        self.answer(out)
        return self.host("github").open_change_requests()

    def error(self, out):
        """The HostError raised for this output; NotSupported (a subclass) would be another failure."""
        with self.assertRaises(hosts.HostError) as e:
            self.listed(out)
        self.assertNotIsInstance(e.exception, hosts.NotSupported)
        return str(e.exception)


class ListingTest(Case):
    def test_us_host_16_ac1_requests_keep_gh_order_and_come_from_the_one_command(self):
        got = self.listed(json.dumps([request(12, "b-twelve", [comment("hello")], title="extra"),
                                      request(3, "a-three"), request(40, "c-forty")]))
        self.assertEqual(got, [hosts.OpenChangeRequest(12, "b-twelve", ["hello"]),
                               hosts.OpenChangeRequest(3, "a-three", []),
                               hosts.OpenChangeRequest(40, "c-forty", [])])
        self.assertEqual(self.p.calls(), [{"cli": "gh", "args": ARGS}])

    def test_us_host_16_ac1_bodies_are_kept_verbatim(self):
        bodies = ["  PARKED: x  \n", "\n\nlead", "a\r\nb\r", "", "\tTab"]
        got = self.listed(json.dumps([request(comments=[comment(b, id="IC_1", author={"login": "x"}) for b in bodies])]))
        self.assertEqual(got[0].comments, bodies)

    def test_us_host_16_ac1_comments_are_sorted_by_the_created_at_string_with_ties_in_gh_order(self):
        # As strings "…00.5Z" sorts before "…00Z" ('.' < 'Z'), although it is later in time.
        comments = [comment("third", "2026-01-02T00:00:00Z"), comment("tie-a", "2026-01-01T00:00:00Z"),
                    comment("zeta", "2026-01-01T00:00:00Z"), comment("first", "2026-01-01T00:00:00.5Z"),
                    comment("alpha", "2026-01-01T00:00:00Z")]
        got = self.listed(json.dumps([request(comments=comments)]))
        self.assertEqual(got[0].comments, ["first", "tie-a", "zeta", "alpha", "third"])

    def test_us_host_16_ac1_non_ascii_bodies_survive_a_locale_that_is_not_utf8(self):
        # `gh` prints UTF-8 whatever the locale is. ensure_ascii=False sends raw UTF-8, and the listing
        # runs in a child process, because the locale encoding is fixed when Python starts.
        body = "PARKED: café — 日本"
        self.answer(json.dumps([request(comments=[comment(body)])], ensure_ascii=False))
        code = ("import json, locale, sys\n"
                "sys.path.insert(0, sys.argv[1])\n"
                "import hosts, kitchen_lib as kl\n"
                "cfg = kl.parse_config({'tests': ['t/**'], 'code': ['s/**'], 'test_command': 'x', 'host': 'github'})\n"
                "got = hosts.get_host(cfg, sys.argv[2]).open_change_requests()\n"
                "print(json.dumps([locale.getpreferredencoding(False), got[0].comments]))\n")
        env = dict(os.environ, LC_ALL="C", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0", PYTHONIOENCODING="utf-8",
                   PYTHONDONTWRITEBYTECODE="1")
        r = subprocess.run([sys.executable, "-c", code, str(test_hosts.SCRIPTS), str(self.p.root)],
                           env=env, capture_output=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        encoding, got = json.loads(r.stdout)
        self.assertNotIn(encoding.lower().replace("-", ""), ("utf8",), "the child did not get a non-UTF-8 locale")
        self.assertEqual(got, [body])

    def test_us_host_16_ac2_empty_null_and_empty_list_output_are_an_empty_list(self):
        for out in ["", "  \n", "null", "null\n", "[]", "[]\n"]:
            with self.subTest(out=out):
                self.assertEqual(self.listed(out), [])


class WrongShapeTest(Case):
    def assertDocumentFault(self, out):
        with self.subTest(out=out):
            self.assertIn(COMMAND, self.error(out))

    def assertEntryFault(self, entry, field=None):
        """`entry` sits second in the list: the error names the command, position 2, and the field."""
        with self.subTest(entry=entry):
            message = self.error(json.dumps([GOOD, entry]))
            self.assertIn(COMMAND, message)
            self.assertIn("entry 2", message)
            if field:
                self.assertIn(f"`{field}`", message)

    def test_us_host_16_ac3_more_than_one_json_document_is_refused(self):
        for out in ["[] []", "[]\n[]", "null null", json.dumps([GOOD]) + "\n" + json.dumps([GOOD])]:
            self.assertDocumentFault(out)

    def test_us_host_16_ac3_output_that_is_not_a_list_is_refused(self):
        for out in ["{}", json.dumps(GOOD), '""', '"[]"', "0", "7", "false", "true"]:
            self.assertDocumentFault(out)

    def test_us_host_16_ac3_an_entry_that_is_not_an_object_is_refused(self):
        for entry in [None, 5, "x", [], True]:
            self.assertEntryFault(entry)

    def test_us_host_16_ac3_a_number_that_is_not_a_positive_integer_is_refused(self):
        for number in [2.0, True, False, 0, -1, "2", None]:
            self.assertEntryFault(request(number), "number")
        self.assertEntryFault({"headRefName": "b", "comments": []}, "number")

    def test_us_host_16_ac3_a_head_branch_that_is_not_a_non_empty_string_is_refused(self):
        for branch in ["", None, 5, ["b"]]:
            self.assertEntryFault(request(branch=branch), "headRefName")
        self.assertEntryFault({"number": 1, "comments": []}, "headRefName")

    def test_us_host_16_ac3_comments_that_are_not_a_list_are_refused(self):
        for comments in [None, {}, "", 0, False, "x", {"body": "b"}]:
            self.assertEntryFault({"number": 1, "headRefName": "b", "comments": comments}, "comments")
        self.assertEntryFault({"number": 1, "headRefName": "b"}, "comments")

    def test_us_host_16_ac3_a_comment_that_is_not_an_object_is_refused(self):
        for bad in [None, "text", 5, []]:
            self.assertEntryFault(request(comments=[comment("ok"), bad]), "comments[2]")

    def test_us_host_16_ac3_a_comment_body_or_created_at_that_is_not_a_string_is_refused(self):
        for field, other in (("body", "createdAt"), ("createdAt", "body")):
            for value in [None, 5, ["x"]]:
                self.assertEntryFault(request(comments=[comment("ok"), dict(comment("b"), **{field: value})]),
                                      f"comments[2].{field}")
            self.assertEntryFault(request(comments=[comment("ok"), {other: "x"}]), f"comments[2].{field}")

    def test_us_host_16_ac3_the_reported_positions_are_the_faulty_ones(self):
        # The cases above sit at entry 2 and comment 2; these show the numbers are counted, not fixed.
        bad_comment = {"createdAt": "2026-01-01T10:00:00Z"}
        for entries, parts in [([request(0), GOOD], ["entry 1", "`number`"]),
                               ([GOOD, GOOD, "x"], ["entry 3"]),
                               ([request(comments=[bad_comment, comment("ok")])], ["entry 1", "`comments[1].body`"]),
                               ([GOOD, GOOD, request(comments=[comment("a"), comment("b"), 5])],
                                ["entry 3", "`comments[3]`"])]:
            with self.subTest(parts=parts):
                message = self.error(json.dumps(entries))
                for part in [COMMAND, *parts]:
                    self.assertIn(part, message)


class OtherHostsTest(Case):
    def test_us_host_16_ac4_gitlab_is_not_supported_yet_and_runs_no_glab(self):
        with self.assertRaises(hosts.NotSupported) as e:
            self.host("gitlab").open_change_requests()
        self.assertIn("listing merge requests with their notes is not supported yet", str(e.exception))
        self.assertEqual(self.p.calls(), [])

    def test_us_host_16_ac5_the_manual_host_has_no_cli_to_list_change_requests(self):
        with self.assertRaises(hosts.NotSupported) as e:
            self.host("manual").open_change_requests()
        self.assertIn("the manual host has no CLI to list change requests", str(e.exception))
        self.assertEqual(self.p.calls(), [])


class CliFailureTest(Case):
    def test_us_host_16_ac6_a_missing_gh_is_named(self):
        self.answer("[]")
        host = self.host("github")
        with tempfile.TemporaryDirectory() as empty, mock.patch.dict(os.environ, {"PATH": empty}):
            with self.assertRaises(hosts.HostError) as e:
                host.open_change_requests()
        self.assertEqual(str(e.exception), "`gh` is not installed or not on PATH; the github host needs it")

    def test_us_host_16_ac6_a_failing_gh_names_the_command_and_its_message(self):
        self.answer(stderr="HTTP 401: Bad credentials", exit=1)
        with self.assertRaises(hosts.HostError) as e:
            self.host("github").open_change_requests()
        self.assertIn(COMMAND, str(e.exception))
        self.assertIn("HTTP 401: Bad credentials", str(e.exception))

    def test_us_host_16_ac6_output_that_is_not_json_names_the_command(self):
        for out in ["not json", "<html>502</html>", '[{"number": 1', "[]\nwarning: x"]:
            with self.subTest(out=out):
                message = self.error(out)
                self.assertIn(COMMAND, message)
                self.assertIn("not JSON", message)


if __name__ == "__main__":
    unittest.main()
