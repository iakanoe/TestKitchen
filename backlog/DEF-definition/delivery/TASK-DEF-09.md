# Delivery record: TASK-DEF-09

- Branch: `task-def-09-say-that-in-progress-tickets-need-a-refined-date-in-the-done-texts`
- Ticket: TASK-DEF-09
- Change request: #58

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DEF-09 Say that in-progress tickets need a refined date in the Done texts (requirements DEF-R20, DEF-R53). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DEF-09/AC1 | Untestable task (no step 6): shown by reading `template/playbooks/define.md`, the "Done" paragraph (now line 269): "every ready ticket refined" becomes "every ready or in-progress ticket refined"; confirmed by `grep -n "ready or in-progress ticket refined"` on the file, which prints that line, and `grep -n "every ready ticket refined"`, which prints nothing. |
| TASK-DEF-09/AC2 | Shown by reading the sweep table row of `template/playbooks/define.md` (now line 199): it reads "A ready or in-progress ticket without `refined:`" (grep for the exact text; `grep -n "| A ready ticket without"` prints nothing). |
| TASK-DEF-09/AC3 | Shown by reading `guide/define.md`, "Done means no gaps" (now line 70): "every ready or in-progress ticket is refined" (grep; the old "every ready ticket is refined" prints nothing). |
| TASK-DEF-09/AC4 | Shown by reading the `refined` bullet of `template/backlog/README.md` (now line 69): "A ready or in-progress ticket without it counts as a definition gap." (grep; "A ready ticket without it" prints nothing). |
| TASK-DEF-09/AC5 | Shown by reading the `--gaps` sentence of `guide/workflow.md` (now line 15): "ready or in-progress tickets not yet refined" (grep; "ready tickets not yet refined" prints nothing). |

Files: `template/playbooks/define.md` (two edits) and `template/backlog/README.md`, the sources of two installed files, which are reinstalled; and `guide/define.md` and `guide/workflow.md`, edited in place (`guide/` is not installed); then `CHANGELOG.md` (an `Unreleased` entry and a migration note saying the installed `playbooks/define.md` and `backlog/README.md` change wording and nothing needs doing), a decision-log entry, and the root copies `playbooks/define.md`, `backlog/README.md`, and `kitchen.lock` through `python3 init.py update --source . --yes`, never by hand. `docs/spec-v0.1.md` keeps its own wording on purpose (the ticket's Notes). No code, data, interface, or test changes; the new wording carries no ticket or requirement ID of this repository, since two of the files are installed into other projects.

Constrained by: no accepted ADR applies. Related DECs: DEC-DEF-06 (done, option (a) as widened by DEF-R53); the other DECs in the backlog (DEC-HOST-03 deferred; DEC-GRD-07 and DEC-GRD-08 draft, which concern the guard) have no seam in this wording, so the plan builds nothing at any open DEC's seam.

## Gaps found

- None

## Decisions

- Built where no criterion settles it, decided by the agent and logged: the wording of the CHANGELOG entry and its migration note ("nothing to do"), since no criterion asks for either. Each edit changes only the phrase its criterion names. Log: TASK-DEF-09 is delivered

## Platform changes

- None

## Test changes

None: an untestable task, no test file.

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 2, SUGGESTION 3. All settled.

- WARNING, the `Files:` paragraph said "three source texts" and listed four files: reworded (two installed sources reinstalled, two guides edited in place).
- WARNING, the `## Decisions` line mixed two statements and named a log title that did not exist yet: split, and the entry "TASK-DEF-09 is delivered" is written.
- SUGGESTION, check that each old phrase is gone: added to each plan row, and run (no old phrase is left in any of the six files, root copies included).
- SUGGESTION, say the migration note is wording only: it says nothing needs doing.
- SUGGESTION, cite the item TASK-DEF-03 left open: the decision-log entry does.

Final review (diff mode, step 9): no finding; each of AC1 to AC5 verified by reading the five texts, the new wording matches `backlog_check.py --gaps` (DEF-R20), the root copies equal their `template/` copies, and `init.py doctor` passes.

Reviewed commit: 8867688ad97e099a4fe6c06beac54ba45a2ef3a9
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS, 427 tests passed (on the reviewed commit); `python3 scripts/backlog_check.py`: 0 errors after the capture edits.
- `gate red`: not run; an untestable task has no tests (Variants, Tasks). Each criterion was verified by the final review reading the texts.
- By hand: `grep` prints exactly one line with the new phrase in each of the five texts (and in the two root copies), and no old phrase in any of the six files; `python3 init.py update --source . --yes` ended with `doctor: all checks passed`.
