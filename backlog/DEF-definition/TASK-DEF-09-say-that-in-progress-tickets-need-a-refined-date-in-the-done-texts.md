---
id: TASK-DEF-09
type: task
title: Say that in-progress tickets need a refined date in the Done texts
epic: EP-DEF
source_reqs: [DEF-R20, DEF-R53]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-01
---

Five texts say a ready ticket without `refined:` keeps the product from being fully defined, while `backlog_check.py --gaps` (DEF-R20) lists every ready or in-progress story, task, or spike without `refined:`. This task rewords the five texts to match; `--gaps` does not change.

## Acceptance criteria

- AC1: The "Done" paragraph of `template/playbooks/define.md` says "every ready or in-progress ticket refined" where it now says "every ready ticket refined".
- AC2: The sweep table row of `template/playbooks/define.md` reads "A ready or in-progress ticket without `refined:`" where it now reads "A ready ticket without `refined:`".
- AC3: `guide/define.md`, "Done means no gaps", says "every ready or in-progress ticket is refined" where it now says "every ready ticket is refined".
- AC4: The `refined` bullet of `template/backlog/README.md` says "A ready or in-progress ticket without it counts as a definition gap." where it now says "A ready ticket without it counts as a definition gap."
- AC5: The `--gaps` sentence of `guide/workflow.md` says "ready or in-progress tickets not yet refined" where it now says "ready tickets not yet refined".

## Notes

- Implements DEC-DEF-06, option (a), decided 2026-12-01 by Ianick Noejovich, widened the same day to the sweep row, the backlog README, and the workflow guide (requirement DEF-R53). The difference rarely shows, since a ticket becomes in-progress from ready, so it was normally refined before.
- The widening from the two Done texts to the five is recorded in the decision log, "How the three follow-up tickets were refined" (decided 2026-12-01 by Ianick Noejovich). The approved v0.1 spec (`docs/spec-v0.1.md`) keeps its own wording on purpose.
- An untestable task: the final review verifies each criterion by reading the files (decision log, "Review-only work stays in untestable tasks"). The product copies are `template/playbooks/define.md` and `template/backlog/README.md`; the root copies are an installed release that changes only through `init.py update`. `guide/` is not installed and is edited in place. The work includes reinstalling with `python3 init.py update --source . --yes`, so the root copies and `kitchen.lock` match.
- Related, compatible: TASK-DEF-03 (done) and DEF-R44 reworded the same Done texts for observed requirements, drafts, and coverage; this task adds the refined clause only.

## Open questions

- None.
