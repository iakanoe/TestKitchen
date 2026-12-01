---
id: TASK-DEF-10
type: task
title: Add the replaces edit to the define and why guides
epic: EP-DEF
source_reqs: [DEF-R25, DEF-R46]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

`guide/define.md` and `guide/why.md` say done tickets are never rewritten, with no mention of the one allowed edit: a criterion is crossed out when a ticket that lists it under `replaces:` is delivered. This task adds the edit to both guides, in the words `playbooks/define.md` uses.

## Acceptance criteria

- AC1: `guide/define.md`, where it says "Done tickets are never rewritten: a change to delivered behavior is a new ticket.", also says that the one allowed edit is crossing out a replaced criterion as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` when the ticket that lists it under `replaces:` is delivered.
- AC2: `guide/why.md`, the bullet "Done tickets are never rewritten.", says the same.

## Notes

- Implements DEC-DEF-07, option (a), decided 2026-12-01 by Ianick Noejovich. The rule is in `playbooks/define.md` and `backlog/README.md` (DEF-R46); the guides summarize it for people who do not read the playbook (DEF-R25).
- An untestable task: the final review verifies each criterion by reading the files. `guide/` is not installed and is edited in place.
- Draft: written when DEC-DEF-07 was decided; its criteria and owner wait for `/define refine`.

## Open questions

- None.
