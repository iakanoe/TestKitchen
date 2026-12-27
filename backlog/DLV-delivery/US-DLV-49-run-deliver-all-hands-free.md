---
id: US-DLV-49
type: story
title: Run deliver all hands-free
epic: EP-DLV
source_reqs: [DLV-R81, DLV-R83, DLV-R84]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a person who wants the ready backlog delivered while away, I want `/deliver all hands-free` to deliver every ready ticket and leave what needs me for later, so that I come back to a project with no ready tickets and a list of what waits.

## Acceptance criteria

- AC1: Given `/deliver all hands-free` and a ready ticket whose helper returns `RESULT: question`, when the main context reads it, then it asks no one and takes the next ticket from `deliver.py next`.
- AC2: Given the same run and nothing ready, when `next` prints `NEXT none`, then the run decides, refines and marks nothing, runs no hand-off to define, prints `deliver.py status`, the `DECIDE` and `REFINE` lines, the parked tickets and the `RELEASE` line when `next` printed one, and never starts `/release`.
- AC3: Given `/deliver all` run headless without `hands-free` and a helper that returns a question, when the main context reads it, then it prints what the helper returned and stops, as DLV-R31 says.
- AC4: Given `host: manual`, when `/deliver all hands-free` starts, then it refuses before taking a ticket and says a park needs a change request to hold its comment.
- AC5: Given a failed CI run or broken behavior on the default branch after a merge, a checkout with uncommitted changes or on an unmerged branch (at the start or between tickets), a failing `next`, or `next` naming the ticket just delivered again, when it happens, then the run ends with a report of that stop; any other stop of one ticket does not end it.
- AC6: Given a ticket to deliver, when the main context starts its helper, then the helper's request is "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`."

## Notes

- Defined 2026-12-26 with Ianick Noejovich (decision log, "The hands-free deliver mode is defined"). The park itself is US-DLV-50; the texts that describe the mode are TASK-DLV-14.
- The criteria describe playbook and skill behavior, so the final review verifies them by reading, unless a refinement finds a test that can prove a clause.
- The `kitchen` command (DEC-INST-06) is a separate change; this mode is `/deliver` with an argument.

## Open questions

- Who owns this ticket, and is it `ready`? It is a draft until a person confirms the criteria at refinement.
