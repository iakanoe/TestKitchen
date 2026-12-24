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

Changes:
- `CHANGELOG.md`: `## Unreleased` renamed `## 0.2.0 — 2026-12-24`, then made complete. The final review found the section left out about a third of what shipped since `v0.1.0`, so it now also describes the configuration loader's refusal of a leading `/` in a glob and its UTF-8 error, `replaces:` (a new field, its validation, and the `gate pr` rule), `gate pr --head`, `release-notes` without adopted tickets, `pr-body` for spikes and decisions, the summary count of `--strict`, and the playbook wording changes, with three new migration notes (a leading `/` in a glob, `replaces:` validation, the `gate pr` rule). A sentence of the US-GRD-20 entry that pointed to entries that do not exist is dropped.
- `init.py`: `VERSION = "0.2.0"` and the docstring link.
- Every pinned link `v0.1.0` to `v0.2.0` in `README.md`, `AGENT-INSTALL.md`, `guide/agents.md`, `guide/hosts.md`, `guide/install.md` (also its `"version"` and "For v0.2.0:"), `template/playbooks/deliver.md`, and the comment on line 2 of the root `kitchen.yml`.
- The root `playbooks/deliver.md` and `kitchen.lock`, through `python3 init.py update --source . --yes`.
- A draft DEC-INST-05, a draft TASK-DLV-10, the `## Open` lines of EP-INST and EP-DLV, and one decision-log entry.

The version number is the agent's choice under the owner's instruction, and the procedure says a person chooses it: the owner confirms 0.2.0, or names another, before the tag is made. It is a minor bump because `host` in `kitchen.yml` is now required (a project installed before this release stops until it adds the key), which the migration notes say.

What the first run showed: `init.py update --source .` prints the migration notes of the new section; `tests/test_release.py` does not find the `kitchen.yml` comment or `"version"` and "For v0.1.0:" in `guide/install.md`; INST-R28 and two criteria of US-INST-23 name v0.1.0 (DEC-INST-05); the merge gate wants the merge made from a clean checkout of the head; and reading the changelog only for stale statements is not enough, since the section can be true and still incomplete. The corrections to the "Releasing" bullet are not made here, because edits to `AGENTS.md` need a person's yes; they are proposed in TASK-DLV-10.

Constrained by: `AGENTS.md` ("Releasing"), `CHANGELOG.md` (its header: versioned sections, migration notes), `tests/test_release.py`. No ADR applies, and no open DEC asks this question.

## Gaps found

- DEC-INST-05: INST-R28 and US-INST-23's AC1 and AC3 name v0.1.0 and go stale at every release; a draft decision with three options, not decided.
- TASK-DLV-10: the "Releasing" bullet misses the bare-version grep, the merge from the branch's checkout and the commit-list check of the changelog, and `tests/test_release.py` misses three version mentions; a draft task with proposal criteria, not confirmed.

## Decisions

- Release 0.2.0 is prepared; the number 0.2.0 is the agent's choice for the owner to confirm; tagging and publishing are left to a person. Log: Release 0.2.0 is prepared

## Platform changes

- None

## Test changes

None

## Review report

No ticket review was run: no ticket was refined or made ready. The final review ran in diff mode in a fresh context, more than once. The first run found the changelog incomplete (one CRITICAL, fixed above, with the gap filed as TASK-DLV-10, and two WARNINGs about unfiled gaps). The second found that TASK-DLV-10 lacked the commit-list check, that this description and the record were out of date, and that `replaces:` was described as already existing; each is fixed. The closing lines of the last run:

Reviewed commit: 5363eb1e2d0ea9283e688175d2efa7f9dced4ffa
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

The two suggestions are applied in non-code files after that commit: the decision-log entry says the approved historical spec's `v0.1.0` link was left on purpose, and TASK-DLV-10 notes that step 5 of the bullet (the tag and the install check) is not run by the preparer.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 -m unittest tests.test_release`: OK (2 tests).
- `python3 init.py update --source . --yes`: updated to 0.2.0; `doctor`: all checks passed.
- `python3 scripts/deliver.py check`: PASS (632 passed, rerun on the branch after the changelog was completed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
