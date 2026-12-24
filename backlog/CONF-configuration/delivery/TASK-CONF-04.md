# Delivery record: TASK-CONF-04

- Branch: `task-conf-04-describe-the-remote-setting-as-every-reader-uses-it`
- Ticket: TASK-CONF-04
- Change request: #97

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-CONF-04 Describe the remote setting as every reader uses it (requirements CONF-R34, INST-R42, INST-R44). Status: `ready`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-CONF-04/AC1 | No tagged test (untestable task, a comment). Shown by the diff of the comment on `Config.remote` in `template/scripts/kitchen_lib.py`: the words "in later" and "only the name is loaded and validated here" (a phrase split across two comment lines) are gone (`grep` for `later` and for `only the name is loaded` in the comment finds neither), and the comment lists the default-branch lookup, the pushed branches, the delivery gates and `status`, `--refine`, and the guard's push, fetch, and pull rules. The final reviewer confirms. |
| TASK-CONF-04/AC3 | No tagged test (a guide row). Shown by the diff of the `remote` row of `guide/configuration.md`, edited in place: "start using it as their stories ship" is gone (`grep`), the row lists the same readers, and says `doctor` accepts and checks the setting but reads no git remote to choose the host (INST-R42, INST-R44). The final reviewer confirms. |
| TASK-CONF-04/AC4 | No tagged test (a changelog). Shown by the diff of `CHANGELOG.md` under `## Unreleased`: the `remote` entry no longer says "Nothing reads the setting yet" (the sentence is replaced by one saying which readers use it, the same readers as AC1; the wording is decided here and logged); the entry of the guard's fetch and pull rules loses the whole sentence "the other denials keep `origin` in theirs until US-GRD-20 ships, and a push still needs `origin` until then" (both clauses, leaving no dangling clause or stray separator) and says nothing about which remote the guard's other messages name. `grep` for the removed phrases finds nothing. The final reviewer confirms. |
| TASK-CONF-04/AC5 | No tagged test. Shown by `python3 init.py update --source . --yes` refreshing the root copy, then `diff scripts/kitchen_lib.py template/scripts/kitchen_lib.py` printing nothing; `git status` after the update shows no other framework file touched. The final reviewer confirms. |

Files to change: `template/scripts/kitchen_lib.py` (comment only), `scripts/kitchen_lib.py` (refreshed by `init.py update --source .`, with `kitchen.lock`), `guide/configuration.md` (one row), `CHANGELOG.md` (two entries), the ticket file, `docs/decision-log.md`, and the delivery record.

Data changes: none. Interfaces: none. User-visible parts: the `remote` row of the configuration guide and two changelog entries (reworded as the criteria say; no new texts beyond the list of readers).

This is an untestable task (no behavior change, no tagged test can prove a comment), so step 6 is skipped as the playbook's Tasks variant says; each row says how its criterion is shown.

Constrained by: no accepted ADR (`docs/architecture/` holds only its README); CONF-R34, INST-R42, and INST-R44 are the cited requirements. Related DEC: DEC-CONF-04 (done, the setting's name). No open DEC applies.

## Gaps found

- None

## Decisions

- The replacement wording of the `CHANGELOG.md` `remote` entry (AC4 says only what it must stop saying) lists the same readers as AC1 and points to the entries below; the guide row also names `deliver.py next` and `status` as the readers of the pushed branches. Chosen here, as wording a criterion requires. Log: 2026-12-24 — TASK-CONF-04 delivered: the remote setting is described as every reader uses it

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL: 0, WARNING: 2, SUGGESTION: 2.

- WARNING (AC1 row): the check that "in later stories" is gone cannot fail, because the phrase is split across a line break. Fixed: the row now checks for `later` and `only the name is loaded` in the comment.
- WARNING (AC4 row): the plan promised the `remote` entry would list the readers "with the stories that shipped them", wording no criterion settles. Fixed: the entry names the same readers as AC1 and points to the entries below; the wording is a decision of the wording kind, logged in the decision-log entry and listed under `## Decisions`.
- SUGGESTION (AC4 row): say the whole sentence is removed, leaving no dangling clause. Done: the row and the change remove the whole sentence.
- SUGGESTION (AC5 row): also check that the update touches no other framework file. Done: `git status` after the update showed only `CHANGELOG.md`, `guide/configuration.md`, `kitchen.lock`, `scripts/kitchen_lib.py`, and `template/scripts/kitchen_lib.py`.

Tests review: not run (an untestable task has no tests; step 6 is skipped).

Final review (`diff` mode, `origin/main...HEAD`): AC1, AC3, AC4, and AC5 met; no CRITICAL. One WARNING: `docs/decision-log.md` had no entry yet and the plan's "Decisions: None" disagreed with "decided here and logged". Fixed in the capture step: the decision-log entry "2026-12-24 — TASK-CONF-04 delivered: the remote setting is described as every reader uses it" is written, and the bullet above names it. The review's closing lines:

Reviewed commit: 351947b261e8c3de6f63ae8d7799d64c9fad4ab5
CRITICAL: 0, WARNING: 1, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS (622 passed; backlog check, the four scripts' self-tests, and the full test run), run on the code and documentation commit `351947b`.
- `gate red`: not run (an untestable task, no tagged tests).
- By hand: `diff scripts/kitchen_lib.py template/scripts/kitchen_lib.py` prints nothing after `python3 init.py update --source . --yes`, and `doctor` passed; `grep` finds none of `in later`, `only the name is loaded`, `as their stories ship`, `Nothing reads the setting`, or `until US-GRD-20 ships` in the three files.
