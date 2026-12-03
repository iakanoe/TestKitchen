# Delivery record: TASK-DLV-07

- Branch: `task-dlv-07-say-subagents-start-in-a-headless-deliver-all-run`
- Ticket: TASK-DLV-07
- Change request: #66

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-07 Say that subagents start in a headless deliver all run (requirements none). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-07/AC1 | Untestable (a wording change). Shown by reading the unattended bullet of `template/CONTRIBUTING.md` and by `grep -n "not been verified\|may need an allow\|subagent tool" template/CONTRIBUTING.md` printing nothing; the new text names Claude Code 2.1.332, the manual host, the two `Bash(...)` allows, the four unverified items (host CLI calls, test tools with the denied test command, a ticket that needs a question, resuming), keeps one sentence that a run that cannot start a subagent stops with a report, and contains no ticket ID. The final reviewer confirms. |
| TASK-DLV-07/AC2 | Untestable. Shown by reading the TASK-DLV-03 migration note under Unreleased in `CHANGELOG.md` and by `grep -n "was not verified\|subagent tool" CHANGELOG.md` printing nothing; the note says the start was seen to work in one headless run, with the same qualifiers and unverified list, citing SPK-DLV-04, SPK-DLV-05, SPK-DLV-06. The final reviewer confirms. |
| TASK-DLV-07/AC3 | Untestable. Shown by reading both texts and by `grep -inE "works in general|no further allow|needs no|may need an allow"` on both printing nothing: no sentence says unattended delivery works in general or needs no further allow, and no text says the tool "may need an allow"; each carries the whole unverified list; the `CHANGELOG.md` note points to SPK-DLV-06 (host calls, test tools) and SPK-DLV-05 (resuming). The final reviewer confirms. |
| TASK-DLV-07/AC4 | Untestable by a unit test (mechanical). Shown by `python3 init.py update --source .` output, `cmp CONTRIBUTING.md template/CONTRIBUTING.md` exiting 0, and `python3 init.py doctor` reporting 0 failed. |

Files changed: `template/CONTRIBUTING.md` (unattended bullet), `CHANGELOG.md` (the TASK-DLV-03 migration note under Unreleased), the root `CONTRIBUTING.md` and `kitchen.lock` (through `init.py update --source .`), the ticket and `docs/decision-log.md` (capture: one entry, titled in step 10, recording the corrected wording as a built behavior; it is listed under Decisions then), and the delivery record. No code, data, interface, or test file changes; step 6 is skipped as the task variant for untestable tasks allows. User-visible texts: the two corrected texts (documentation only).

Constrained by: no accepted ADR applies (`context` lists none). Related: SPK-DLV-04 (done), SPK-DLV-05 and SPK-DLV-06 (ready, not decisions; their questions are not answered here: the texts list resuming, host calls, and test tools as unverified), TASK-DLV-03 (done).

## Gaps found

- None

## Decisions

- The wording of both corrected texts, and the SPK citations only in `CHANGELOG.md`. Log: TASK-DLV-07 is delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (0 critical, 1 warning, 2 suggestions):
- WARNING: plan listed `docs/decision-log.md` while Decisions said None. Fixed: the plan names the capture entry and Decisions lists it.
- SUGGESTION: AC3's search did not cover "works in general". Done: the row adds a `grep -inE` for those phrases.
- SUGGESTION: how the kept allow advice sits beside the unverified list. Done: the bullet keeps the advice and is followed by the list; the diff review checked it.

Diff review, round 1 (0 critical, 1 warning, 2 suggestions):
- WARNING: `CHANGELOG.md` pointed to SPK-DLV-06 only for test tools. Fixed: "see SPK-DLV-06 for both" covers host calls and test tools.
- SUGGESTION: "no other tool was allowed in that run" read wider than the allow list. Fixed in both texts: "no other `--allowedTools` entry was given".
- SUGGESTION: the older decision-log entry records the "may need an allow" wording. Done: the new entry has a "Supersedes in part" line.

Diff review, round 2 (reviewed 23f1589): all four plan rows confirmed; 0 critical, 0 warnings.
- SUGGESTION: the decision-log entry and the record were not in the diff yet. Done at capture and step 11.

Reviewed commit: 23f15897aad93664a865f3b407665cd618309a38
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (441 passed) on the final code state, run before capture.
- `gate red`: not applicable; an untestable task (no step 6, no freeze commit).
- By hand: `python3 init.py update --source . --yes` refreshed the root `CONTRIBUTING.md` and `kitchen.lock`; `cmp CONTRIBUTING.md template/CONTRIBUTING.md` equal; `python3 init.py doctor` all checks passed; `grep -inE "not been verified|was not verified|subagent tool|works in general|no further allow|needs no|may need an allow"` on `CONTRIBUTING.md`, `template/CONTRIBUTING.md`, and `CHANGELOG.md` prints nothing.
