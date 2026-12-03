# Delivery record: docs/define-conf-requirements

- Branch: `docs/define-conf-requirements`
- Ticket: None
- Change request: #68

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the sweep of the CONF requirements: CONF-R02 to R25 confirmed, CONF-R09 superseded by CONF-R29 (DEC-CONF-03)

## Plan

Close the definition gaps that `backlog_check.py --gaps` listed for the configuration epic. Each CONF requirement still marked `(observed in code)` is confirmed by the person, in five rounds, and its marker removed: CONF-R02, R03, R04, R06, R07, R08, R10, R13 to R25, all as written (the question whether CONF-R13's test/code classification works for a product with "test" in class names was answered: files are classified by path globs, never by names inside them).

CONF-R09 (host detected from the `origin` URL by substring) was not confirmed. The person asked for a DEC, DEC-CONF-03, and then chose to remove detection from the configuration loader altogether, with an absent `host` an error and not the manual host. So:

- CONF-R09 is marked superseded by the new CONF-R29: `host` is required, one of `github`, `gitlab`, `manual`, and the loader never reads the `origin` remote.
- A new draft story, US-CONF-18, owned by Ianick Noejovich, lists US-CONF-05's AC1, AC3, AC4, and AC5 under `replaces:` (the person approved the contradiction); US-CONF-05, a done ticket, is not rewritten. Each criterion is crossed out when US-CONF-18 is delivered.
- DEC-CONF-03 is done, with its Outcome, and EP-CONF's `## Open` stays `- None.`.

Six decision-log entries record it. No code or tests change.

## Gaps found

- US-CONF-18 is a draft that still needs `refine` (a ticket review) before it is ready. Its Notes name what its delivery has to find: the projects in use and the tests and fixtures that write a `kitchen.yml` without `host`, and the `guide/configuration.md` row that still describes detection.
- INST-R08 and INST-R20 (the installer's own detection and the doctor's fallback) and CONF-R20's mention of host detection are not changed here; the first two are checked when the INST requirements are swept, the third is a wording edit once US-CONF-18 is delivered.

## Decisions

- CONF-R02, R03, R04, R06, R07 confirmed as written, with the list of known keys and the defaults kept in the text. Log: CONF-R02 to R07 confirmed
- CONF-R08, R10, R13, R14 confirmed; CONF-R09 held back and DEC-CONF-03 opened. Log: CONF-R08 to R14 confirmed
- CONF-R15 to R19 confirmed; the owner of US-CONF-18 is Ianick Noejovich. Log: CONF-R15 to R19 confirmed
- CONF-R20 to R24 confirmed. Log: CONF-R20 to R24 confirmed
- CONF-R25 confirmed; no CONF requirement is marked `(observed in code)` any more. Log: CONF-R25 confirmed
- DEC-CONF-03 decided: the host comes only from `kitchen.yml`, and an absent `host` is an error. Log: The host comes only from kitchen.yml

## Platform changes

- None

## Test changes

None

## Review report

No ticket review: US-CONF-18 is a draft and is reviewed when it is refined. The person confirmed each requirement at a checkpoint that showed its text, and approved the DEC, the new requirement, the new story, and the contradicted criteria before they were written. No code or tests changed.

## Checks

`python3 scripts/backlog_check.py`: 0 errors, 19 warnings that were there before (decided DECs to revisit). `python3 scripts/backlog_check.py --gaps` lists no CONF requirement and one CONF ticket: the draft story US-CONF-18.
