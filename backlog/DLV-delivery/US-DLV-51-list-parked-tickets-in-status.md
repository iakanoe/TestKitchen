---
id: US-DLV-51
type: story
title: List parked tickets in status
epic: EP-DLV
source_reqs: [DLV-R86]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a person back from a hands-free run, I want `deliver.py status` to list the parked tickets with their reason, so that I know what to answer first.

## Acceptance criteria

- AC1: Given a ticket whose branch has an open draft change request with a comment whose first line is `PARKED:`, when `deliver.py status` runs, then it prints a `PARKED` list with the ticket's ID, its branch, and the first line after `PARKED:` of the latest such comment.
- AC2: Given no such ticket, when `deliver.py status` runs, then it prints `PARKED 0`.
- AC3: Given a host that cannot be read, when `deliver.py status` runs, then it prints a NOTE saying so and does not fail.

## Notes

- Defined 2026-12-26 (decision log, "The hands-free deliver mode is defined"). Without this, a parked ticket shows on the default branch as `ready` and `next` prints only `WAIT … is taken`, with no reason.

## Open questions

- `hosts.py` reads no change-request comments today (checked 2026-12-26). Does a host-adapter story in EP-HOST come first, with this story blocked by it? Decided at refinement.
- Who owns this ticket?
