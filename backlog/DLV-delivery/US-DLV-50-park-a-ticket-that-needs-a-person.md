---
id: US-DLV-50
type: story
title: Park a ticket that needs a person
epic: EP-DLV
source_reqs: [DLV-R82, DLV-R85]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a person who is away, I want a ticket that needs me to be saved on its own branch with its question, so that nothing is lost and later tickets still deliver.

## Acceptance criteria

- AC1: Given a helper started by the hands-free request that stops after the claim, when it stops, then it commits everything uncommitted as `wip: <ID> parked`, pushes the branch, adds a comment to the draft change request whose first line is `PARKED:` followed by the question (a decision brief in the DEC format when the stop is a choice) or what stopped it, and ends with `RESULT: question`.
- AC2: Given the same helper stopping before step 5, when it stops, then it first claims the ticket as step 5 says (`status: in-progress`, the commit `chore: start <ID>`, the push, a draft change request whose description is the `pr-body` skeleton with the plan so far), then does what AC1 says.
- AC3: Given a parked ticket, when the next ticket starts, then the checkout is clean on the up-to-date default branch.
- AC4: Given a parked ticket, when the run ends, then no file on the default branch changed because of it and its change request is still a draft.
- AC5: Given the playbook's "Hands-free" section, when a person reads how to free a parked ticket, then it says to answer what the ticket holds, close its draft change request and delete its branch, after which `next` names it again, and that no agent continues a parked ticket.

## Notes

- Defined 2026-12-26 (decision log, "The hands-free deliver mode is defined"). Decision 1(a): the parked state lives on the ticket's branch and draft change request, nothing on the default branch.
- DLV-R70 says a stop before the freeze commit leaves test files uncommitted, since the freeze is one commit. A park departs from that on purpose, for the hands-free mode only: an uncommitted test file would make the next ticket's step 1 stop on an unclean checkout, which ends the run (DLV-R83). The branch is never merged as it stands, and `gate pr` refuses it without a freeze commit.
- A parked ticket is evidence for a person, not state for an agent to resume: on 2026-12-01 Ianick Noejovich dropped continuing a stopped ticket's branch (DLV-R66, superseded by DLV-R70; decision log, "How TASK-DLV-03 was refined and split").
- `deliver.py next` already skips a ticket whose branch is pushed or has a change request (`WAIT … is taken`), so no change to `next` is needed.
- The criteria describe helper behavior, so the final review verifies them by reading unless refinement finds a test that can prove a clause.

## Open questions

- Who owns this ticket, and is it `ready`? It is a draft until a person confirms the criteria at refinement.
