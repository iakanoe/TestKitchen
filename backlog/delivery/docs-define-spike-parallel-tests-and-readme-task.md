# Delivery record: docs/define-spike-parallel-tests-and-readme-task

- Branch: `docs/define-spike-parallel-tests-and-readme-task`
- Ticket: None
- Change request: #95

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: files two drafts, SPK-DLV-08 (run the test suite in parallel) and TASK-INST-04 (show how Test Kitchen works at a glance in the README).

## Plan

No ticket, so no criterion rows. A `change` under `/define`: both ideas came from the owner in conversation, the exact draft text was shown at a checkpoint and approved, and the owner chose the epics (EP-DLV for the spike, EP-INST for the task).

Changes: `backlog/DLV-delivery/SPK-DLV-08-…md` (new, draft, `owner: TBD`), `backlog/INST-install/TASK-INST-04-…md` (new, draft, `owner: TBD`, one proposal criterion, one open question), `backlog/DLV-delivery/epic.md` (SPK-DLV-08 added to `## Open`), and one decision-log entry. No requirement, ADR, or existing ticket changes.

Why a spike and not a task for the test speed: whether the suite passes in parallel, and by how much it speeds up, is not known; a task written now would carry criteria that assume the answer. The spike records what was already measured on 2026-12-23 (622 tests in 185 seconds serially, slowest test 16 seconds, no few tests dominating) and what is not verified (that the tests share no fixed path, port, or environment variable; the runner's core count).

Constrained by: `backlog/README.md` (spike and task bodies, "Open questions"), `playbooks/define.md` ("Checkpoints": stories and tasks are proposed and written on a yes). No ADR applies, and no open DEC asks these questions.

## Gaps found

- SPK-DLV-08 is an open spike and `draft`: refine settles its owner and runs through `/deliver` ("Spikes").
- TASK-INST-04 is `draft`, and its one criterion and its open question (what the README should show, and for which reader) are settled at `/define refine`.

## Decisions

- Two drafts are filed and nothing else: a spike for parallel tests in EP-DLV, and a draft task for the README diagram in EP-INST; neither is `ready`. Not decided: dropping the duplicate Python job and skipping the full suite on description edits (named in the spike's follow-ups). Log: A spike for parallel tests and a draft task for the README

## Platform changes

- None

## Test changes

None

## Review report

No ticket review was run: both tickets are `draft`, and the text was shown to the owner at a checkpoint before it was written.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (622 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
