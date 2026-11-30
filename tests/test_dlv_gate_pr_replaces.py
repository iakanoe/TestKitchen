"""US-DLV-41: `gate pr` refuses a delivery that leaves a replaced criterion live, or crossed out
other than as replaced by the delivered ticket (DLV-R51; decision log, the `replaces:` entries).

A ticket that changes done behavior lists the old criteria under `replaces:`; its change request
crosses each one out in the done ticket as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`.
`gate pr` reads the tickets at `--head` (US-DLV-38), so a criterion crossed out only in the
checkout still counts as live.

Each test builds a fixture branch the way the workflow builds it (the helpers of
tests/test_deliver.py and tests/test_dlv_gate_pr_at_head.py) in a throwaway project, then runs
`scripts/deliver.py gate pr` as a subprocess. This file carries no no-trace marker, so its test
names are real tags of US-DLV-41; fixture criterion references are assembled from parts (`ref`),
so this repository's trace scan never reads them as tags of tickets that do not exist here.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_deliver as td  # noqa: E402
import test_dlv_gate_pr_at_head as ah  # noqa: E402  (a module import, so its test classes are not collected here)
from helpers.kitchen_project import ticket  # noqa: E402

TID = "US-PAY-" + "99"   # the fixture story of tests/test_deliver.py, the delivered ticket
OLD = "US-PAY-" + "10"   # a done story whose criteria it replaces
OLD_PATH = f"{td.EPIC_DIR}/{OLD}-old-rule.md"
LIVE = {1: "Given a fixture, when it is checked, then it passes.",
        2: "Given a fixture, when it is checked again, then it still passes."}


def ref(tid, n):
    """`<ticket>/AC<n>`, assembled so this file's text holds no criterion reference."""
    return tid + "/" + "AC" + str(n)


def old_story(crossed=()):
    """The done story, with each criterion in `crossed` turned into the placeholder delivery writes."""
    text = ticket(OLD, title="Old rule", status="done")
    for n in crossed:
        text = text.replace(f"- AC{n}: {LIVE[n]}", f"- AC{n}: (removed 2026-11-30, replaced by {TID})")
    return text


def replacer(*entries):
    """The fixture story text (a function of the status) listing `entries` under `replaces:`."""
    block = "replaces:\n" + "".join(f"  - {e}\n" for e in entries) if entries else ""
    return lambda status: td.story(status, extra=block)


def still_live(n):
    """The exact FAIL line AC2 names for a replaced criterion still live at --head."""
    return (f"FAIL {ref(OLD, n)} is replaced but still live: "
            f"cross it out as (removed YYYY-MM-DD, replaced by {TID})")


def not_as_replaced(n):
    """The exact FAIL line AC1 names for a replaced criterion crossed out some other way."""
    return (f"FAIL {ref(OLD, n)} is crossed out but not as replaced by {TID}: "
            f"cross it out as (removed YYYY-MM-DD, replaced by {TID})")


