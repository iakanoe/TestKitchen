# Delivery record: docs/define-refine-spikes

- Branch: `docs/define-refine-spikes`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: refines SPK-DLV-01, SPK-DLV-03, SPK-DLV-04, SPK-GRD-01, and SPK-HOST-01 (Done when and Context rewritten, owner Ianick Noejovich, `ready`, `refined: 2026-12-01`), sets SPK-DLV-04 and SPK-HOST-01 to `assignee_type: human`, and files the new draft spike SPK-DLV-05.

## Plan

No ticket, so no criterion rows. Run through `/define refine`, with the owner settling the open choices in three rounds of questions and three rounds of ticket-mode reviews.

- The five spikes had 12 critical findings over the first two review rounds (unclear measurements, unpinned commands, an unclear DEC trigger, states a run could not produce); each was settled by a decision of the owner or a wording fix the owner approved. The third round had no critical finding, and its warnings were settled by wording fixes.
- `backlog/DLV-delivery/epic.md`: the `## Open` line lists SPK-DLV-05.
- `docs/decision-log.md`: one entry, "How five spikes were refined".

Constrained by: `playbooks/define.md` (refine), `backlog/README.md`.

## Gaps found

- SPK-DLV-05 (new, draft) holds resuming a subagent by its ID and the guard's hand-back round trip, which TASK-DLV-03 left unverified by any run.

## Decisions

- Owners, scope, proof, measurements, one spike for HOST-01, and the five spikes made `ready`. Log: How five spikes were refined

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`). The five spikes had fifteen ticket-mode reviews in all (three rounds each); round 1 found 6 critical findings and round 2 found 6, all settled with the owner; round 3 found none, with 18 warnings, each settled by a wording fix in the ticket. The wording fixes after round 3 were not re-reviewed, as the refine pass rule allows (no CRITICAL left, every WARNING settled). Findings and outcomes are in the decision-log entry "How five spikes were refined".

## Checks

- `python3 scripts/backlog_check.py`: 0 errors.
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
