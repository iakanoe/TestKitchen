"""Tests for US-DLV-51 (DLV-R91): `deliver.py status` lists the parked tickets, the tickets whose branch has
an open change request with a comment that begins with `PARKED:`.

Each test runs `status` as a person would, in a throwaway project, with the fake `gh` and `glab`
(tests/fakes/fake_cli.py) answering the listing the host adapter asks for.

Run: python3 -m unittest tests.test_dlv_status_parked -v
"""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
# The two `gh pr list` calls `status` makes: the claimed branches, then the comments (HOST-R32).
BRANCHES = ["pr", "list", "--state", "open", "--json", "headRefName"]
COMMENTS = ["pr", "list", "--state", "open", "--json", "number,headRefName,comments"]
NOTE = "NOTE parked tickets not read: "


def request(number, branch, *bodies):
    """An entry of `gh pr list`, its comments given oldest first."""
    return {"number": number, "headRefName": branch,
            "comments": [{"body": b, "createdAt": f"2026-01-01T10:{i:02d}:00Z"} for i, b in enumerate(bodies)]}


class Case(unittest.TestCase):
    host = "github"

    def project(self, files=None):
        files = files if files is not None else {f"{EPIC_DIR}/US-PAY-01-a.md": ticket("US-PAY-01")}
        p = Project(files=files, kitchen=kitchen_yml(host=self.host))
        self.addCleanup(p.close)
        return p

    def status(self, p, **env):
        code, out = p.run("deliver.py", "status", **env)
        self.assertEqual(code, 0, out)
        return out

    def listed(self, requests, files=None):
        p = self.project(files)
        p.rules([{"cli": "gh", "args": BRANCHES, "stdout": "[]"},
                 {"cli": "gh", "args": COMMENTS, "stdout": json.dumps(requests)}])
        return self.status(p)

    def section(self, out):
        """The PARKED section's lines, after checking it sits between the decisions and the gaps.

        Sections are separated by one blank line, so the whole section is one block.
        """
        blocks = [b.splitlines() for b in out.split("\n\n")]
        heads = [b[0] for b in blocks]
        at = [i for i, h in enumerate(heads) if h.startswith("PARKED ")]
        self.assertEqual(len(at), 1, out)
        self.assertEqual(heads[at[0] - 1], "OPEN DECISIONS AND SPIKES", out)
        self.assertTrue(heads[at[0] + 1].startswith("GAPS "), out)
        return blocks[at[0]]


