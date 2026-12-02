# Delivery record: docs/dec-dlv-05-gate-merge-sha-newline

- Branch: `docs/dec-dlv-05-gate-merge-sha-newline`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Decides DEC-DLV-05: the gate merge sha check stays as it is (option (c)); the DEC gets its `## Outcome`, is `done`, and is owned by Ianick Noejovich.

## Plan

No ticket, so no criterion rows. One decision round of `playbooks/define.md`, in the decision format with a For and an Against line per option; the owner first could not decide, then chose to leave the gate as it is after the agent explained that the effect is a confusing message in a rare hand-typed case.

- `backlog/DLV-delivery/DEC-DLV-05-gate-merge-sha-with-a-trailing-newline.md`: `## Outcome`, `status: done`, owner.
- `backlog/DLV-delivery/epic.md`: the Open line drops DEC-DLV-05.
- `docs/decision-log.md`: one entry, "DEC-DLV-05 leaves the gate merge sha check as it is".
- No requirement, story, or code changes.

Constrained by: `playbooks/define.md` (Applying a decision), `backlog/README.md`.

## Gaps found

- None

## Decisions

- DEC-DLV-05 decided: leave the gate as it is. Log: DEC-DLV-05 leaves the gate merge sha check as it is

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`).

## Checks

- `python3 scripts/backlog_check.py`: 0 errors.
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
