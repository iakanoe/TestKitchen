"""US-DLV-39: release notes leave out adopted tickets on every path (DLV-R49; decision log, "Release notes leave out adopted tickets").

`adopt` records behavior that existed before the backlog did, as done tickets marked
`adopted: true`. Release notes list delivered changes only, so those tickets never appear,
whichever way `deliver.py release-notes` chooses tickets: by slice, by delivery records
added since the last tag, or every done ticket when there is no tag.

Each test builds a throwaway project (tests/helpers/kitchen_project.py) and runs
`scripts/deliver.py release-notes` as a subprocess, the way a person runs it. This file
carries no no-trace marker, so its test names are real tags of US-DLV-39. Fixture tickets
are named by plain IDs only (never `<ID>/AC<n>`), so this repository's trace scan does not
read them as tags.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
ADOPTED = "adopted: true\n"


def story(tid, outcome, extra="", status="done"):
    """A story whose "so that" outcome is `outcome` (release notes print it)."""
    return ticket(tid, status=status, extra=extra).replace("so that refunds are safe", f"so that {outcome}")


def task(tid, title, extra=""):
    return ticket(tid, type="task", status="done", title=title, extra=extra)


def record(tid, cr=None):
    """The path of a ticket's delivery record (`-cr<n>` when a follow-up change request wrote it)."""
    return f"{EPIC_DIR}/delivery/{tid}{f'-cr{cr}' if cr else ''}.md"


class ReleaseNotesLeaveOutAdopted(unittest.TestCase):
    def project(self, files, kitchen=None):
        p = Project(files={f"{EPIC_DIR}/{tid}-x.md": text for tid, text in files.items()}, kitchen=kitchen)
        self.addCleanup(p.close)
        return p

    def notes(self, p, *args):
        code, out = p.run("deliver.py", "release-notes", *args)
        self.assertEqual(code, 0, out)
        return out

    def assertNone(self, out, *ids):
        for tid in ids:
            self.assertNotIn(tid, out)

    def test_us_dlv_39_ac1_a_slice_lists_its_done_tickets_except_adopted_ones(self):
        p = self.project({
            "US-PAY-01": story("US-PAY-01", "nobody is refunded twice", "release: v1\n"),
            "US-PAY-02": story("US-PAY-02", "old refunds keep working", "release: v1\n" + ADOPTED),
            "TASK-PAY-03": task("TASK-PAY-03", "Cache builds", "release: v1\n"),
            "TASK-PAY-04": task("TASK-PAY-04", "Old cleanup job", "release: v1\n" + ADOPTED),
            "US-PAY-05": ticket("US-PAY-05", status="done", title="Restore refunds", extra="release: v1\nhotfix: true\n"),
            "US-PAY-06": story("US-PAY-06", "old receipts are sent", "release: v2\n" + ADOPTED),
            "US-PAY-07": story("US-PAY-07", "receipts reach customers", "release: v2\n"),
        }, kitchen=kitchen_yml(releases=["v1", "v2"]))
        out = self.notes(p, "v1")
        self.assertEqual(out, "# Release notes: v1\n\n## Payments\n\n- Nobody is refunded twice. (US-PAY-01)\n\n"
                              "## Other changes\n\n- Cache builds (TASK-PAY-03)\n- Restore refunds (US-PAY-05, hotfix)\n\n")
        self.assertNone(out, "US-PAY-02", "TASK-PAY-04", "US-PAY-06", "US-PAY-07")

    def test_us_dlv_39_ac2_since_the_last_tag_lists_new_records_except_adopted_tickets(self):
        p = self.project({
            "US-PAY-01": story("US-PAY-01", "nobody is refunded twice"),
            "US-PAY-02": story("US-PAY-02", "old refunds keep working", ADOPTED),
            "TASK-PAY-03": task("TASK-PAY-03", "Cache builds"),
            "TASK-PAY-04": task("TASK-PAY-04", "Old cleanup job", ADOPTED),
            "US-PAY-05": story("US-PAY-05", "receipts reach customers"),
        })
        p.write(record("US-PAY-05"), "# Delivery record: US-PAY-05\n")
        p.commit("docs: delivery record before the tag")
        p.git("tag", "v0.1.0")
        for tid, cr in (("US-PAY-01", 4), ("US-PAY-02", None), ("TASK-PAY-03", None), ("TASK-PAY-04", 7)):
            p.write(record(tid, cr), f"# Delivery record: {tid}\n")
        p.commit("docs: delivery records")
        out = self.notes(p)
        self.assertEqual(out, "# Release notes since v0.1.0\n\n## Payments\n\n- Nobody is refunded twice. (US-PAY-01)\n\n"
                              "## Other changes\n\n- Cache builds (TASK-PAY-03)\n\n")
        self.assertNone(out, "US-PAY-02", "TASK-PAY-04", "US-PAY-05")

    def test_us_dlv_39_ac3_without_a_tag_lists_every_done_ticket_except_adopted_ones(self):
        p = self.project({
            "US-PAY-01": story("US-PAY-01", "nobody is refunded twice"),
            "US-PAY-02": story("US-PAY-02", "old refunds keep working", ADOPTED),
            "TASK-PAY-03": task("TASK-PAY-03", "Cache builds"),
            "TASK-PAY-04": task("TASK-PAY-04", "Old cleanup job", ADOPTED),
            "US-PAY-05": story("US-PAY-05", "receipts reach customers"),
            "US-PAY-06": story("US-PAY-06", "refunds can be undone", status="ready"),
        })
        out = self.notes(p)
        self.assertEqual(out, "# Release notes\n\n## Payments\n\n- Nobody is refunded twice. (US-PAY-01)\n"
                              "- Receipts reach customers. (US-PAY-05)\n\n## Other changes\n\n- Cache builds (TASK-PAY-03)\n\n")
        self.assertNone(out, "US-PAY-02", "TASK-PAY-04", "US-PAY-06")

    def test_us_dlv_39_ac4_only_adopted_tickets_chosen_prints_no_changes_on_every_path(self):
        adopted = {
            "US-PAY-01": story("US-PAY-01", "old refunds keep working", "release: v1\n" + ADOPTED),
            "TASK-PAY-02": task("TASK-PAY-02", "Old cleanup job", "release: v1\n" + ADOPTED),
        }
        p = self.project(adopted, kitchen=kitchen_yml(releases=["v1", "v2"]))
        self.assertEqual(self.notes(p, "v1"), "# Release notes: v1\n\nNo changes.\n")
        self.assertEqual(self.notes(p), "# Release notes\n\nNo changes.\n")
        p.git("tag", "v0.1.0")
        p.write(record("US-PAY-01", 3), "# Delivery record: US-PAY-01\n")
        p.write(record("TASK-PAY-02"), "# Delivery record: TASK-PAY-02\n")
        p.commit("docs: delivery records")
        self.assertEqual(self.notes(p), "# Release notes since v0.1.0\n\nNo changes.\n")


if __name__ == "__main__":
    unittest.main()
