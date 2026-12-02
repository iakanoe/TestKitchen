---
id: US-DLV-45
type: story
title: List replaced tickets in the context
epic: EP-DLV
source_reqs: [DLV-R71]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-01
---

As an agent delivering a ticket that replaces criteria of done tickets, I want `deliver.py context <ID>` to list each ticket named in `replaces:` among the related tickets, so that I see at step 1 which done tickets I will edit at step 10, as I already see the tickets named in `fixes:`.

## Acceptance criteria

- AC1: Given a ticket whose `replaces:` names a criterion `<T>/AC<n>` of another ticket, when `deliver.py context <ID>` runs, then its "Related tickets" section has the line `- <T> (<title>): <status>; replaces AC<n>`.
- AC2: Given a `replaces:` that names several criteria of one ticket (`<T>/AC2` and `<T>/AC4`), when `deliver.py context <ID>` runs, then `<T>` is listed once, as `- <T> (<title>): <status>; replaces AC2, AC4`, with the criteria in ascending number order (`AC2` before `AC10`) and each once, whatever the order or repetition in `replaces:`.
- AC3: Given a replaced ticket that the body, `blocked_by`, or `fixes` also names, when `deliver.py context <ID>` runs, then it is listed once, with the `; replaces AC<n>` suffix.
- AC4: Given a `replaces:` that names a ticket that does not exist, when `deliver.py context <ID>` runs, then the section has the line `- <T>: does not exist; replaces AC<n>`.
- AC5: Given a `replaces:` that names a criterion the replaced ticket does not have (`<T>/AC9`), when `deliver.py context <ID>` runs, then the line still names it, as `- <T> (<title>): <status>; replaces AC9`.

## Notes

- Implements DEC-DLV-04, option (a), decided 2026-12-01 by Ianick Noejovich, through requirement DLV-R71; the line format (one line per ticket, the replaced criteria after the status) was chosen by Ianick Noejovich on 2026-12-01 and is recorded in the decision log, "How the three follow-up tickets were refined". `cmd_context` adds the tickets named in `fixes:` to the related tickets but not those named in `replaces:`; US-DLV-41 did not close that gap because none of its criteria asks for it.
- Related, compatible: US-DLV-03/AC5 (done, adopted) lists the tickets named in the body, in `blocked_by`, or in `fixes` with their title and status; it still holds, since it does not mention `replaces:` and the replaced tickets are listed in addition (DLV-R05 is unchanged and DLV-R71 adds to it).
- A ticket with no `replaces:` has the same output as before; the existing tests for US-DLV-03/AC5 guard that, so no criterion restates it. A malformed `replaces:` entry is skipped, as a malformed `fixes:` entry is, and `backlog_check.py` already rejects it; this holds on today's code, so no test can fail first and it has no criterion (decided by the agent, logged). Tickets are listed in the existing order (`ticket_sort_key`).

## Open questions

- None.
