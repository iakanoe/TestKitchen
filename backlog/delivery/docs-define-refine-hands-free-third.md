# Delivery record: docs/define-refine-hands-free-third

- Branch: `docs/define-refine-hands-free-third`
- Ticket: None
- Change request: #117 https://github.com/iakanoe/TestKitchen/pull/117

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Reworks the hands-free drafts after two more rounds of ticket reviews and makes them ready: a malformed GitHub listing is a HostError, a stop before the branch exists parks, a halt names the ticket and leaves the checkout, the check and pull come before `next`, and the guides' requirement carries the verified list (DLV-R92, DLV-R93, DLV-R94, DLV-R95, HOST-R32).

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define refine` on 2026-12-27 in a third and a fourth round (each: three decisions and a table of five or three, then a checkpoint that showed every text before it was written):

- `docs/requirements/HOST-hosts.md`: HOST-R31 superseded by HOST-R32 (output that is not in the stated shape, or not one JSON document, raises a HostError naming the command).
- `docs/requirements/DLV-delivery.md`: DLV-R83 superseded by DLV-R92 (an agent that cannot start a fresh context counts as a helper that cannot be started); DLV-R90 superseded by DLV-R93 (a stop before the branch exists creates it and parks); DLV-R87 superseded by DLV-R94 (the guides carry the verified list, its conditions and the plain statement of a passed call; host branch protection is stated as the project's own position); DLV-R88 superseded by DLV-R95 (a halt names the ticket and what stopped it and leaves the checkout; a failed pull at step 1 and a handed-back step after the merge halt; the check and pull come before each `next`); DLV-R81 edited (three citations).
- `backlog/DLV-delivery/` and `backlog/HOST-hosts/`: TASK-DLV-14, TASK-DLV-15, TASK-DLV-16, TASK-DLV-17, US-DLV-51, US-HOST-16, SPK-DLV-09, SPK-DLV-10, SPK-HOST-02, SPK-HOST-03 reworded after ten reviews, then reviewed again (TASK-DLV-14 a third time); owner `Ianick Noejovich`, `status: ready`, `refined: 2026-12-27`.
- `docs/decision-log.md`: the entry "The hands-free drafts are reviewed a third time", with a "Fourth round, the same day" part.

Contradicting a done criterion: the same 11 live criteria of TASK-DLV-06, TASK-DLV-03, US-DLV-23 and US-DLV-37 that the earlier entries list, read by the owner as describing `/deliver all` without `hands-free`, with no `replaces:`. This change adds none and every ticket's notes name that reading. No ADR applies. The wording of the requirements and tickets is the agent's, confirmed by the owner with a yes to the exact text, except one bullet ("Other endings" in SPK-DLV-09), which the log says was added without being shown first.

## Gaps found

- TASK-DLV-15 and US-HOST-16 have no blockers and are now eligible for `deliver.py next`; delivering TASK-DLV-15 alone leaves a playbook section with no park rules until TASK-DLV-17 follows.
- SPK-DLV-09, SPK-DLV-10, SPK-HOST-02 and SPK-HOST-03 are `human` spikes: they need a person's terminal, a container or VM, a GitLab account or a GitHub account with a throwaway repository. SPK-HOST-02 also waits for SPK-HOST-01.
- The GitLab calls for listing merge requests with their notes, and how many comments `gh` returns for a long thread, remain unchecked (SPK-HOST-02, SPK-HOST-03).

## Decisions

- A malformed entry in the GitHub listing raises a HostError, so `status` shows a NOTE and a parked ticket never drops out silently. Log: The hands-free drafts are reviewed a third time
- A stop before the helper's branch exists parks the ticket: the branch is created, claimed and commented. Log: The hands-free drafts are reviewed a third time
- All ten drafts were reviewed again after the fixes. Log: The hands-free drafts are reviewed a third time
- DLV-R87 is superseded by DLV-R94 and DLV-R88 by DLV-R95 (the guides' verified list; a halt's content and checkout). Log: The hands-free drafts are reviewed a third time
- The main context checks the checkout and pulls before each `deliver.py next`, not after. Log: The hands-free drafts are reviewed a third time
- All ten drafts are owned by Ianick Noejovich and are ready and refined. Log: The hands-free drafts are reviewed a third time

## Platform changes

- None

## Test changes

None

## Review report

Twenty-one ticket-mode reviews ran in fresh contexts since the previous change request: ten on the drafts as that change request left them (CRITICAL 2, WARNING 40, SUGGESTION 31), ten again after the fixes (CRITICAL 2, WARNING 28, SUGGESTION 33), and one more on TASK-DLV-14 after its two CRITICALs were fixed (CRITICAL 0, WARNING 3, SUGGESTION 2). The other nine tickets were not reviewed after the last fixes: their WARNINGs were settled by the owner's decisions and the table of five. No code or test file changed, so there is no diff review.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--strict` lists no uncovered requirement; `--refine` prints nothing for the ten tickets.
- `python3 scripts/deliver.py check`: PASS (660 passed), run on the working tree of commit 7764191.
- By hand: read in full before writing: the ten tickets, `template/playbooks/deliver.md` steps 1 to 5, "A helper" and "A helper's stop", the DLV requirement lines R81 to R93, HOST-R30 to HOST-R31, `template/CONTRIBUTING.md` line 27 and `guide/agents.md` line 34 (the facts behind the two CRITICALs), and the guard's `finish()` (lines 196 to 213). `glab` is not installed, so the GitLab calls are unchecked.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
