# Delivery record: release-0.2.0

- Branch: `release-0.2.0`
- Ticket: None
- Change request: #100

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: prepares release 0.2.0 by the "Releasing" bullet of `AGENTS.md`. The tag is not part of this change request.

## Plan

No ticket, so no criterion rows. The owner asked for a new release once the three remote-text tickets (TASK-CONF-04, TASK-DLV-09, US-GRD-22) were delivered, and to be away meanwhile. This is the first run of the release procedure, so each step records what it showed.

Changes: `CHANGELOG.md` (`## Unreleased` renamed `## 0.2.0 — 2026-12-24`), `init.py` (`VERSION = "0.2.0"` and the docstring link), every pinned link `v0.1.0` to `v0.2.0` in `README.md`, `AGENT-INSTALL.md`, `guide/agents.md`, `guide/hosts.md`, `guide/install.md` (also its `"version"` and "For v0.2.0:"), `template/playbooks/deliver.md`, and the comment on line 2 of the root `kitchen.yml`; the root `playbooks/deliver.md` and `kitchen.lock` through `python3 init.py update --source . --yes`; a draft DEC-INST-05; EP-INST's `## Open` line; and one decision-log entry.

The version number is the agent's choice under the owner's instruction, and the procedure says a person chooses it: the owner confirms 0.2.0, or names another, before the tag is made. It is a minor bump because `host` in `kitchen.yml` is now required (a project installed before this release stops until it adds the key), which the migration notes say.

What the first run showed: `init.py update --source .` prints the migration notes of the new section; `tests/test_release.py` does not find the `kitchen.yml` comment or `"version"` and "For v0.1.0:" in `guide/install.md`; INST-R28 and two criteria of US-INST-23 name v0.1.0 (DEC-INST-05); the merge gate wants the merge made from a clean checkout of the head. Proposed corrections to the "Releasing" bullet, not made here because edits to `AGENTS.md` need a person's yes: step 3 also greps `0.1.0` without the `v` (it finds `guide/install.md`'s lock example), and step 4 names that the merge gate wants a checkout of the branch.

Constrained by: `AGENTS.md` ("Releasing"), `CHANGELOG.md` (its header: versioned sections, migration notes), `tests/test_release.py`. No ADR applies, and no open DEC asks this question.

## Gaps found

- DEC-INST-05: INST-R28 and US-INST-23's AC1 and AC3 name v0.1.0 and go stale at every release; a draft decision with three options, not decided.

## Decisions

- Release 0.2.0 is prepared; the number 0.2.0 is the agent's choice for the owner to confirm; tagging and publishing are left to a person. Log: Release 0.2.0 is prepared

## Platform changes

- None

## Test changes

None

## Review report

No ticket review was run: no ticket was refined or made ready. The text of every entry in `CHANGELOG.md` was read for stale statements about the `remote` setting; the ones found were fixed by TASK-CONF-04 and US-GRD-22 before this branch.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 -m unittest tests.test_release`: OK (2 tests).
- `python3 init.py update --source . --yes`: updated to 0.2.0; `doctor`: all checks passed.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
