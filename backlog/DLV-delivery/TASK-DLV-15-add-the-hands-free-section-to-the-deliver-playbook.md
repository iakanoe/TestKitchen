---
id: TASK-DLV-15
type: task
title: Add the hands-free section to the deliver playbook
epic: EP-DLV
source_reqs: [DLV-R81, DLV-R82, DLV-R83, DLV-R84, DLV-R85, DLV-R88, DLV-R89]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

Change `template/playbooks/deliver.md` so that a person who is away can run `/deliver all hands-free`: a stop that needs the person parks the ticket and the run goes on. The skill and agent half is TASK-DLV-16; the guides are TASK-DLV-14.

## Acceptance criteria

- AC1: `template/playbooks/deliver.md` has a "Hands-free" section, under "Under `/deliver all`", that gives the helper's request "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`." and says that only an agent started by it parks (any other agent stops, asks, and waits as before). It states that the mode never decides, refines, marks a ticket ready, or runs the hand-off to define; that when nothing is ready it prints `deliver.py status`, the `DECIDE` and `REFINE` lines, the tickets this run parked (from the helpers' returns) and the `RELEASE` line when `next` printed one, and never starts `/release`; that `hands-free` follows `all` only and being headless alone does not start it; that it refuses to start on `host: manual` and under `autonomy: supervised`, saying why; and that a step the guard hands back is parked and the sandbox opt-in is not required.
- AC2: The section tells the main context what to do after each result line: after `RESULT: finished` or `RESULT: ready to merge`, take the next ticket from `deliver.py next`; after `RESULT: question`, ask no one and take the next ticket; after `RESULT: halt`, a missing or other line, or a helper that cannot be started, end the run with a report of what the helper returned. It also tells the main context to check, before each helper, that the checkout is clean on the up-to-date default branch and to end the run when it is not, and to end the run when `next` fails or names the ticket just delivered again.
- AC3: The section tells a helper started by that request how to park a stop on its own ticket's work before the merge: claim the ticket first when the stop is before step 5 (the commit `chore: start <ID>`, a push, a draft change request whose description is the `pr-body` skeleton with the plan so far); commit everything uncommitted, untracked files included, as `wip: <ID> parked` and push the branch; add a comment to the draft change request whose first line is `PARKED: <one-line reason>` and, from line 2, the full question (a decision brief in the DEC format when the stop is a choice) or what stopped it; leave the change request a draft; end with `RESULT: question`; and return to the up-to-date default branch. No file on the default branch changes.
- AC4: The section tells that helper to end with `RESULT: halt` and commit nothing when it stops at step 1 on a checkout with uncommitted changes or on a branch whose work isn't merged, or after the merge on a failed CI run or broken behavior on the default branch.
- AC5: The section tells a person how to free a parked ticket (answer what it holds through `/define`, close its draft change request, delete its branch, after which `next` names the ticket again and a delivery starts it over) and says that no agent continues a parked ticket.
- AC6: The root `playbooks/deliver.md` equals the template after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-26 and restructured 2026-12-27 (decision log, "The hands-free deliver mode is defined" and "The hands-free drafts are restructured"). An untestable task: the final review verifies each criterion by reading the file (decision log, "Review-only work stays in untestable tasks"). The text cites no ticket or requirement ID of this repository, since the playbook is installed into other projects.
- By the owner's reading of 2026-12-27, TASK-DLV-06 AC1, AC3, AC4, AC5 and AC7, TASK-DLV-03 AC1, AC3 and AC5, US-DLV-23 AC3 and AC4, and US-DLV-37 AC4 describe `/deliver all` without `hands-free`; none is crossed out and no `replaces:` is listed. The section must say plainly that it applies where it differs from the rest of "Under `/deliver all`".
- A park commits test files as `wip` even before the freeze, which differs on purpose from a plain helper's stop (DLV-R70). The branch is never merged as it stands, and `gate pr` refuses it without a freeze commit.
- The root copy changes only through `init.py update`, never by hand.

## Open questions

- Who owns this ticket? A person sets the owner when the ticket is confirmed.