class ListedTest(Case):
    def test_us_dlv_51_ac1_parked_tickets_are_listed_in_natural_id_order_with_branch_and_reason(self):
        # 99 and 100: text order would put them the wrong way round. Both stories are `ready` on the default
        # branch, which is what a real park leaves there, and the spike is `in-progress`: a ticket's own
        # status and type are not read.
        files = {f"{EPIC_DIR}/US-PAY-100-b.md": ticket("US-PAY-100"),
                 f"{EPIC_DIR}/US-PAY-99-a.md": ticket("US-PAY-99"),
                 f"{EPIC_DIR}/SPK-PAY-01-c.md": ticket("SPK-PAY-01", type="spike", status="in-progress", reqs=())}
        out = self.listed([request(5, "us-pay-100-b", "PARKED: which limit applies?"),
                           request(6, "us-pay-99-a", "PARKED: the gate keeps failing"),
                           request(7, "spk-pay-01-c", "PARKED: a credential is needed")], files)
        self.assertEqual(self.section(out), ["PARKED 3",
                                             "  SPK-PAY-01 (branch `spk-pay-01-c`): a credential is needed",
                                             "  US-PAY-99 (branch `us-pay-99-a`): the gate keeps failing",
                                             "  US-PAY-100 (branch `us-pay-100-b`): which limit applies?"])

    def test_us_dlv_51_ac1_the_reason_is_the_rest_of_the_first_line_trimmed(self):
        for body in ["PARKED:   which limit: 5 or 10?  \n\nThe full question.", "PARKED:which limit: 5 or 10?\r\nmore\r\n",
                     "PARKED:\twhich limit: 5 or 10?\t\nPARKED: not this line"]:
            with self.subTest(body=body):
                out = self.listed([request(5, "us-pay-01-a", body)])
                self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): which limit: 5 or 10?"])

    def test_us_dlv_51_ac1_the_latest_marker_counts_and_a_later_reply_does_not_hide_it(self):
        out = self.listed([request(5, "us-pay-01-a", "PARKED: first", "a note", "PARKED: second", "looking at this")])
        self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): second"])

    def test_us_dlv_51_ac1_the_highest_numbered_request_that_carries_a_marker_counts(self):
        # Request 4's marker is the newer comment, so the number decides, not the comments' dates.
        marked = [request(4, "us-pay-01-a", "a note", "PARKED: older request"), request(12, "us-pay-01-a", "PARKED: newer request"),
                  request(30, "us-pay-01-a", "no marker here")]
        for requests in (marked, marked[::-1]):
            with self.subTest(order=[r["number"] for r in requests]):
                out = self.listed(requests)
                self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): newer request"])


    def test_us_dlv_51_ac1_a_done_ticket_with_an_open_marked_request_is_listed_too(self):
        out = self.listed([request(5, "us-pay-01-a", "PARKED: still waiting")],
                          {f"{EPIC_DIR}/US-PAY-01-a.md": ticket("US-PAY-01", status="done", extra="adopted: true\n")})
        self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): still waiting"])


    def test_us_dlv_51_ac1_a_reason_the_output_encoding_lacks_does_not_break_status(self):
        p = self.project()
        p.rules([{"cli": "gh", "args": BRANCHES, "stdout": "[]"},
                 {"cli": "gh", "args": COMMENTS,
                  "stdout": json.dumps([request(5, "us-pay-01-a", "PARKED: limit 5 \u2192 10?")])}])
        out = self.status(p, PYTHONIOENCODING="cp1252")
        self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): limit 5 ? 10?"])


    def test_us_dlv_51_ac1_control_characters_in_a_reason_do_not_reach_the_terminal(self):
        out = self.listed([request(5, "us-pay-01-a", "PARKED: a\x1b[2J\x07b\x9b\tc")])
        self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): a?[2J?b?\tc"])


class NoneListedTest(Case):
    def test_us_dlv_51_ac2_no_parked_ticket_prints_a_zero_count_in_the_same_place(self):
        for requests in ([], [request(5, "us-pay-01-a", "looks good")]):
            with self.subTest(requests=requests):
                self.assertEqual(self.section(self.listed(requests)), ["PARKED 0"])

    def test_us_dlv_51_ac3_a_comment_that_does_not_begin_with_the_marker_does_not_count(self):
        for body in ["parked: x", "Parked: x", " PARKED: x", "\nPARKED: x", "Note: PARKED: x", "a question\nPARKED: x",
                     "PARKED x", ""]:
            with self.subTest(body=body):
                self.assertEqual(self.section(self.listed([request(5, "us-pay-01-a", body)])), ["PARKED 0"])

    def test_us_dlv_51_ac3_requests_without_comments_or_without_a_ticket_are_not_listed(self):
        out = self.listed([request(5, "us-pay-01-a"),
                           request(6, "docs/notes", "PARKED: x"),
                           request(7, "us-pay-01-a-2", "PARKED: x"),
                           request(8, "US-PAY-01-A", "PARKED: x"),
                           request(9, "epic", "PARKED: x")])  # epic.md is an epic's file, not a ticket branch
        self.assertEqual(self.section(out), ["PARKED 0"])


class NoReasonTest(Case):
    def test_us_dlv_51_ac4_a_marker_with_no_text_on_its_first_line_says_no_reason_given(self):
        for body in ["PARKED:", "PARKED:   ", "PARKED: \t\nThe question is on line two.", "PARKED:\r\nmore"]:
            with self.subTest(body=body):
                out = self.listed([request(5, "us-pay-01-a", body)])
                self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): (no reason given)"])


    def test_us_dlv_51_ac4_an_empty_marker_is_not_passed_over_for_an_older_one_with_a_reason(self):
        for requests in ([request(5, "us-pay-01-a", "PARKED: old question", "PARKED:")],
                         [request(4, "us-pay-01-a", "PARKED: old question"), request(12, "us-pay-01-a", "PARKED:")]):
            with self.subTest(requests=requests):
                out = self.listed(requests)
                self.assertEqual(self.section(out), ["PARKED 1", "  US-PAY-01 (branch `us-pay-01-a`): (no reason given)"])


