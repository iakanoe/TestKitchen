# Delivery record: docs/define-ready-us-grd-23

- Branch: `docs/define-ready-us-grd-23`
- Ticket: None
- Change request: #107 https://github.com/iakanoe/TestKitchen/pull/107

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Marks US-GRD-23 `ready` after the owner confirmed its criteria, the words and order of its denial messages, and its replacement of US-GRD-20/AC1 and AC2.

## Plan

No ticket is delivered, so no criterion rows. At `/define refine` on 2026-12-26 the owner answered three questions, option (a) of each: the message words and order of AC2 and AC4 stand as written; US-GRD-23 replaces US-GRD-20/AC1 and AC2; AC1 to AC6 stand as written and the story is `ready`. US-GRD-23 gets `status: ready` and `refined: 2026-12-26`, its preamble and notes say "confirmed" where they said "proposal", and one decision-log entry records it. No criterion text changes.

Contradicting a done criterion: US-GRD-20/AC1 and AC2, listed under `replaces:` and confirmed by the owner; its delivery crosses both out and repoints references.

Constrained by: GRD-R48, GRD-R42, GRD-R44, GRD-R39, CONF-R30, CONF-R06, CONF-R07, CONF-R33, CONF-R34, DEC-GRD-09. No ADR applies.

## Gaps found

- US-GRD-23: its last review round (0 critical, 4 warnings, 5 suggestions) was fixed but the fixes were not reviewed again; the delivery's plan review reads it afresh.
- TASK-DLV-11, TASK-DLV-12, TASK-DLV-10, US-INST-32, TASK-INST-05, TASK-INST-06, US-DLV-47: still `draft`, with criteria that are the agent's proposals, until the owner confirms them.

## Decisions

- US-GRD-23's message words, its replacement of US-GRD-20/AC1 and AC2, and its six criteria are confirmed. Log: US-GRD-23 is confirmed and ready

## Platform changes

- None

## Test changes

None

## Review report

No criterion text changed, so no review ran, and none is needed: no code or test file changed. The earlier rounds' tallies for US-GRD-23 are in the delivery records of the three earlier refinement change requests.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `deliver.py next` now names US-GRD-23.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
