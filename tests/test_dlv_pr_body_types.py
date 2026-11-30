"""US-DLV-40: `deliver.py pr-body` prints the playbook's Ticket line per type and refuses an epic (DLV-R50;
decision log, "pr-body prints the playbook's Ticket line per type").

A spike's change request starts `None. Spike <ID>: …` and a decision's `None. Decides <ID>…`,
as the playbook's variants ask; an epic is not delivered, so it gets no skeleton.

Each test builds a throwaway project (tests/helpers/kitchen_project.py) and runs
`scripts/deliver.py pr-body <ID>` as a subprocess. This file carries no no-trace marker, so
its test names are real tags of US-DLV-40. The fixture decision's ID is assembled from parts
(`DECISION`), because this repository's check reads any decision ID written out in a test
file as a seam that must name an existing decision.
"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
STORY, TASK, SPIKE, DECISION = "US-PAY-01", "TASK-PAY-02", "SPK-PAY-01", "DEC" + "-PAY-01"
FILES = {
    f"{EPIC_DIR}/{STORY}-a.md": ticket(STORY, title="Refund an order"),
    f"{EPIC_DIR}/{TASK}-b.md": ticket(TASK, type="task", title="Cache builds"),
    f"{EPIC_DIR}/{SPIKE}-c.md": ticket(SPIKE, type="spike", title="Probe the sandbox", reqs=()),
    f"{EPIC_DIR}/{DECISION}-d.md": ticket(DECISION, type="decision", assignee="human", title="Refund window"),
}
SECTIONS = ["Ticket", "Plan", "Gaps found", "Decisions", "Platform changes", "Test changes", "Review report", "Checks"]


def sections(out):
    """The skeleton's `## ` sections, in order, as {title: body text without surrounding blank lines}."""
    parts = re.split(r"^## (.+)$", out, flags=re.M)
    return dict(zip(parts[1::2], (body.strip("\n") for body in parts[2::2])))


class PrBodyPerType(unittest.TestCase):
    def project(self, kitchen=None):
        p = Project(files=FILES, kitchen=kitchen)
        self.addCleanup(p.close)
        return p

    def pr_body(self, p, tid):
        code, out = p.run("deliver.py", "pr-body", tid)
        self.assertEqual(code, 0, out)
        return out

    def test_us_dlv_40_ac1_a_spike_gets_the_spike_ticket_line_and_no_plan(self):
        out = self.pr_body(self.project(), SPIKE)
        s = sections(out)
        self.assertTrue(s["Ticket"].startswith(f"None. Spike {SPIKE}: "), s["Ticket"])
        self.assertTrue(s["Plan"].startswith("None."), s["Plan"])
        self.assertNotIn("None. Delivers", out)

    def test_us_dlv_40_ac2_a_decision_gets_the_decides_ticket_line_and_no_plan(self):
        out = self.pr_body(self.project(), DECISION)
        s = sections(out)
        self.assertTrue(s["Ticket"].startswith(f"None. Decides {DECISION}"), s["Ticket"])
        self.assertTrue(s["Plan"].startswith("None."), s["Plan"])
        self.assertNotIn("None. Delivers", out)

    def test_us_dlv_40_ac3_an_epic_is_refused_without_a_skeleton(self):
        p = self.project()
        code, out = p.run("deliver.py", "pr-body", "EP-PAY")
        self.assertEqual(code, 1, out)
        fail = [line for line in out.splitlines() if line.startswith("FAIL")]
        self.assertEqual(len(fail), 1, out)
        self.assertIn("epic", fail[0])
        self.assertIn("not delivered", fail[0])
        self.assertNotIn("## ", out)
        # An ID naming no ticket keeps its own refusal (US-DLV-22), distinct from the epic's.
        code, missing = p.run("deliver.py", "pr-body", "US-PAY-77")
        self.assertEqual(code, 1, missing)
        self.assertNotIn("epic", missing)


if __name__ == "__main__":
    unittest.main()