class NotReadTest(Case):
    """The listing cannot be had: one NOTE where the section would be, and `status` still succeeds."""

    def assertNote(self, out, *parts):
        lines = out.splitlines()
        notes = [i for i, line in enumerate(lines) if line.startswith(NOTE)]
        self.assertEqual(len(notes), 1, out)
        for part in parts:
            self.assertIn(part, lines[notes[0]])
        self.assertFalse([x for x in lines if x.startswith("PARKED")], out)
        heads = [b.splitlines()[0] for b in out.split("\n\n")]
        at = next(i for i, h in enumerate(heads) if h.startswith(NOTE))
        self.assertEqual(heads[at - 1], "OPEN DECISIONS AND SPIKES", out)
        self.assertTrue(heads[at + 1].startswith("GAPS "), out)
        self.assertIn("LAST DELIVERIES", out)

    def test_us_dlv_51_ac5_a_failing_call_gives_the_first_line_of_the_error(self):
        p = self.project()
        p.rules([{"cli": "gh", "args": BRANCHES, "stdout": "[]"},
                 {"cli": "gh", "args": COMMENTS, "stderr": "HTTP 502: bad gateway\nsecond line of detail", "exit": 1}])
        out = self.status(p)
        self.assertNote(out, "failed: HTTP 502: bad gateway")
        self.assertNotIn("second line of detail", out)

    def test_us_dlv_51_ac5_output_of_an_unexpected_shape_gives_the_note(self):
        for stdout, part in [('{"message": "x"}', "unexpected shape"), ("<html>", "not JSON")]:
            with self.subTest(stdout=stdout):
                p = self.project()
                p.rules([{"cli": "gh", "args": BRANCHES, "stdout": "[]"},
                         {"cli": "gh", "args": COMMENTS, "stdout": stdout}])
                self.assertNote(self.status(p), part)

    def test_us_dlv_51_ac5_a_missing_cli_gives_the_note(self):
        p = self.project()
        # A PATH holding git alone: the machine's own `gh`, if it has one, must not be found.
        folder = Path(tempfile.mkdtemp(prefix="kitchen-test-path-"))
        self.addCleanup(shutil.rmtree, folder, ignore_errors=True)
        os.symlink(shutil.which("git"), folder / "git")
        self.assertNote(self.status(p, PATH=str(folder)), "`gh` is not installed")


class GitLabTest(NotReadTest):
    host = "gitlab"
    # The GitHub cases above are not run again on this host.
    test_us_dlv_51_ac5_a_failing_call_gives_the_first_line_of_the_error = None
    test_us_dlv_51_ac5_output_of_an_unexpected_shape_gives_the_note = None
    test_us_dlv_51_ac5_a_missing_cli_gives_the_note = None

    def test_us_dlv_51_ac5_gitlab_cannot_list_comments_yet(self):
        p = self.project()
        p.rules([{"cli": "glab", "args": ["mr", "list"], "stdout": "[]"}])
        out = self.status(p)
        self.assertNote(out, "not supported yet")
        # The whole line, so nothing is added around the error.
        self.assertIn(f"\n{NOTE}listing merge requests with their notes is not supported yet\n", out)


class ManualHostTest(Case):
    host = "manual"

    def test_us_dlv_51_ac6_the_manual_host_reads_nothing_and_prints_nothing(self):
        p = self.project()
        out = self.status(p)
        self.assertNotIn("PARKED", out)
        self.assertNotIn(NOTE.strip(), out)
        self.assertIn("\n\nOPEN DECISIONS AND SPIKES\n\nGAPS ", out)
        self.assertEqual(p.calls(), [])

    def test_us_dlv_51_ac6_silence_is_chosen_by_the_host_not_by_the_listing_being_unsupported(self):
        # GitLab and the manual host both cannot list; only the manual host, which cannot park, is silent.
        outputs = {}
        for host in ("manual", "gitlab"):
            self.host = host
            p = self.project()
            p.rules([{"cli": "glab", "args": ["mr", "list"], "stdout": "[]"}])
            outputs[host] = self.status(p)
        self.assertIn("\n\n" + NOTE, outputs["gitlab"])
        self.assertNotIn("PARKED", outputs["manual"])
        self.assertNotIn(NOTE.strip(), outputs["manual"])


if __name__ == "__main__":
    unittest.main()
