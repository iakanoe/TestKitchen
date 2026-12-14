"""US-DEF-37: a done story whose every criterion was replaced passes the readiness check (DEF-R56).

`backlog_check.py` reports `needs at least one live acceptance criterion` for a story or task
with no live criterion. The one exception (AC1): a `done` story or task that has criteria, all
crossed out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ticket ID>)` with one story, task,
decision, or spike ID and nothing after it (whatever `kitchen_lib.TICKET_ID` accepts). Every other case stays an error (AC2: a `done`
ticket; AC3: a `ready` or `in-progress` one).

Each test builds a throwaway project from the baseline of `tests/test_backlog_check.py` and runs
`scripts/backlog_check.py` as a subprocess. This file carries no no-trace marker, so its test
names are real tags of US-DEF-37. Ticket references are joined from parts (see `ref`), so this
repository's own trace scan never reads them as tags of tickets that do not exist here.

The error cases of AC2 and AC3 already hold before the exception exists, so each is a pair:
the denied ticket is an error, and the same ticket with every criterion replaced and status
`done` passes. The second half is what fails without the exception, so each pair proves the
boundary of the new rule and not an old one. The replacing tickets named in the placeholders
are ones the baseline has (US-PAY-01, TASK-PAY-02), so no test depends on whether the named
ticket exists (US-DEF-38 may check that later).
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import ticket  # noqa: E402
from test_backlog_check import US5, Base  # noqa: E402

ERROR = "needs at least one live acceptance criterion"
TASK5 = "backlog/PAY-payments/TASK-PAY-05-new.md"
STORY = "US-PAY-05"
TASK = "TASK-PAY-05"


def ref(tid, n):
    """`<ticket>/AC<n>`, assembled so this file's text holds no criterion reference."""
    return tid + "/" + "AC" + str(n)


def tid(prefix, number):
    """A fixture ticket ID, assembled so this file's text holds no ID of a ticket that does not exist here."""
    return prefix + "-PAY-" + number


def gone(by="US-PAY-01"):
    """The placeholder of a criterion crossed out as replaced."""
    return f"(removed 2026-12-14, replaced by {by})"


def build(kind, status, criteria):
    """(path, text) of a story or task `STORY`/`TASK` with the given criterion texts."""
    extra = "refined: 2026-01-05\n" if status == "in-progress" else ""
    if kind == "story":
        return US5, ticket(STORY, status=status, criteria=criteria, extra=extra)
    return TASK5, ticket(TASK, type="task", status=status, reqs=("PAY-R02",), criteria=criteria, extra=extra)


class ReplacedStoryTest(Base):
    def passes(self, kind, status, criteria):
        path, text = build(kind, status, criteria)
        self.assertClean({path: text})

    def fails(self, kind, status, criteria):
        path, text = build(kind, status, criteria)
        self.assertError({path: text}, ERROR)

    def pair(self, kind, status, criteria):
        """The denied ticket is an error, and its all-replaced `done` twin passes."""
        self.passes(kind, "done", [gone()] * max(len(criteria), 1))
        self.fails(kind, status, criteria)


class AllowedTest(ReplacedStoryTest):
    """US-DEF-37/AC1: a done story or task with every criterion replaced is accepted."""

    def test_us_def_37_ac1_a_done_story_with_every_criterion_replaced_passes(self):
        self.passes("story", "done", [gone(), gone()])

    def test_us_def_37_ac1_a_done_task_with_every_criterion_replaced_passes(self):
        self.passes("task", "done", [gone()])

    def test_us_def_37_ac1_each_criterion_may_be_replaced_by_a_different_ticket(self):
        self.passes("story", "done", [gone("US-PAY-01"), gone("TASK-PAY-02")])

    def test_us_def_37_ac1_a_decision_or_spike_may_be_the_replacing_ticket_id(self):
        self.passes("story", "done", [gone(tid("DEC", "01")), gone(tid("SPK", "03"))])


class DoneDeniedTest(ReplacedStoryTest):
    """US-DEF-37/AC2: any other done story or task with no live criterion is an error."""

    def test_us_def_37_ac2_no_criterion_at_all_is_an_error(self):
        self.pair("story", "done", [])
        self.pair("task", "done", [])

    def test_us_def_37_ac2_one_criterion_removed_for_another_reason_is_an_error(self):
        self.pair("story", "done", [gone(), "(removed 2026-12-14, no longer needed)"])
        self.pair("task", "done", ["(removed 2026-12-14, no longer needed)", gone()])

    def test_us_def_37_ac2_every_criterion_removed_for_another_reason_is_an_error(self):
        self.pair("story", "done", ["(removed 2026-12-14, no longer needed)", "(removed 2026-12-14, out of scope)"])

    def test_us_def_37_ac2_replaced_by_without_an_id_is_an_error(self):
        self.pair("story", "done", ["(removed 2026-12-14, replaced by)", gone()])

    def test_us_def_37_ac2_replaced_by_two_ids_is_an_error(self):
        for by in ("US-PAY-01 and TASK-PAY-02", "US-PAY-01, TASK-PAY-02", "US-PAY-01 TASK-PAY-02"):
            with self.subTest(by=by):
                self.pair("story", "done", [gone(by)])

    def test_us_def_37_ac2_something_that_is_not_a_ticket_id_is_an_error(self):
        for by in ("AC4", ref("US-PAY-01", 2), "US-PAY-1", "us-pay-01", "PAY-R01"):
            with self.subTest(by=by):
                self.pair("story", "done", [gone(by)])

    def test_us_def_37_ac2_text_after_the_id_is_an_error(self):
        for by in ("US-PAY-01 (see notes)", "US-PAY-01.", "US-PAY-01, done", "US-PAY-01;"):
            with self.subTest(by=by):
                self.pair("story", "done", [gone(by)])

    def test_us_def_37_ac2_a_reason_that_only_mentions_replaced_by_is_an_error(self):
        self.pair("story", "done", ["(removed 2026-12-14, not replaced by US-PAY-01)"])


class OpenDeniedTest(ReplacedStoryTest):
    """US-DEF-37/AC3: a ready or in-progress story or task with no live criterion is always an error."""

    def test_us_def_37_ac3_every_criterion_replaced_is_still_an_error_before_done(self):
        for kind in ("story", "task"):
            for status in ("ready", "in-progress"):
                with self.subTest(kind=kind, status=status):
                    self.pair(kind, status, [gone(), gone()])

    def test_us_def_37_ac3_a_mix_of_reasons_is_an_error_before_done(self):
        for status in ("ready", "in-progress"):
            with self.subTest(status=status):
                self.pair("story", status, [gone(), "(removed 2026-12-14, no longer needed)"])

    def test_us_def_37_ac3_every_criterion_removed_for_another_reason_is_an_error_before_done(self):
        for status in ("ready", "in-progress"):
            with self.subTest(status=status):
                self.pair("story", status, ["(removed 2026-12-14, no longer needed)", "(removed 2026-12-14, out of scope)"])

    def test_us_def_37_ac3_no_criterion_at_all_is_an_error_before_done(self):
        for status in ("ready", "in-progress"):
            with self.subTest(status=status):
                self.pair("story", status, [])


if __name__ == "__main__":
    unittest.main()
