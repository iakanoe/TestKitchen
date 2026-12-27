---
id: US-DLV-51
type: story
title: List parked tickets in status
epic: EP-DLV
source_reqs: [DLV-R86]
blocked_by: [US-HOST-16]
owner: TBD
assignee_type: either
status: draft
---

As a person back from a hands-free run, I want `deliver.py status` to list the parked tickets with their reason, so that I know what to answer first.

## Acceptance criteria

A comment counts as a parked marker when its text begins with `PARKED:` at its very start (case-sensitive).

- AC1: Given a ticket whose branch has an open draft change request with such a comment, when `deliver.py status` runs, then it prints `PARKED <n>` and, for each such ticket in ID order, a line `  <ID> (branch `<branch>`): <reason>`, the reason being the rest of the first line of the latest such comment after `PARKED:`, trimmed.
- AC2: Given no such ticket, when `deliver.py status` runs, then it prints `PARKED 0`.
- AC3: Given an open draft change request whose branch matches no ticket, or a change request that is no longer an open draft, when `deliver.py status` runs, then it is not listed.
- AC4: Given a marker with no text after `PARKED:` on its first line, when `deliver.py status` runs, then the ticket is listed with the reason `(no reason given)`.
- AC5: Given a host that cannot be read, or the manual host, when `deliver.py status` runs, then it prints `NOTE parked tickets not read: <first line of the error>`, prints no `PARKED` line, and does not fail.

## Notes

- Defined 2026-12-26 and refined by a ticket review on 2026-12-27 (decision log, "The hands-free drafts are restructured"). The comment's shape is fixed by DLV-R82; reading the drafts and their comments is US-HOST-16.
- Without this list a parked ticket shows on the default branch as `ready`, and `next` prints only `WAIT … is taken`, with no reason.
- Any commenter's marker counts; the list does not check who wrote it. `deliver.py status` reads the list once per run.

## Open questions

- None. The comment's shape is DLV-R82 and the host reading is US-HOST-16.
