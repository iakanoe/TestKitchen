---
id: TASK-DEF-10
type: task
title: Add the replaces edit to the define and why guides
epic: EP-DEF
source_reqs: [DEF-R46, DEF-R54]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
refined: 2026-12-01
---

`guide/define.md` and `guide/why.md` say done tickets are never rewritten, with no mention of the one allowed edit: a criterion is crossed out when a ticket that lists it under `replaces:` is delivered. This task adds the edit to both guides, in the criteria's own words, which follow `playbooks/define.md` (its "Checkpoints" bullet "Done tickets are never rewritten").

## Acceptance criteria

- AC1: (removed 2026-12-22, replaced by TASK-DLV-08)
- AC2: (removed 2026-12-22, replaced by TASK-DLV-08)

## Notes

- Implements DEC-DEF-07, option (a), decided 2026-12-01 by Ianick Noejovich, through requirement DEF-R54. The rule itself is in `playbooks/define.md` and `backlog/README.md` (DEF-R46); the guides summarize it for people who do not read the playbook.
- An untestable task: the final review verifies each criterion by reading the files. A repeatable check: `grep -n "replaced by <ID>" guide/define.md guide/why.md` prints a line from each guide. `guide/` is not installed and is edited in place.

## Open questions

- None.
