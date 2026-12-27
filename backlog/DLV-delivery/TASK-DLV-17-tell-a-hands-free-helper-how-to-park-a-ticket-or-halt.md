---
id: TASK-DLV-17
type: task
title: Tell a hands-free helper how to park a ticket or halt
epic: EP-DLV
source_reqs: [DLV-R85, DLV-R95, DLV-R93]
blocked_by: [TASK-DLV-15]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-27
---

Add to the "Hands-free" section of `template/playbooks/deliver.md` what a helper started by the hands-free request does at a stop: park its ticket or halt the run, and what a person does to free a parked ticket. The main context's half is TASK-DLV-15, which this task follows because both edit the same file.

## Acceptance criteria

- AC1: The "Hands-free" section tells a helper started by the hands-free request how to park a stop on its own ticket's work before the merge, other than the stops of AC2, and says that this park replaces steps 1 and 2 of "A helper's stop" for that helper (a stop before the freeze commit then commits the test files too), and that the final message of the bullet that returns to the default branch takes the place of step 3's return of the question:
  - claim the ticket first when the stop is before step 5 (create the branch from the up-to-date default branch when the stop came before step 1 created it; set `status: in-progress`, the commit `chore: start <ID>`, a push, a draft change request whose description is the `pr-body` skeleton with the plan so far); a claim that stopped half-way is finished, not repeated;
  - commit everything uncommitted that git does not ignore as `wip: <ID> parked`, making no commit when nothing changed, and push the branch;
  - add a comment to the change request, which stays as it is (a draft until step 11 marks it ready). The comment's text begins with `PARKED: <one-line reason>` as its first line and holds, from line 2, the full question (a decision brief in the DEC format when the stop is a choice) or what stopped it;
  - return to the default branch with `git switch <default>` then `git pull --ff-only <remote> <default>` (a failure of either is a halt, AC2), then end its final message with the ticket ID and the `PARKED:` line and, as the last line, `RESULT: question`;
  - change no file on the default branch.
- AC2: The section tells that helper to end with `RESULT: halt`, with the ticket ID and what stopped it in the message above that line, and to leave the checkout where it is: at step 1 on a checkout with uncommitted changes or on a branch whose work isn't merged (committing nothing), or when its `git pull --ff-only` fails; at any stop after the merge (a failed CI run or deploy, broken behavior, a step the guard handed back, or anything else); or when it cannot complete a park (for example the push is refused, the host cannot be reached, the comment cannot be written, the commit is rejected, or the return to the default branch fails). Every other stop at step 1 parks.
- AC3: The section tells a person how to free a parked ticket (answer what it holds: a decision through `/define`, a clarified ticket, or a gap; close its change request; delete its pushed branch, and its local copy if there is one; after which `next` names the ticket again and a delivery starts it over) and says that no agent continues a parked ticket.
- AC4: The root `playbooks/deliver.md` equals the template and `kitchen.lock` is current, after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Split from TASK-DLV-15 at the second review of 2026-12-27, which would otherwise have had seven live criteria against a `split_threshold` of 6 (decision log, "The hands-free drafts are reviewed again"; the third review is "The hands-free drafts are reviewed a third time"). An untestable task: the final review verifies each criterion by reading the file. The text cites no ticket or requirement ID of this repository. AC1 is checked clause by clause.
- By the owner's reading of 2026-12-27, TASK-DLV-06 AC1, AC3, AC4, AC5 and AC7, TASK-DLV-03 AC1, AC3 and AC5, US-DLV-23 AC3 and AC4, and US-DLV-37 AC4 describe `/deliver all` without `hands-free`; none is crossed out and no `replaces:` is listed (see TASK-DLV-15).
- A park commits test files as `wip` even before the freeze, which differs on purpose from a plain helper's stop. The branch is never merged as it stands: it has no passed final review, and for a story or a task with tagged tests `gate pr` also refuses it without a freeze commit.
- The comment commands, `gh pr comment` and `glab mr note`, are already in the playbook's "Host commands". The GitLab command takes a `--message`; that a multi-line message survives is not verified (SPK-HOST-02 checks it).
- The root copy changes only through `init.py update`, never by hand.
- From the final review of TASK-DLV-15 (two suggestions, 2026-12-27): when adding the park and halt rules, say where the "Hands-free" section says a stop parks the ticket that some stops end the run instead, and make "prints no `deliver.py status`" cover a failed check or pull before `next` too.

## Open questions

- None. The owner is named in the front matter.
