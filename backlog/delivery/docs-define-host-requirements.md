# Delivery record: docs/define-host-requirements

- Branch: `docs/define-host-requirements`
- Ticket: None
- Change request: #70

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the sweep of the HOST requirements: 14 confirmed, 8 held for SPK-HOST-01, and DEC-CONF-04 (the name of the git remote) opened

## Plan

Close the definition gaps that `backlog_check.py --gaps` listed for the host adapters epic, in three rounds. The person confirmed 14 HOST requirements as written and their `(observed in code)` markers are removed: HOST-R01, R02, R03, R07, R08, R09, R15, R17, R18, R19, R20, R23, R24, and R25.

Eight stay marked `(observed in code)`: HOST-R05, R10, R11, R12, R13, R16, R21, and R22, the GitLab requirements. SPK-HOST-01 already holds them (its last "Done when" proposes them as confirmed or corrected after a real run on a GitLab project, and DEC-HOST-01's Outcome says so for HOST-R05); the `glab` commands and the GitLab CI template were checked against documentation and never run, and the tests prove the parsing, not the real output. The person chose to leave them for the spike.

While confirming HOST-R03 the person asked whether the git remote name could be a `kitchen.yml` setting instead of the fixed `origin`. It touches the guard, the delivery scripts, the installer, and the adapters (about 78 lines mention `origin` in six files), so it is filed as its own decision: DEC-CONF-04 (draft, owner Ianick Noejovich), options as proposals, nothing decided, and listed under EP-CONF's `## Open`.

Three decision-log entries record it. No ticket, criterion, or code changes.

## Gaps found

- HOST-R05, R10, R11, R12, R13, R16, R21, and R22 stay unconfirmed until SPK-HOST-01 (open, ready, owner Ianick Noejovich) runs against a real GitLab project.
- DEC-CONF-04 is open and holds the question whether the git remote name should be a `kitchen.yml` setting; no ticket waits for it, and `origin` stays the only name until it is decided.

## Decisions

- HOST-R01, R02, R03, R07, R08 confirmed as written; the eight GitLab requirements held for SPK-HOST-01; DEC-CONF-04 opened with its options as proposals. Log: HOST-R01 to R08 confirmed
- HOST-R09, R15, R17, R18, R19 confirmed as written. Log: HOST-R09 to R19 confirmed
- HOST-R20, R23, R24, R25 confirmed as written. Log: HOST-R20 to R25 confirmed

## Platform changes

- None

## Test changes

None

## Review report

No ticket review: no ticket was written or changed, and DEC-CONF-04 is a draft decision for the person. The person confirmed each requirement at a checkpoint that showed or explained its text, and approved DEC-CONF-04's text before it was written. No code or tests changed.

## Checks

`python3 scripts/backlog_check.py`: 0 errors, 19 warnings that were there before (decided DECs to revisit). `python3 scripts/backlog_check.py --gaps` lists the eight held HOST requirements and SPK-HOST-01.
