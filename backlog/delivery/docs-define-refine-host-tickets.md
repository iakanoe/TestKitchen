# Delivery record: docs/define-refine-host-tickets

- Branch: `docs/define-refine-host-tickets`
- Ticket: None
- Change request: #72

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the refinement of US-INST-29 (write the host into kitchen.yml on every install) and US-CONF-18 (take the host only from kitchen.yml): both now `ready`

## Plan

Both tickets were drafts written after the 2026-12-03 decisions (INST-R38, INST-R39, CONF-R29). Each ran through `/define refine`: a fresh-context review in `ticket` mode, then each finding settled with the person, who answered every question and approved every criterion change before it was written. Both are `refined: 2026-12-04`, `status: ready`, owned by Ianick Noejovich.

US-INST-29:

- AC1 names the file the install writes (the `kitchen.yml.kitchen-new` copy when a `kitchen.yml` exists, US-INST-08/AC2) and says the comment is on the same line as `host:` and contains `detected from the origin remote` and the plan's reason (INST-R11). It was reworded in place because the ticket is a draft with no tests.
- AC2 is removed (`removed 2026-12-04, replaced by AC5`): a test for it passes before any change, because the loader still detects the host from `origin`.
- AC4 is new: with `--host`, the same-line comment contains `given with --host`.
- AC5 is new and replaces AC2: after an install, with `origin` changed to another host's, `--config` prints `host: '<host>'` with the installed host. `CONF-R29` is added to `source_reqs` for it.
- Notes added: how AC3 sits beside US-INST-18/AC2, installer and `doctor` tests to rework (one named), the detection edges, the files that still describe the host as optional or detected, the same-line choice, and how `doctor` treats a missing and an empty `host`.

US-CONF-18: criteria unchanged. Notes added: the empty `host: ""` reading (a value other than the three, so US-CONF-05/AC2 applies), what "setting" means in AC3, and the files and tests that still describe or assume detection.

One decision-log entry records it. No code or tests change.

## Gaps found

- None

## Decisions

- Refined US-INST-29 and US-CONF-18, with AC2 replaced by AC5, a new AC4, and the same-line comment chosen. Log: Refine US-INST-29 and US-CONF-18

## Platform changes

- None

## Test changes

None

## Review report

US-INST-29, first review: 1 CRITICAL, 3 WARNING, 1 SUGGESTION.

- CRITICAL, AC2 could not fail first and went beyond INST-R38 and INST-R39: the person chose to rewrite it; it became AC5 and AC2 a removed placeholder.
- WARNING, the `--host` comment had no criterion and "says why" was vague: AC4 added, AC1 names the reason.
- WARNING, install over an existing `kitchen.yml`: AC1 and AC4 name the `.kitchen-new` copy.
- WARNING, AC3 beside US-INST-18/AC2: a Note says so.
- SUGGESTION, tests to rework: a Note.

US-INST-29, second review: 1 CRITICAL, 2 WARNING, 3 SUGGESTION.

- CRITICAL, "followed by a comment" had two readings: the comment is on the same line, with named phrases (AC1, AC4).
- WARNING, AC5 may overlap US-CONF-18/AC1: kept as the install-to-loader hand-off, and the output form `host: '<host>'` is named; the Notes say so.
- WARNING, files describing the host as optional or detected: listed in the Notes.
- SUGGESTIONs, the named test, the detection edges, and `AC4` for the `.kitchen-new` copy: Notes and AC4.

US-INST-29, third review: 0 CRITICAL, 2 WARNING, 4 SUGGESTION.

- WARNING, AC5 tests loader behavior its cited requirements do not state: `CONF-R29` added to `source_reqs`.
- WARNING, same-line placement is not in INST-R38: recorded as chosen by the person on 2026-12-04, in the Notes and the decision log.
- SUGGESTIONs: Notes for the `--host` reason wording, `doctor`'s fallback to detection (INST-R20), and the difference between "invalid host" in `doctor` and "required" in the loader; the in-place AC1 edit is stated in the decision log.

US-CONF-18: 0 CRITICAL, 0 WARNING, 3 SUGGESTION, all added as Notes. The reviewer was not rerun for them, nor after the last US-INST-29 edits (`CONF-R29` in `source_reqs` and three Notes).

Final reviewer's closing line for US-INST-29 (third review): CRITICAL: 0, WARNING: 2, SUGGESTION: 4 (both WARNINGs settled as above)

## Checks

`python3 scripts/backlog_check.py`: exit 0, no errors; its warnings are the decided DECs to revisit that were there before. `python3 scripts/backlog_check.py --refine` lists neither ticket. No code or tests changed.
