# Delivery record: docs/define-release-procedure

- Branch: `docs/define-release-procedure`
- Ticket: None
- Change request: #94

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: writes the release procedure of this repository as a "Releasing" bullet in `AGENTS.md`, under `## This project`.

## Plan

No ticket, so no criterion rows. A `change` under `/define`: the owner asked for the procedure to be written, the exact text was shown at a checkpoint and approved, and the owner then chose a plain documentation change over a DEC or a task.

Changes: `AGENTS.md` (one bullet with five numbered steps) and one decision-log entry. No requirement, ADR, or ticket changes.

What the steps rest on (read from the repository, 2026-12-23): `tests/test_release.py` fails until every link pinned to a tag and `CHANGELOG.md`'s `## <VERSION>` section match `VERSION` in `init.py`; the changelog header says `init.py update` reads versioned sections only; the root `kitchen.yml` carries one pinned link (line 2) that the test does not scan (its list is README.md, AGENT-INSTALL.md, CHANGELOG.md, init.py, guide, template, examples); the guard allows pushes of branches only. The steps are not run end to end, and the bullet says so: the first release that follows them confirms or corrects them.

Constrained by: `AGENTS.md` ("Propose before writing `docs/`", "Document everything"), `playbooks/define.md` ("Checkpoints", "Decision-log entries"). No ADR applies, and no open DEC asks this question (the open items are spikes).

## Gaps found

- None. A story that scripts the version bump was offered and not chosen; it is an idea until the owner wants it, so no ticket is filed.

## Decisions

- The release procedure is a plain documentation bullet in `AGENTS.md`, not a requirement, a ticket, or a DEC; a person chooses the version and tags, and the steps are marked not yet run end to end. Log: The release procedure is written in AGENTS.md

## Platform changes

- None

## Test changes

None

## Review report

No ticket review was run: no ticket was refined or made ready here, and the text was shown to the owner at a checkpoint before it was written.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (622 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
