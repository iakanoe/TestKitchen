# Delivery record: docs/dec-conf-04-name-of-the-git-remote

- Branch: `docs/dec-conf-04-name-of-the-git-remote`
- Ticket: None
- Change request: #76

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Decides DEC-CONF-04: Name of the git remote.

## Plan

The person decided DEC-CONF-04 as option (b), over the recommended (a): an optional `remote` key in `kitchen.yml`, default `origin`, read by the loader, the scripts, the guard, and `doctor`. The installer keeps detecting the host from `origin` at install (INST-R38 is unchanged; `--host` covers another remote name). The person confirmed the text at two checkpoints.

Requirements written:

- New: CONF-R30 (the `remote` setting and its validation), CONF-R32 (every place that names a remote means the configured one), GRD-R38 (the guard reads `remote`, and fails closed when it cannot), GRD-R39 (only a push to the configured remote is allowed).
- Superseded, each by a new line that is the old text with `origin` replaced by the configured remote: CONF-R04 by CONF-R31, CONF-R10 by CONF-R33, GRD-R05 by GRD-R40, GRD-R06 by GRD-R41, GRD-R07 by GRD-R42, HOST-R02 by HOST-R28, HOST-R03 by HOST-R29, DEF-R22 by DEF-R55, DLV-R21 by DLV-R72, DLV-R23 by DLV-R73, DLV-R26 by DLV-R74, INST-R25 by INST-R40, INST-R31 by INST-R41. DLV-R72 to R74 carry no `(observed in code)` marker: this decision confirms the behavior.
- Wording only, no change of meaning: CONF-R06 and CONF-R07 each gained a sentence pointing to CONF-R30.

DEC-CONF-04 got its `## Outcome` and `status: done`, and EP-CONF's `## Open` no longer lists it.

Seven stories were written as `draft` (owner Ianick Noejovich, no `refined:` date): US-CONF-19, US-CONF-20, US-GRD-20, US-HOST-15, US-DLV-46, US-DEF-36, and US-INST-30. Each lists under `replaces:` the done criteria that name `origin` as the fixed remote: US-CONF-06/AC1 to AC4, US-GRD-03/AC1, AC2, AC4, US-GRD-02/AC3, AC4, US-HOST-02/AC1, AC4, AC5, AC6, US-DLV-15/AC3, US-DLV-17/AC2, AC6, US-DLV-20/AC3, US-DEF-16/AC6, and US-INST-20/AC1. They are crossed out when each story is delivered, and no done ticket is edited here. US-CONF-01/AC5 and US-INST-25/AC4 stay live because they name no remote.

No code, test, or template changes. The code still uses `origin` only until the stories are delivered.

## Gaps found

- CONF-R30 to R33 have no code or test yet; US-CONF-19 and US-CONF-20 hold them.
- GRD-R38 to R42 have no code or test yet; US-GRD-20 holds them.
- HOST-R28 and R29 have no code or test yet; US-HOST-15 holds them.
- DLV-R72 to R74 have no code or test yet; US-DLV-46 holds them.
- DEF-R55 has no code or test yet; US-DEF-36 holds it.
- INST-R40 and R41 have no code or test yet; US-INST-30 holds them.
- The seven draft stories are not refined or ready; `/define refine` runs the ticket review on each before delivery. US-CONF-19 holds the first step.

## Decisions

- DEC-CONF-04 decided as option (b): an optional `remote` key in `kitchen.yml`, default `origin`; the installer keeps `origin` for host detection at install. Log: The git remote name is a kitchen.yml setting

## Platform changes

- None

## Test changes

None

## Review report

No review ran: no ticket was delivered, and no code or test file changed. The seven stories are drafts, so the reviewer's ticket mode runs on them in `/define refine` before they become ready. The person confirmed the requirement text at checkpoint 1 and the stories, with the criteria they replace, at checkpoint 2.

## Checks

`python3 scripts/deliver.py check`: PASS check (474 passed). `python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings, the same count as before this change (decided DECs to revisit); the 17 uncovered-requirement warnings the new requirements caused are gone now that the stories cite them. Nothing was tried by hand: this change holds no code.
