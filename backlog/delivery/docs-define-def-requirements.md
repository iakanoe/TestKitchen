# Delivery record: docs/define-def-requirements

- Branch: `docs/define-def-requirements`
- Ticket: None
- Change request: #71

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the sweep of the DEF requirements: 34 confirmed as written, none held

## Plan

Close the definition gaps that `backlog_check.py --gaps` listed for the definition epic: 34 requirements still marked `(observed in code)` since `/define adopt` wrote them on 2026-11-25. The person confirmed each batch at its own checkpoint, in seven rounds, after each requirement was explained in plain words: DEF-R01, R02, R04, R05, R06; R07, R08, R10, R11, R12; R13, R14, R15, R16; R19, R20, R21, R22, R23; R24, R25, R26, R27, R28; R29, R30, R31, R32, R33; R34, R35, R36, R37, R38. Their `(observed in code)` markers are removed and their text is unchanged.

Some were spot-checked against the code before the person was asked: DEF-R05 against the script's field constants, DEF-R23 by running the modes (an unknown argument and a mode combination exit 2, `--self-test` passes, `--refine` exits 0), DEF-R24 to R27 by checking the skeleton files, guides, and skill exist, and DEF-R14 against the record (the `(review)` marker was reversed under DEC-DEF-05, DEF-R47 and R48 stay superseded, US-DEF-34 stays deferred). DEF-R29 to R38 were compared with the sections of `playbooks/define.md` they describe. The rest were confirmed from their text and `backlog/README.md`.

Seven decision-log entries record it. No ticket, criterion, or code changes.

## Gaps found

- None

## Decisions

- DEF-R01, R02, R04, R05, R06 confirmed as written. Log: DEF-R01 to R06 confirmed
- DEF-R07, R08, R10, R11, R12 confirmed as written. Log: DEF-R07 to R12 confirmed
- DEF-R13, R14, R15, R16 confirmed as written. Log: DEF-R13 to R16 confirmed
- DEF-R19, R20, R21, R22, R23 confirmed as written. Log: DEF-R19 to R23 confirmed
- DEF-R24, R25, R26, R27, R28 confirmed as written. Log: DEF-R24 to R28 confirmed
- DEF-R29, R30, R31, R32, R33 confirmed as written. Log: DEF-R29 to R33 confirmed
- DEF-R34, R35, R36, R37, R38 confirmed as written. Log: DEF-R34 to R38 confirmed

## Platform changes

- None

## Test changes

None

## Review report

No ticket review: no ticket was written or changed. The person confirmed each batch at a checkpoint that explained its text. No code or tests changed.

## Checks

`python3 scripts/backlog_check.py`: 0 errors, 19 warnings that were there before (decided DECs to revisit). `python3 scripts/backlog_check.py --gaps` lists no DEF requirement; what it still lists belongs to other epics (DEC-CONF-04, the open spikes, US-CONF-18, US-INST-29, and the held GitLab requirements).
