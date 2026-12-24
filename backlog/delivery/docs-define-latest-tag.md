# Delivery record: docs/define-latest-tag

- Branch: `docs/define-latest-tag`
- Ticket: None
- Change request: #101

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the install lines that follow a moving `latest` tag (DEC-INST-05, decided), with the tickets that build it and three drafts for what the owner asked next.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner confirmed at the checkpoint of `/define change` on 2026-12-24, after a decision round on DEC-INST-05 (a request for a `latest` tag matched that open decision, so it was run as that decision):

- `docs/requirements/INST-install.md`: INST-R28 is superseded by the new INST-R46 (install commands name `latest`; every other link stays pinned; the pinned form is documented); INST-R47 is new (a workflow points `latest` at each new `vX.Y.Z` tag); INST-R01's wording "the pinned URL" becomes "the URL `README.md` gives".
- New drafts, not made ready: TASK-INST-05 (the workflow), US-INST-32 (the install lines; replaces US-INST-23/AC1 and AC3, each restated in full), DEC-INST-06 (a single `kitchen` command in a later major version, recorded as reported by the owner, with no options yet).
- DEC-INST-05 is `done` (owner Ianick Noejovich) with an `## Outcome`; the epic's `## Open` lists DEC-INST-06 instead.
- TASK-INST-04 (the README task, draft) gets a proposed AC2, shields.io badges, and an open question about which; TASK-DLV-10 (draft) gets a Note that the release steps change again after the release decisions.
- One decision-log entry, which also records, as reported and not decided, that the agent should be able to push the release tag, that `/release` should be a separate command, and that `/deliver all` should propose it.

Constrained by: INST-R01, INST-R02 (`init.py` clones the exact tag of its own `VERSION`; no "latest" lookup), DLV-R75 and DEF-R57 (replacing criteria of a done ticket), the decision log entry "Installer choices made while building v0.1". No ADR applies. DEC-INST-05 was the open decision that matched; no other open DEC asks this question.

## Gaps found

- TASK-INST-05: a workflow force-moving an existing tag with `GITHUB_TOKEN`, and a moved tag starting no other workflow, are not confirmed in GitHub's documentation; the task's first run is the check and stops to ask if the token cannot do it.
- TASK-INST-05: whether the guard lets an agent start the workflow by hand (a host write) is unknown; the release decisions that follow settle who starts it.
- DEC-INST-06: the options for a single `kitchen` command are not written yet; the round comes when the owner wants it.

## Decisions

- Install lines follow a moving `latest` tag: option (d) of DEC-INST-05, install commands only, a workflow moves the tag, the pinned form stays documented; INST-R28 superseded by INST-R46. Log: Install lines follow a moving latest tag

## Platform changes

- None in this change request. The workflow of TASK-INST-05 is a platform change and needs the owner's yes at its delivery.

## Test changes

None

## Review report

No ticket review ran: every new ticket stays `draft` and none was made ready; a person settles their criteria in `/define refine`. The change touches no file matching `code` or `tests`, so no final review applies.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--refine` lists US-INST-23 as citing the superseded INST-R28, which US-INST-32 replaces.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
