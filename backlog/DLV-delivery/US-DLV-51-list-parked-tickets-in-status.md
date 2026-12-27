---
id: US-DLV-51
type: story
title: List parked tickets in status
epic: EP-DLV
source_reqs: [DLV-R91]
blocked_by: [US-HOST-16]
owner: TBD
assignee_type: either
status: draft
---

As a person back from a hands-free run, I want `deliver.py status` to list the parked tickets with their reason, so that I know what to answer first.

## Acceptance criteria

A comment counts as a parked marker when its text begins with `PARKED:` at its very start (case-sensitive).

- AC1: Given a ticket whose branch has an open change request, draft or ready, with a marker, when `deliver.py status` runs, then between the OPEN DECISIONS AND SPIKES and GAPS sections it prints `PARKED <n>` and, for each such ticket in ID order, a line `  <ID> (branch `<branch>`): <reason>`, the reason being the rest of the first line of the latest marker after `PARKED:`, trimmed. When several open change requests are on the branch, the one with the highest number among those that carry a marker counts, and within it its latest marker.
- AC2: Given no such ticket, when `deliver.py status` runs, then it prints `PARKED 0` in the same position.
- AC3: Given a comment that does not begin with `PARKED:` (for example `parked:`, ` PARKED:` with a leading space, or `Note: PARKED:`), or an open change request with no comments, or one whose branch matches no ticket, when `deliver.py status` runs, then it is not listed.
- AC4: Given a marker with no text after `PARKED:` on its first line, when `deliver.py status` runs, then the ticket is listed with the reason `(no reason given)`.
- AC5: Given a host that cannot list change requests with their comments (GitLab for now, a missing CLI, a failing call), when `deliver.py status` runs, then it prints `NOTE parked tickets not read: <first line of the error>` in the same position, prints no `PARKED` line, and does not fail.
- AC6: Given the manual host, when `deliver.py status` runs, then it reads no change requests and prints no `PARKED` section and no NOTE.

## Notes

- Defined 2026-12-26 and refined by ticket reviews on 2026-12-27 (decision log, "The hands-free drafts are restructured" and "The hands-free drafts are reviewed again"). The comment's shape is fixed by DLV-R90; reading the open change requests and their comments is US-HOST-16, which lists only open ones, so a closed or merged request is never read here.
- Without this list a parked ticket is counted `ready` in the STATUS line (the READY list leaves it out, as `next` does) and `next` prints only `WAIT … is taken`, with no reason.
- Any commenter's marker counts; the list does not check who wrote it. A ticket's own status is not read: a ticket whose branch has an open change request with a marker is listed. `deliver.py status` reads the list once per run.
- The literals (`PARKED 0`, `(no reason given)`, the NOTE text) are this ticket's own wording, named in the decision log.
- On the manual host a ticket cannot be parked (DLV-R84), so nothing is read and nothing is printed, rather than a NOTE on every run. `status` chooses between the NOTE and silence by the configured host, since GitLab and the manual host both raise NotSupported.
- A delivery updates `template/AGENTS.md.tmpl` (its `deliver.py status` line), `CHANGELOG.md` and the root copies through `init.py update`.

## Open questions

- None. The comment's shape is DLV-R90 and the host reading is US-HOST-16.
