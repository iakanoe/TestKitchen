# Delivery record: TASK-DLV-17

- Branch: `task-dlv-17-tell-a-hands-free-helper-how-to-park-a-ticket-or-halt`
- Ticket: TASK-DLV-17
- Change request: #119

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-17 Tell a hands-free helper how to park a ticket or halt (requirements DLV-R85, DLV-R95, DLV-R93). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-17/AC1 | Untestable: final review reads the section clause by clause (who parks which stops; replaces steps 1 and 2 of "A helper's stop", test files committed before the freeze; takes step 3's place; claim first before step 5, branch created when step 1 had not, half claim finished; claim contents `status: in-progress`, `chore: start <ID>`, draft with the `pr-body` skeleton and plan so far; only files git does not ignore; a DEC-format brief for a choice; comment body file outside the repository or git-ignored; `wip:` commit and no empty commit, push; comment with `PARKED:` first line and the question or cause from line 2, change request left as it is; return, halt on failure, final message and `RESULT: question`; no file on the default branch changed) |
| TASK-DLV-17/AC2 | Untestable: final review reads each halt case (two at step 1, any stop after the merge, a park that cannot complete), the message, `RESULT: halt`, the checkout left in place, and that every other step 1 stop parks |
| TASK-DLV-17/AC3 | Untestable: final review reads the freeing steps (three kinds of answer, close the change request, delete the pushed branch and any local copy, `next` names it and a delivery starts over) and the sentence that no agent continues a parked ticket |
| TASK-DLV-17/AC4 | Untestable: `python3 init.py update --source . --yes`, `diff` of the two playbooks (empty), `python3 init.py update --source . --dry-run` (nothing to add or update), `sha256sum playbooks/deliver.md` equal to its `kitchen.lock` entry, `python3 init.py doctor` |

Files: `template/playbooks/deliver.md` ("Hands-free": new subsections for a helper's stop and for freeing a parked ticket; the sentences and the Commands row that say a stop parks, qualified for the stops that end the run; "does not print `deliver.py status`" extended to a failed check or pull, both from the note on this ticket; the override list gains what the helper's stop changes, `RESULT: halt` included); `playbooks/deliver.md` and `kitchen.lock` through `init.py update`; `docs/decision-log.md` (a new entry at the top, holding the wording I choose and naming the two note fixes); the ticket's status.

Data changes: none. Interfaces: the `RESULT: halt` line, the `PARKED:` comment and the `wip: <ID> parked` commit, as playbook text. The skill and agent follow in TASK-DLV-16. No changelog entry (TASK-DLV-14 holds it). The text cites no ticket or requirement ID.

Constrained by: no accepted ADR. Open DECs (DEC-DEF-08, DEC-DLV-09, DEC-DLV-10, DEC-INST-06) are unrelated.

## Gaps found

- None

## Decisions

- The wording of the park and halt rules and the status reset at a park. Log: TASK-DLV-17: the park and halt rules for a hands-free helper

## Platform changes

- None

## Test changes

None

## Review report

Plan review (CRITICAL 0, WARNING 1, SUGGESTION 5):

1. WARNING: no check showed `kitchen.lock` current. Fixed: `sha256sum` against the lock added.
2. AC1 and AC3 rows shortened clauses. Fixed in the plan.
3. Where the comment file goes was not said. Fixed in the plan and the text.
4. Override list gaining the helper's stop was not said. Fixed.
5. "Appended" entry is at the top. Fixed.
6. The no-status edit comes from the ticket note, not a criterion. Named in the decision log.

Final review, first pass at 0fee744 (CRITICAL 1, WARNING 0, SUGGESTION 1):

1. CRITICAL: a park after step 10 left the ticket `done`. Fixed in 39769c2.
2. SUGGESTION: the override list left out the "Never" bullet. Fixed in 39769c2.

Final review, second pass (SUGGESTION 1):

1. `kitchen.lock`'s `source` label names commit 0fee744, one before the installed text. Noted only: the file hash is correct and the label is provenance.

Reviewed commit: 39769c2085f50a3ed0fe31f1b783d57a6bbbad92
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS, 660 passed.
- `gate red`: not run, untestable task.
- By hand: the two playbooks are identical; `init.py update --dry-run` adds and updates nothing; `sha256sum playbooks/deliver.md` equals its `kitchen.lock` entry; `init.py doctor` passes.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
