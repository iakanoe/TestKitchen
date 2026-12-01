---
id: US-DLV-45
type: story
title: List replaced tickets in the context
epic: EP-DLV
source_reqs: [DLV-R51]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As an agent delivering a ticket that replaces criteria of done tickets, I want `deliver.py context <ID>` to list each ticket named in `replaces:` among the related tickets, so that I see at step 1 which done tickets I will edit at step 10, as I already see the tickets named in `fixes:`.

## Acceptance criteria

- AC1: Given a ticket whose `replaces:` names a criterion of another ticket, when `deliver.py context <ID>` runs, then its "Related tickets" section lists that other ticket with its title and status, the way it lists a ticket named in `fixes:`, and the line names the replaced criterion.
- AC2: Given a ticket with no `replaces:`, when `deliver.py context <ID>` runs, then its output is the same as before this story.
- AC3: Given a replaced ticket that the ticket's body also names, when `deliver.py context <ID>` runs, then that ticket is listed once.

## Notes

- Implements DEC-DLV-04, option (a), decided 2026-12-01 by Ianick Noejovich. `cmd_context` adds the tickets named in `fixes:` to the related tickets but not those named in `replaces:`; US-DLV-41 did not close that gap because none of its criteria asks for it.
- Candidate, not decided: the exact text of the line that names the replaced criterion is left to refinement.
- Draft: written when DEC-DLV-04 was decided; its criteria and owner wait for `/define refine`.

## Open questions

- None.
