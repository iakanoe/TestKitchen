# Delivery record: docs/define-refine-test-debt

- Branch: `docs/define-refine-test-debt`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: defers the six "Pay test debt" tasks (TASK-CONF-03, TASK-DEF-01, TASK-DLV-01, TASK-GRD-01, TASK-HOST-01, TASK-INST-01) after a ticket-mode review of the first, and records in each task's Notes why and how to resume.

## Plan

No ticket, so no criterion rows. Run through `/define refine`, with the owner choosing among three options (defer all six, split each into small tasks, or keep six and rewrite them).

- The six tasks share one wording, so the ticket-mode review ran on TASK-CONF-03 only; its findings apply to the others (same criteria, same Notes, same missing map).
- Each of the six gets `status: deferred` and three Notes bullets (the deferral, the review findings, how to resume). No criterion or open question changes.
- `docs/decision-log.md`: one entry, "The six test-debt tasks are deferred".

Constrained by: `playbooks/define.md` (refine, "Does this need deciding now?"), `backlog/README.md`.

## Gaps found

- None

## Decisions

- Deferring the six test-debt tasks. Log: The six test-debt tasks are deferred

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`). One ticket-mode review of TASK-CONF-03 found 3 critical findings (its second criterion cannot be met because `--test-debt` lists the whole backlog's debt; the adopt notes that map criteria to tests do not exist; its two criteria measure different sets), 2 warnings (two criteria for 78 to 178 criteria; the task does not say it is untestable), and 1 suggestion (how to tag). The owner chose to defer all six instead of rewriting them; the findings are in each task's Notes and in the decision-log entry.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors.
- `python3 scripts/deliver.py next` now names SPK-DLV-03, and `--gaps` lists none of the six.
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
