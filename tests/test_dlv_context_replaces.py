"""US-DLV-45: `deliver.py context <ID>` lists each ticket named in `replaces:` among the related
tickets, with the replaced criteria after its status (DLV-R71; DEC-DLV-04, option (a)).

A ticket that changes done behavior lists the old criteria under `replaces:`, and its delivery
crosses them out in the done tickets (step 10 of the playbook). Listing those tickets at step 1,
as `context` already lists the tickets named in `fixes:`, tells the agent which done tickets it
will edit. The line is `- <T> (<title>): <status>; replaces AC2, AC4`: one line per ticket, the
criteria in ascending number order, each once.

Each test builds a throwaway project (tests/helpers/kitchen_project.py) and runs
`scripts/deliver.py context` as a subprocess, then compares the exact lines of the "Related
tickets" section. This file carries no no-trace marker, so its test names are real tags of
US-DLV-45; fixture criterion references are assembled from parts (`ref`), so this repository's
trace scan never reads them as tags of tickets that do not exist here.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
TID = "US-PAY-" + "01"      # the delivered fixture story, which lists `replaces:`
OLD = "US-PAY-" + "10"      # a done story whose criteria it replaces
NEIGHBOR = "US-PAY-" + "11"  # a ticket named in the body that sorts after OLD, so appending it last or sorting differ
OTHER = "US-PAY-" + "12"    # a second done story whose criteria it replaces
GONE = "US-PAY-" + "77"     # a ticket that does not exist
OLD_TITLE = "Old rule"
TEN = [f"Given fixture {i}, when it is checked, then it passes." for i in range(1, 11)]


def ref(tid, n):
    """`<ticket>/AC<n>`, assembled so this file's text holds no criterion reference."""
    return tid + "/" + "AC" + str(n)


def replaces(*entries):
    """The frontmatter block listing `entries` under `replaces:`."""
    return "replaces:\n" + "".join(f"  - {e}\n" for e in entries)


class ContextListsReplacedTickets(unittest.TestCase):
    def related(self, entries, extra="", body_extra="", blocked_by=(), old_status="done", with_old=True, neighbor=False,
                other=False):
        """The lines of the "Related tickets" section for the fixture story listing `entries` under `replaces:`."""
        files = {f"{EPIC_DIR}/{TID}-a.md": ticket(TID, extra=replaces(*entries) + extra, body_extra=body_extra,
                                                 blocked_by=blocked_by)}
        if with_old:
            files[f"{EPIC_DIR}/{OLD}-old-rule.md"] = ticket(OLD, title=OLD_TITLE, status=old_status, criteria=TEN)
        if other:
            files[f"{EPIC_DIR}/{OTHER}-other-rule.md"] = ticket(OTHER, title="Other rule", status="done")
        if neighbor:
            files[f"{EPIC_DIR}/{NEIGHBOR}-b.md"] = ticket(NEIGHBOR, title="Neighbor")
        p = Project(files=files)
        self.addCleanup(p.close)
        code, out = p.run("deliver.py", "context", TID)
        self.assertEqual(code, 0, out)
        section = out.split("## Related tickets\n", 1)[1].split("\n## ", 1)[0]
        return [line for line in section.splitlines() if line.strip()]

    def test_us_dlv_45_ac1_a_replaced_criterion_is_listed_with_title_status_and_criterion(self):
        for status in ("done", "in-progress"):
            with self.subTest(status=status):
                self.assertEqual(self.related([ref(OLD, 1)], old_status=status),
                                 [f"- {OLD} ({OLD_TITLE}): {status}; replaces AC1"])

    def test_us_dlv_45_ac2_several_criteria_of_one_ticket_make_one_line_in_ascending_order(self):
        for entries in ((2, 4), (4, 2), (2, 4, 2, 4), (10, 4, 2, 4, 10)):
            with self.subTest(entries=entries):
                want = sorted(set(entries))   # numeric order: AC2 before AC10
                self.assertEqual(self.related([ref(OLD, n) for n in entries]),
                                 [f"- {OLD} ({OLD_TITLE}): done; replaces " + ", ".join(f"AC{n}" for n in want)])

    def test_us_dlv_45_ac3_a_replaced_ticket_also_named_elsewhere_is_listed_once_with_the_suffix(self):
        want = f"- {OLD} ({OLD_TITLE}): done; replaces AC1"
        cases = {"the body": dict(body_extra=f" Relates to {OLD}."),
                 "blocked_by": dict(blocked_by=(OLD,)),
                 "fixes": dict(extra=f"fixes: [{ref(OLD, 1)}]\n"),
                 "all three": dict(body_extra=f" Relates to {OLD}.", blocked_by=(OLD,),
                                   extra=f"fixes: [{ref(OLD, 1)}]\n")}
        for name, kw in cases.items():
            with self.subTest(named_in=name):
                self.assertEqual(self.related([ref(OLD, 1)], **kw), [want])

    def test_us_dlv_45_ac3_the_replaced_ticket_keeps_its_place_among_the_related_tickets(self):
        # The existing order (ticket_sort_key); only the replaced ticket's line gains the suffix. The replaced
        # ticket sorts before the neighbor, so an implementation that appended it last would differ.
        lines = self.related([ref(OLD, 1)], body_extra=f" Relates to {NEIGHBOR}.", neighbor=True)
        self.assertEqual(lines, [f"- {OLD} ({OLD_TITLE}): done; replaces AC1", f"- {NEIGHBOR} (Neighbor): ready"])

    def test_us_dlv_45_ac2_criteria_of_two_tickets_make_one_line_each_in_ticket_order(self):
        # `replaces:` lists the later ticket first and interleaves the criteria of the two tickets.
        lines = self.related([ref(OTHER, 2), ref(OLD, 4), ref(OTHER, 1), ref(OLD, 2)], other=True)
        self.assertEqual(lines, [f"- {OLD} ({OLD_TITLE}): done; replaces AC2, AC4",
                                 f"- {OTHER} (Other rule): done; replaces AC1, AC2"])

    def test_us_dlv_45_ac4_a_replaced_ticket_that_does_not_exist_is_listed_as_such(self):
        self.assertEqual(self.related([ref(GONE, 3)], with_old=False), [f"- {GONE}: does not exist; replaces AC3"])
        self.assertEqual(self.related([ref(GONE, 3), ref(GONE, 1), ref(GONE, 3)], with_old=False),
                         [f"- {GONE}: does not exist; replaces AC1, AC3"])

    def test_us_dlv_45_ac5_a_criterion_the_replaced_ticket_lacks_is_still_named(self):
        # The fixture story has ten criteria, so AC11 is one it lacks; backlog_check.py is what rejects it.
        for n in (11, 99):
            with self.subTest(criterion=n):
                self.assertEqual(self.related([ref(OLD, n)]), [f"- {OLD} ({OLD_TITLE}): done; replaces AC{n}"])

    def test_a_malformed_replaces_entry_is_skipped_and_the_rest_is_listed(self):
        # Plumbing, not a criterion (the ticket's Notes), so it carries no tag. It fails today only because the valid
        # entry is not listed yet; it guards that a malformed entry neither crashes the command nor shows up.
        self.assertEqual(self.related(["not-a-reference", OLD, f"{OLD}/AC", ref(OLD, 1)]),
                         [f"- {OLD} ({OLD_TITLE}): done; replaces AC1"])


if __name__ == "__main__":
    unittest.main()
