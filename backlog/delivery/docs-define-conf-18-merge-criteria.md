# Delivery record: docs/define-conf-18-merge-criteria

- Branch: `docs/define-conf-18-merge-criteria`
- Ticket: None
- Change request: #74

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the merge of US-CONF-18's AC1 and AC3 into AC4, and the CONF-R20 wording that goes with it

## Plan

Found at the plan review of US-CONF-18's delivery: AC1 (a given `host` is used, whatever `origin` is) is already true of the loader, so no test of it can fail first, and `deliver.py gate red` refuses a criterion whose tests all pass. The person chose, from three options (keep AC1 with a structural test, remove AC1, or merge), to merge AC1 and AC3 (the configuration holds no setting that says the host was detected) into one new AC4. The same change request:

- crosses AC1 and AC3 out as placeholders (`removed 2026-12-04, merged into AC4`) and adds AC4 at the end; AC2 is unchanged;
- adds Notes to US-CONF-18: why AC4 merges the two, that `host: ""` falls under US-CONF-05/AC2, and the places still describing detection, now with `epic.md`;
- removes "host detection" from CONF-R20's list of users of the shared git helper, which the person approved and the decision log had announced for this delivery;
- changes two Notes of the done ticket US-INST-29 that pointed at `US-CONF-18/AC1` to point at `US-CONF-18/AC4`, because `backlog_check.py` refuses a reference to a criterion that is no longer live. No criterion of the done ticket changes.

No code or tests change. The delivery of US-CONF-18 follows in its own change request.

## Gaps found

- None

## Decisions

- US-CONF-18's AC1 and AC3 merged into AC4, and CONF-R20 reworded. Log: Merge US-CONF-18's AC1 and AC3 into AC4

## Platform changes

- None

## Test changes

None

## Review report

Ticket review of US-CONF-18 after the change: CRITICAL: 0, WARNING: 2, SUGGESTION: 3.

- WARNING, `epic.md` still names "host detection" and is not in the Note that lists the stale places: added to the Note; the delivery rewords it.
- WARNING, the Note said the `host: ""` error "does not say `host` is required", which no criterion fixes: the negative claim is dropped; the Note says US-CONF-05/AC2 applies to it.
- SUGGESTION, editing two Notes of a done ticket conflicts with the README rule that allows only crossing out replaced criteria: kept, because the check refuses the dangling reference; recorded in the decision log. The README has no exception for it; noted here.
- SUGGESTION, AC4 bundles two checks: the Notes explain why, and the delivery tests each half and both the field and the `--config` line.
- SUGGESTION, the ticket changes CONF-R20, which `source_reqs` does not list: the change is logged, and the person approved the wording.

Final reviewer's closing line, quoted exactly:

CRITICAL: 0, WARNING: 2, SUGGESTION: 3

## Checks

`python3 scripts/backlog_check.py`: exit 0, no errors; its warnings are the decided DECs to revisit that were there before. No code or tests changed.
