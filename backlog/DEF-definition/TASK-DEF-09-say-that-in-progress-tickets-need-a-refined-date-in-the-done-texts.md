---
id: TASK-DEF-09
type: task
title: Say that in-progress tickets need a refined date in the Done texts
epic: EP-DEF
source_reqs: [DEF-R20, DEF-R44]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

The "Done" texts say every ready ticket is refined, while `backlog_check.py --gaps` (DEF-R20) lists every ready or in-progress story, task, or spike without `refined:`. This task rewords the texts to match; `--gaps` does not change.

## Acceptance criteria

- AC1: The "Done" paragraph of `template/playbooks/define.md` says "every ready or in-progress ticket refined" where it now says "every ready ticket refined", and the sweep table's row "A ready ticket without `refined:`" says "A ready or in-progress ticket without `refined:`".
- AC2: `guide/define.md`, "Done means no gaps", says "every ready or in-progress ticket is refined" where it now says "every ready ticket is refined".

## Notes

- Implements DEC-DEF-06, option (a), decided 2026-12-01 by Ianick Noejovich. No requirement text changes: DEF-R44 already says the texts describe a fully defined product as `--gaps` checks it.
- The difference rarely shows, since a ticket becomes in-progress from ready, so it was normally refined before.
- An untestable task: the final review verifies each criterion by reading the files (decision log, "Review-only work stays in untestable tasks"). The product copy is `template/playbooks/define.md`; the root copy is an installed release that changes only through `init.py update`. `guide/` is not installed and is edited in place.
- Draft: written when DEC-DEF-06 was decided; its criteria and owner wait for `/define refine`.

## Open questions

- None.
