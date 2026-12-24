# Delivery record: docs/define-release-flow

- Branch: `docs/define-release-flow`
- Ticket: None
- Change request: #102

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines releases that run in the same automated flow as define and deliver: a guard rule for a release tag, a `/release` command that `/deliver all` proposes, and who chooses the version number (DEC-GRD-09, DEC-DLV-07, DEC-DLV-08, all decided).

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner confirmed at the checkpoint of `/define change` on 2026-12-24, after one decision round of three decisions (option (a) of each):

- `docs/requirements/GRD-guard.md`: GRD-R46 is superseded by the new GRD-R48, which keeps R46 and adds a tag push (`git push <remote> vX.Y.Z`, an annotated local tag whose commit is on `<remote>/<default>`, never forced, only when `autonomy` is `merge`).
- `docs/requirements/DLV-delivery.md`: DLV-R76 (`/release` and `playbooks/release.md`, the proposed number the person confirms, the tag and its push only under `autonomy: merge`), DLV-R77 (`deliver.py next` prints a `RELEASE` line when a release looks due), DLV-R78 (`/deliver all` proposes `/release` and never starts it).
- Decided decisions: DEC-GRD-09, DEC-DLV-07, DEC-DLV-08, each `done` with an `## Outcome` (owner Ianick Noejovich).
- New drafts, not made ready: US-GRD-23 (the guard rule; `replaces: [US-GRD-20/AC2]`, restated in full as its AC6), TASK-DLV-11 (the playbook, the skill, and the `/deliver all` wording; blocked by US-GRD-23, TASK-INST-05, and US-DLV-47), US-DLV-47 (the `RELEASE` line of `next`).
- TASK-DLV-10 (draft) gets a Note that its corrections become steps of the "Releasing" bullet that `/release` follows; one decision-log entry.

Contradicting a done criterion: US-GRD-20/AC2 denies a push naming a branch that does not exist locally, which a tag name is. The owner was shown it and agreed to list it under `replaces:`; the delivery of US-GRD-23 crosses it out and repoints references. The guard loosening is on by default, because `autonomy` defaults to `merge` (CONF-R06); the owner was told before deciding.

Constrained by: GRD-R42, GRD-R44, GRD-R08 (a forced branch push still asks), GRD-R47, CONF-R06, CONF-R08, DLV-R49, DLV-R75, DEF-R57, and the decision-log entry "Install lines follow a moving latest tag". No ADR applies; no other open DEC asked these questions (DEC-INST-06, the single command, is a draft and not decided).

## Gaps found

- TASK-DLV-11: where a project names its version file, its pinned links, and its install check is not settled; the agent proposes its "Releasing" bullet in `AGENTS.md`, for a person to settle at refinement.
- US-DLV-47: the exact cases and wording of the `RELEASE` line, and the version rule of TASK-DLV-11 AC2 (a minor bump for a breaking change while the major is 0), are the agent's proposals, not decided.
- US-GRD-23: the frozen push tests of US-GRD-20 that pin the denial of a tag name change at delivery, each justified there.

## Decisions

- The guard lets the agent push a release tag under `autonomy: merge` (on by default); `/release` is a separate command that `/deliver all` proposes when a release looks due; the agent proposes the version number and the person confirms it. Log: Releases run in the same flow as define and deliver

## Platform changes

- None

## Test changes

None

## Review report

No ticket review ran: every new ticket stays `draft` and none was made ready; a person settles their criteria in `/define refine`. The change touches no file matching `code` or `tests`, so no final review applies.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--refine` now also lists US-GRD-20, US-GRD-21, US-GRD-22, and TASK-DLV-09 as citing the superseded GRD-R46 (as it lists tickets that cite DEF-R46, superseded by DEF-R57), and US-INST-23 as citing INST-R28.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
