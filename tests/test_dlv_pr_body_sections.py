"""US-DLV-44 (adopted): `deliver.py pr-body` prints every section, and the supervised approval lines, for
each delivered type (DLV-R50; decision log, "Criteria that already hold move to an adopted story").

These criteria were US-DLV-40's AC4 and AC5: behavior that predates the backlog and stays true once
`pr-body` refuses epics. They hold already, so these tests pass on the code they describe.

Each test builds a throwaway project and runs `scripts/deliver.py pr-body <ID>` as a subprocess,
reusing the fixtures of tests/test_dlv_pr_body_types.py. No no-trace marker: the test names are
real tags of US-DLV-44.
"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import kitchen_yml  # noqa: E402
import test_dlv_pr_body_types as base  # noqa: E402  (a module import, so its test class is not collected here again)
from test_dlv_pr_body_types import DECISION, SECTIONS, SPIKE, STORY, TASK, sections  # noqa: E402


class PrBodySections(unittest.TestCase):
    project = base.PrBodyPerType.project
    pr_body = base.PrBodyPerType.pr_body

    def test_us_dlv_44_ac1_every_delivered_type_gets_the_sections_in_order(self):
        p = self.project()
        for tid in (STORY, TASK, SPIKE, DECISION):
            with self.subTest(tid=tid):
                out = self.pr_body(p, tid)
                self.assertEqual(re.findall(r"^## (.+)$", out, flags=re.M), SECTIONS)
                s = sections(out)
                for title in ("Gaps found", "Decisions", "Platform changes"):
                    self.assertEqual(s[title], "- None", title)
                self.assertEqual(s["Test changes"], "None")

    def test_us_dlv_44_ac2_supervised_ends_every_plan_with_the_approval_lines(self):
        approvals = "Plan approved by: \nTests approved by: "
        supervised = self.project(kitchen=kitchen_yml(autonomy="supervised"))
        default = self.project()
        for tid in (STORY, TASK, SPIKE, DECISION):
            with self.subTest(tid=tid):
                out = self.pr_body(supervised, tid)
                plan = out.split("## Plan\n", 1)[1].split("## Gaps found", 1)[0].rstrip("\n")
                self.assertTrue(plan.endswith(approvals), plan)
                if tid == STORY:
                    self.assertTrue(plan.endswith("Constrained by:\n\n" + approvals), plan)
                self.assertNotIn("approved by", self.pr_body(default, tid))


if __name__ == "__main__":
    unittest.main()
