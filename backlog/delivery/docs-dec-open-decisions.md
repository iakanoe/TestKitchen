# Delivery record: docs/dec-open-decisions

- Branch: `docs/dec-open-decisions`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Decides DEC-DEF-06, DEC-DEF-07, DEC-DLV-04, DEC-GRD-06, and DEC-HOST-03: each gets its `## Outcome` (four `done`, DEC-HOST-03 `deferred`), the epic Open lines are updated, and three draft tickets are written for the options that need work (TASK-DEF-09, TASK-DEF-10, US-DLV-45).

## Plan

No ticket, so no criterion rows. Run through the decision rounds of `playbooks/define.md` ("Hand-off from deliver"), two rounds with the owner, each decision in the decision format with a For and an Against line per option.

- DEC-DEF-06 (a) and DEC-DEF-07 (a) each become a draft documentation task; DEC-DLV-04 (a) becomes a draft story; DEC-GRD-06 (a) changes nothing; DEC-HOST-03 (c) is deferred, with its interim behavior in the Outcome.
- DEC-GRD-06 and DEC-HOST-03 had `owner: TBD` and now name Ianick Noejovich.
- `docs/decision-log.md`: one entry, "How the five open decisions were decided".

Constrained by: `playbooks/define.md` (Applying a decision), `backlog/README.md` (DEC format).

## Gaps found

- TASK-DEF-09, TASK-DEF-10, and US-DLV-45 hold the follow-up work (new drafts, owner TBD, no ticket-mode review yet).

## Decisions

- The five open DECs decided or deferred. Log: How the five open decisions were decided

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`). The three new tickets are drafts and have not had a ticket-mode review; `/define refine` gives them one.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors; `--gaps` lists no DEC.
- `python3 scripts/deliver.py next` still names SPK-DLV-03.
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
