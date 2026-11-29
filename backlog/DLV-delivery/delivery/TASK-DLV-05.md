# Delivery record: TASK-DLV-05

- Branch: `task-dlv-05-wait-for-each-reviews-report`
- Ticket: TASK-DLV-05
- Change request: #33

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-05 Wait for each review's report (requirements DLV-R61, DLV-R64). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-05/AC1 | Untestable task (DLV-R37): the final review reads "Reviews" in `template/playbooks/deliver.md` and confirms it tells the agent, after running a review (plan, tests, or diff), to wait for its report before the next step, and that meanwhile it may read files and run read-only checks but does not edit repository files, run `init.py update`, claim, or commit. |
| TASK-DLV-05/AC2 | Untestable task: the final review reads step 6 and confirms it tells the agent, after fixing what the tests review finds, to run `gate red` and the tests review again until no CRITICAL finding is left, before the supervised tests approval (item 4) and the freeze commit (item 5). |
| TASK-DLV-05/AC3 | Untestable task: the final review reads the "Done when" table and confirms step 6's row says no CRITICAL finding of the tests review is left, as step 4's row does for the plan review. |

Files: `template/playbooks/deliver.md` ("Reviews", step 6, the steps table; steps 6 and 9 also point to "Reviews" as step 4 does, so the wait rule is seen from every review, following the plan review's suggestion), the root copy `playbooks/deliver.md` refreshed only through `python3 init.py update`, the ticket, and `docs/decision-log.md` (one entry for the wording, "How delivery words waiting for reviews"). No data changes, no interfaces, no code. User-visible parts: the playbook text agents follow.

Constrained by: no ADRs; no related DEC. US-DLV-25 (done; its AC3 stays true, AC2 only extends it, so no `replaces:`); TASK-DLV-04 (done, merged; edited other parts of the same file); TASK-DLV-03 (draft, unaffected).

## Gaps found

- None

## Decisions

- The wording of the wait rule in "Reviews", the tests-review rerun in step 6, and step 6's "Done when" row. Log: How delivery words waiting for reviews

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (plan mode): CRITICAL: 0, WARNING: 0, SUGGESTION: 1.
1. SUGGESTION: only step 4 points to "Reviews"; steps 6 and 9 run reviews without the pointer, so the new wait rule could be missed. Done: both now say (see "Reviews").

**Final review** (diff mode, origin/main...HEAD): AC1, AC2, and AC3 met by reading the file; root copy byte-identical to the template; `kitchen.lock` consistent with `init.py update`. No findings.

Reviewed commit: 4958d7a37ab72a813bf310c023943829acd03ca7
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS (backlog check 0 errors, 0 warnings; self-tests; 346 passed).
- `gate red`: skipped, an untestable task (DLV-R37); step 6 does not apply.
- By hand: `python3 init.py update --yes` refreshed `playbooks/deliver.md` (doctor: all checks passed; `cmp` with the template: identical); `python3 scripts/backlog_check.py` exits 0 after capture.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