class ReplacedCriteriaAtHead(ah.AtHead):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.p.write(OLD_PATH, old_story())
        cls.base = cls.p.commit(f"chore: {OLD} is done")

    def delivered(self, entries, crossed):
        """A branch that follows the workflow, replacing `entries` and crossing out `crossed` at its head."""
        return self.passing(text=replacer(*entries), before_record=lambda: self.write(OLD_PATH, old_story(crossed)))

    def test_us_dlv_41_ac1_every_replaced_criterion_crossed_out_at_head_passes(self):
        for entries, crossed in (((ref(OLD, 1),), (1,)), ((ref(OLD, 1), ref(OLD, 2)), (1, 2))):
            with self.subTest(crossed=crossed):
                self.p.git("checkout", "-q", "--force", "--detach", self.base)
                head, body = self.delivered(entries, crossed)
                self.assertVerdict(self.gate_at(head, body), 0, f"PASS pr: {TID}")
                # Judged at --head: from the claim commit, where the criteria are still live, it passes too.
                self.assertVerdict(self.gate_at(head, body, checkout=self.claim_of(head)), 0, f"PASS pr: {TID}")
                self.assertNotIn("is replaced but still live", self.gate_at(head, body)[1])

    def test_us_dlv_41_ac1_a_ticket_without_replaces_passes_as_before(self):
        head, body = self.delivered((), ())
        self.assertVerdict(self.gate_at(head, body), 0, f"PASS pr: {TID}")

    def test_us_dlv_41_ac1_crossed_out_naming_another_ticket_or_reason_fails(self):
        # 990 starts with the delivered ID: a prefix match must not pass it.
        for reason in ("replaced by " + "US-PAY-" + "77", "replaced by " + "US-PAY-" + "990", "no longer needed"):
            with self.subTest(reason=reason):
                self.p.git("checkout", "-q", "--force", "--detach", self.base)
                # AC1 crossed out with `reason`, AC2 crossed out the way delivery writes it.
                text = old_story((2,)).replace(f"- AC1: {LIVE[1]}", f"- AC1: (removed 2026-11-30, {reason})")
                head, body = self.passing(text=replacer(ref(OLD, 1), ref(OLD, 2)),
                                          before_record=lambda: self.write(OLD_PATH, text))
                code, out = self.gate_at(head, body)
                self.assertEqual(code, 1, out)
                self.assertIn(not_as_replaced(1), out.splitlines())
                self.assertNotIn(not_as_replaced(2), out.splitlines())
                self.assertNotIn(still_live(1), out.splitlines())

    def test_us_dlv_41_ac1_a_placeholder_without_a_dated_removal_fails(self):
        """Only the exact `(removed YYYY-MM-DD, replaced by <ID>)` passes. A malformed date is not a
        removed criterion to backlog_check.py (its REMOVED pattern), so either refusal line may name it."""
        text = old_story().replace(f"- AC1: {LIVE[1]}", f"- AC1: (removed 30 Nov 2026, replaced by {TID})")
        head, body = self.passing(text=replacer(ref(OLD, 1)), before_record=lambda: self.write(OLD_PATH, text))
        code, out = self.gate_at(head, body)
        self.assertEqual(code, 1, out)
        lines = out.splitlines()
        self.assertTrue(not_as_replaced(1) in lines or still_live(1) in lines, out)

    def test_us_dlv_41_ac2_a_replaced_criterion_still_live_at_head_fails(self):
        head, body = self.delivered((ref(OLD, 1), ref(OLD, 2)), (1,))
        code, out = self.gate_at(head, body)
        self.assertEqual(code, 1, out)
        self.assertIn(still_live(2), out.splitlines())
        self.assertNotIn(still_live(1), out.splitlines())

    def test_us_dlv_41_ac2_crossed_out_only_in_the_checkout_still_fails(self):
        head, body = self.delivered((ref(OLD, 1),), ())
        self.write(OLD_PATH, old_story((1,)))  # an uncommitted edit: not part of --head
        code, out = self.gate_at(head, body)
        self.assertEqual(code, 1, out)
        self.assertIn(still_live(1), out.splitlines())

    def test_us_dlv_41_ac2_each_live_replaced_criterion_gets_its_own_line(self):
        head, body = self.delivered((ref(OLD, 1), ref(OLD, 2)), ())
        code, out = self.gate_at(head, body)
        self.assertEqual(code, 1, out)
        for n in (1, 2):
            self.assertIn(still_live(n), out.splitlines())

    def test_an_entry_the_gate_cannot_resolve_is_left_to_the_backlog_check(self):
        """Plumbing, not a criterion: a missing ticket or criterion is left to backlog_check.py
        (US-DEF-33), which reports it; the gate never crashes on it."""
        head, body = self.delivered((ref("US-PAY-" + "55", 1), ref(OLD, 7)), ())
        code, out = self.gate_at(head, body)
        self.assertNotIn("Traceback", out)
        self.assertNotIn("is replaced but still live", out)
        self.assertNotIn("is crossed out but not as replaced", out)


if __name__ == "__main__":
    unittest.main()
