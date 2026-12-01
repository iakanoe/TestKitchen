# Delivery record: docs/define-refine-dlv-03

- Branch: `docs/define-refine-dlv-03`
- Ticket: None
- Change request: #48

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: refines TASK-DLV-03 (deliver each ticket of /deliver all in a fresh context), splits its playbook half into the new TASK-DLV-06, adds DLV-R66 to DLV-R70 and supersedes DLV-R55 and DLV-R66, and marks both tasks `ready`.

## Plan

No ticket, so no criterion rows. Run through `/define refine`, with the owner settling every point over six rounds of ticket-mode reviews.

- TASK-DLV-03's open questions (the fourth review's six points, held since 2026-11-26): the guard's asks from a subagent are decided and built, so `blocked_by` no longer names US-GRD-17; the task is split in two, TASK-DLV-06 (the playbook, which every agent follows) and TASK-DLV-03 (the Claude Code skill and agent file, waiting on it).
- `docs/requirements/DLV-delivery.md`: DLV-R66 (superseded the same day), DLV-R67 (the switch to the default branch at "ready to merge"), DLV-R68 (the `RESULT:` line and the main context's use of `deliver.py next`), DLV-R69 (what the `ticket-deliverer` agent file holds), DLV-R70 (supersedes DLV-R55 and DLV-R66: a helper that cannot be resumed stops `/deliver all`; a stop for the person is returned and asked; an agent is a helper only when its request says so; qualified so a stop before the freeze commit leaves test files uncommitted).
- US-DLV-32/AC5 is contradicted by the switch at "ready to merge" and is listed under TASK-DLV-06's `replaces:` (crossed out when that task ships); TASK-DLV-06's AC5 restates the ground rule with the one exception.
- The first design (a replacement helper that continues a stopped ticket) was dropped after the third review: continuing another helper's half-done ticket needed several more rules (plan and reports stored nowhere before step 11, no commits for steps 8 to 14, skipped-step markers, half-written code).

TASK-DLV-06 and TASK-DLV-03 are `ready` with `refined: 2026-12-01`, owner Ianick Noejovich; TASK-DLV-03 is blocked by TASK-DLV-06.

Constrained by: `playbooks/define.md` (refine, change), `backlog/README.md`.

## Gaps found

- None

## Decisions

- Split, requirements, replacement dropped, helper marker, `RESULT:` line, hand-back, and how every review finding was settled. Log: How TASK-DLV-03 was refined and split
- The two tasks are ready. Log: TASK-DLV-03 and TASK-DLV-06 are ready

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`). The two tasks had twelve ticket-mode reviews in all (six rounds each), each settled with the owner; the last round had no CRITICAL finding for either, and its findings and outcomes are in the decision-log entry "How TASK-DLV-03 was refined and split". The last edits (the sixth-round settlements) were not re-reviewed, as the refine pass rule allows (no CRITICAL left, every WARNING settled).

## Checks

- `python3 scripts/backlog_check.py`: 0 errors (6 epics, 152 stories, 22 tasks, 26 decisions, 5 spikes).
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
