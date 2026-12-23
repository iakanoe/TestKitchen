---
id: TASK-DLV-09
type: task
title: Use the configured remote in the playbooks and the contributing guide
epic: EP-DLV
source_reqs: [CONF-R34, DLV-R01, DLV-R30, DLV-R34, DLV-R41]
blocked_by: [US-GRD-20, TASK-DLV-08]
owner: TBD
assignee_type: either
status: draft
---

Make the text an agent follows name the configured remote (CONF-R30) where it names `origin`, so that with `remote: upstream` the playbooks do not tell an agent to run a command the guard denies (GRD-R46). The places are the ones SPK-DLV-07 found in `template/playbooks/`, and the guard row of `template/CONTRIBUTING.md`; the root copies change only through `init.py update`.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`. Line numbers are those of SPK-DLV-07 (2026-12-21) and move as the files change.

- AC1: Every command that `template/playbooks/deliver.md` tells an agent to run, or quotes in its prose, to fetch, pull, push, or merge through a git remote (lines 32, 118, 188, 228, 229, 288, 317, and 332) names `<remote>` where it names `origin`, and the playbook says once, where it first uses `<remote>`, that it is the `remote` of `kitchen.yml` and `origin` when the key is not set (CONF-R30).
- AC2: The diff range of the `diff` review mode is `<remote>/<default>...HEAD` in `template/playbooks/review.md` (line 21) and in the "Reviews" section of `template/playbooks/deliver.md` (line 432).
- AC3: The `--refine` sentence of `template/playbooks/define.md` (line 208) names the configured remote instead of `origin`, and the guard row of `template/CONTRIBUTING.md` (line 40) says a push is `git push [-u] <remote> <branch>` and names `remote.<remote>.push` and `remote.<remote>.mirror`.
- AC4: With no `remote` key every changed line reads as before once `<remote>` is `origin`, and the root copies equal the `template/` files after `init.py update --source .`.
- AC5: Given a ready or in-progress story, task, or spike that is assigned to a person, has an unfinished blocker, has a branch held by an open change request or pushed to the configured remote (CONF-R30), or is in-progress with no such branch, when `deliver.py next` runs, then it is not offered and a `WAIT <ID>: <why>` line names that reason; a branch pushed only to another remote holds nothing.

## Notes

- Found by SPK-DLV-07 (Findings). The playbook text and the guard disagree today under `remote: upstream`: the playbook says `git push -u origin <branch>` (step 5) and the guard denies it (GRD-R46), until US-GRD-20 lets `<remote>` through; hence `blocked_by`.
- Proposed `replaces:` (a person confirms it at refinement, as `playbooks/define.md` asks): US-DLV-23 AC2 ("fetches origin"), US-DLV-26 AC2 ("fetches and merges `origin/<default>`"), and US-DLV-33 AC1 (the diff range `origin/<default>...HEAD`). None of the three has a tagged test (`backlog_check.py --test-debt`). The Context of SPK-DLV-07 cites each in the `<ID>/AC<n>` form, and `backlog_check.py` refuses a reference to a crossed-out criterion, so the delivery repoints those references under TASK-DLV-08's rule (hence `blocked_by`). The adopted playbook criteria are verified by review, not by tests (US-DLV-36's note), so this task is untestable in the sense of `playbooks/deliver.md` "Tasks": each plan row says how its criterion is shown (the changed lines, and the final reviewer's confirmation).
- Proposed `replaces:` also US-DLV-01 AC4, decided by DEC-DLV-06 (2026-12-23, option (a)). The script already behaves as AC5 says (SPK-DLV-07 checked it with `remote: upstream` on 2026-12-21), so no test can fail first: the plan row shows AC5 by the output of `deliver.py next` in a throwaway project with `remote: upstream`, one case per reason, and by the final reviewer's confirmation. AC5 restates all four reasons so that the crossed-out criterion leaves none uncovered, and the delivery can repoint the Context of SPK-DLV-07 to it (TASK-DLV-08's rule). US-DLV-01 has no tagged test (`backlog_check.py --test-debt`), so nothing else cites that criterion. The task now also covers one script behavior, which refine may split off or rename.
- The requirements need no change: DLV-R30, DLV-R34, and DLV-R41 do not name `origin`, and CONF-R34's first sentence ("Wherever the workflow names a git remote, it means the configured remote") covers the playbooks' commands and the review's diff range, though its list does not name them.
- How the playbook tells an agent what `<remote>` is (the `remote` key of `kitchen.yml`, or `python3 scripts/kitchen_lib.py --config`, which prints `remote: '<name>'`) is for the refinement to settle.
- `template/playbooks/deliver.md` and `template/CONTRIBUTING.md` are also edited by TASK-DLV-08 (the "Replaced criteria" step); the lines differ, and this task waits for it, so it merges the default branch before it starts.
- What a delivery updates: the files named above, the root copies (through `init.py update`), and `CHANGELOG.md`.

## Open questions

- How does the playbook say where `<remote>` comes from? A person settles it at refinement; not yet settled.
