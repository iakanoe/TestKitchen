# Delivery record: docs/define-grd-requirements

- Branch: `docs/define-grd-requirements`
- Ticket: None
- Change request: #67

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the sweep of the GRD requirements: GRD-R01 to R13, R15, R17, R18, R19, R21, R23, R24, and R25 confirmed

## Plan

Close the 21 definition gaps that `backlog_check.py --gaps` listed for the merge guard: each GRD requirement still marked `(observed in code)` is confirmed by the person, in four rounds, and its marker removed. Four are reworded first, at the person's request, to name fewer lists and CLI strings; each is a wording edit that keeps the meaning, so none is superseded:

- GRD-R04 and GRD-R05 state the rule and point to the guard's fixed lists in `template/claude/hooks/guard.py` instead of copying them.
- GRD-R09 drops the literal GitHub and GitLab merge commands, since the guard takes the command from the host adapter's `merge_argv`.
- GRD-R15 is worded by effect instead of by `glab` option names.

GRD-R19 keeps its list of protected paths, because that list is the policy. The intro line of `docs/requirements/GRD-guard.md` no longer says requirements are unconfirmed. Four decision-log entries record the confirmations. No ticket, criterion, or code changes: US-GRD-01, US-GRD-02, US-GRD-04, and US-GRD-06 keep the exact details in their criteria.

## Gaps found

- None

## Decisions

- GRD-R01 to R05 confirmed, with R04 and R05 reworded to the rule. Log: GRD-R01 to R05 confirmed
- GRD-R06 to R10 confirmed, with R09 reworded to the adapter's command. Log: GRD-R06 to R10 confirmed
- GRD-R11 to R17 confirmed (R11, R12, R13, R15, R17), with R15 reworded by effect. Log: GRD-R11 to R17 confirmed
- GRD-R18 to R25 confirmed (R18, R19, R21, R23, R24, R25), R19 as written. Log: GRD-R18 to R25 confirmed

## Platform changes

- None

## Test changes

None

## Review report

No ticket review: no ticket was written or changed. The person confirmed each requirement at a checkpoint that showed its exact text. No code or tests changed.

## Checks

`python3 scripts/backlog_check.py`: 0 errors, 19 warnings that were there before (decided DECs to revisit). `python3 scripts/backlog_check.py --gaps` lists no GRD requirement.
