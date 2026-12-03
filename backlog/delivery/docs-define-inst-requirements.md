# Delivery record: docs/define-inst-requirements

- Branch: `docs/define-inst-requirements`
- Ticket: None
- Change request: #69

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the sweep of the INST requirements: INST-R01 to R28 confirmed or superseded, INST-R38 and INST-R39 added, and a correction to the CONF host decision

## Plan

Close the definition gaps that `backlog_check.py --gaps` listed for the install epic. Each INST requirement still marked `(observed in code)` is confirmed by the person, in four rounds, and its marker removed: INST-R01, R02, R04, R05, R09 to R12, R14, R16, R18, R19, R21 to R24, R26, and R28 as written.

Three are reworded first, at the person's request, to keep copied lists out of the requirement text and in `init.py` and its tests; each is a wording edit that keeps the meaning, so none is superseded:

- INST-R06 (where the three answers are guessed from) states the rule instead of the stack, folder, and file-name lists.
- INST-R13 says the installed `kitchen.yml` holds the uncommented host line (INST-R38) and every other optional key commented out.
- INST-R15 (the CI toolchain step) states the rule instead of the npm and pip file rules.

A correction to the CONF sweep (#68): the entry "The host comes only from kitchen.yml" and DEC-CONF-03 said the installer writes `host:` at install. That was wrong: without `--host` it writes only a commented `# host:` line, so a default install would stop loading once CONF-R29 (an absent `host` is an error) is delivered. The person chose to fix the installer:

- INST-R08 is marked superseded by the new INST-R38: `kitchen.yml` always gets an uncommented `host:` line. The installer's substring detection is unchanged and confirmed through INST-R38.
- A new draft story, US-INST-29, owned by Ianick Noejovich, lists US-INST-06's AC2 under `replaces:` (the person approved the contradiction); US-INST-06, a done ticket, is not rewritten.
- US-CONF-18 is now `blocked_by` US-INST-29 and its Notes are corrected. DEC-CONF-03 gets one appended correction under its Outcome.
- A new INST-R39: `doctor` fails when `kitchen.yml` has no `host` key (a `host` left without a value already fails). US-INST-29 gets AC3 for it.

Six decision-log entries record it. No code or tests change.

## Gaps found

- US-INST-29 is a draft that still needs `refine` (a ticket review) before it is ready. Its Notes record what is not fixed: existing installs without a `host:` line.
- US-CONF-18 (draft) cannot finish before US-INST-29; its delivery still has to find the tests and fixtures that write a `kitchen.yml` without `host`, and update `guide/configuration.md`.
- INST-R20 (`update` falls back to the detected host when the lock has none) and INST-R25 (doctor's CI check) are not changed here; whether they should follow CONF-R29 is raised when US-INST-29 is refined.

## Decisions

- INST-R01, R02, R04, R05 confirmed as written; R06 reworded to the rule. Log: INST-R01 to R06 confirmed
- INST-R09 to R12 confirmed as written; R13 reworded to match INST-R38. Log: INST-R09 to R13 confirmed
- INST-R14, R16, R18, R19 confirmed as written; R15 reworded to the rule. Log: INST-R14 to R19 confirmed
- INST-R21, R22, R23, R24, R26, R28 confirmed as written; no INST requirement is marked `(observed in code)` any more. Log: INST-R21 to R28 confirmed
- The installer always writes an uncommented `host:` line (INST-R38, superseding INST-R08), correcting the host decision of #68. Log: The installer always writes host:
- `doctor` fails on a missing `host` (INST-R39). Log: Doctor fails on a missing host

## Platform changes

- None

## Test changes

None

## Review report

No ticket review: US-INST-29 is a draft and is reviewed when it is refined. The person confirmed each requirement at a checkpoint that showed its text, and approved INST-R38, INST-R39, the new story, the contradicted criterion, and the corrections before they were written. No code or tests changed.

## Checks

`python3 scripts/backlog_check.py`: 0 errors, 19 warnings that were there before (decided DECs to revisit). `python3 scripts/backlog_check.py --gaps` lists no INST requirement and one INST ticket: the draft story US-INST-29.
