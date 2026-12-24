---
id: TASK-DLV-09
type: task
title: Use the configured remote in the playbooks, the contributing guide, and next's wait reasons
epic: EP-DLV
source_reqs: [CONF-R34, DEF-R55, DLV-R01, DLV-R30, DLV-R34, DLV-R41, GRD-R42, GRD-R46]
blocked_by: [US-GRD-20, TASK-DLV-08]
replaces: [US-DLV-01/AC4, US-DLV-23/AC2, US-DLV-26/AC2, US-DLV-33/AC1]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-24
---

Make the text an agent follows name the configured remote (CONF-R30) where it names `origin`, so that with `remote: upstream` the playbooks do not tell an agent to run a command the guard denies (GRD-R46). The places are the ones SPK-DLV-07 found in `template/playbooks/`, and the guard row of `template/CONTRIBUTING.md`; the root copies change only through `init.py update`. The task also closes the one criterion of a done ticket that names `origin` for a script that already follows the configured remote, the reasons `deliver.py next` waits on a ticket (AC5, DEC-DLV-06).

## Acceptance criteria

Settled with the person at refinement (2026-12-23). Four criteria of done tickets are replaced, each by one criterion here that restates all of it (AC2, AC5, AC6, AC7), so the delivery can repoint every reference to it (TASK-DLV-08). Line numbers are today's and move as the files change.

- AC1: `template/playbooks/deliver.md` says once, in the prose before the first command that uses `<remote>`, that it is the `remote` of `kitchen.yml` and `origin` when the key is not set (CONF-R30), and every other command it tells an agent to run, or quotes in its prose, to fetch, pull, push, or merge through a git remote (the pull in step 1, the push in step 5, the push in step 11, the pull when a ticket stops at "ready to merge" in step 12, and the pull after a merge in step 14; lines 118, 188, 288, 317, and 332) names `<remote>` where it names `origin`.
- AC2: Given a review in delivery, when the agent runs it, then it uses a fresh context (the `ticket-reviewer` subagent in Claude Code, a new session or agent given `playbooks/review.md` elsewhere) and passes only the mode, the repository path, the ticket path, the accepted ADR paths, each related DEC with its status, and the plan text, test file paths, or diff range `<remote>/<default>...HEAD`, never its reasoning or expectations; the diff range reads `<remote>/<default>...HEAD` in `template/playbooks/review.md` (line 21, with "(`<remote>` is the configured remote)" after it) and in the "Reviews" section of `template/playbooks/deliver.md` (line 432).
- AC3: The `--refine` sentence of `template/playbooks/define.md` (line 208) names the configured remote instead of `origin`, and the guard row of `template/CONTRIBUTING.md` (line 40) says a push is `git push [-u] <remote> <branch>`, says `<remote>` is the `remote` of `kitchen.yml` (`origin` when it is not set), and names `remote.<remote>.push` and `remote.<remote>.mirror`.
- AC4: With no `remote` key, every changed line reads as before once `<remote>` is `origin`: the only differences from the old text are the clauses that say what `<remote>` is (the sentence of AC1, the clause after the diff range in `review.md` of AC2, and the clause in the CONTRIBUTING row of AC3) and the reworded `--refine` clause (AC3).
- AC5: Given a ready or in-progress story, task, or spike that is assigned to a person, has an unfinished blocker, has a branch held by an open change request or pushed to the configured remote (CONF-R30), or is in-progress with no such branch, when `deliver.py next` runs, then it is not offered and a `WAIT <ID>: <why>` line names that reason; a branch pushed only to another remote holds nothing.
- AC6: Given `/deliver next` or no argument, when the agent picks, then it fetches `<remote>` (the `## Picking` block of `template/playbooks/deliver.md`, line 32), runs `deliver.py next`, and takes the `NEXT` ticket, never reordering by its own judgment; if it thinks the order is wrong it says so and asks.
- AC7: Given passing tests, when step 8 checks, then the agent fetches and merges `<remote>/<default>` (lines 228 and 229 of `template/playbooks/deliver.md`) and runs `deliver.py check` in a separate call, which must pass in full, and for user-facing work tries the change as a user would and notes what it saw.
- AC8: The root copies of the changed files equal the `template/` files after `init.py update --source .`.

## Notes

- Found by SPK-DLV-07 (Findings). The playbook text and the guard disagree today under `remote: upstream`: the playbook says `git push -u origin <branch>` (step 5) and the guard denies it (GRD-R46), until US-GRD-20 lets `<remote>` through, and US-GRD-20 is done; hence `blocked_by`.
- Replaced (`replaces:`, listed after the person saw each criterion and said yes on 2026-12-23): US-DLV-01 AC4 (restated by AC5), US-DLV-23 AC2 (AC6), US-DLV-26 AC2 (AC7), and US-DLV-33 AC1 (AC2). None has a tagged test (`backlog_check.py --test-debt`). In `<ID>/AC<n>` form they are cited by the Note of US-DLV-46 (the first three) and the Context of SPK-DLV-07 (all four), both `done`; `backlog_check.py` refuses a reference to a crossed-out criterion, so the delivery repoints each under TASK-DLV-08's rule, to the one restating criterion that holds all of it. This note spells the four with a space on purpose, for the same reason. DEC-DLV-06 (done) decided option (a) for US-DLV-01 AC4 on 2026-12-23.
- This task is untestable in the sense of `playbooks/deliver.md` "Tasks": the adopted playbook criteria are verified by review, not by tests (US-DLV-36's note), so each plan row says how its criterion is shown (the changed lines, and the final reviewer's confirmation). AC5 describes behavior the script already has (SPK-DLV-07 checked it with `remote: upstream` on 2026-12-21), so no test can fail first and `gate red` does not apply: its plan row shows it by the output of `deliver.py next` in a throwaway project with `remote: upstream`, one case per reason: a ticket assigned to a person (`assignee_type: human`); a ticket with an unfinished blocker; a ticket whose branch is held by an open change request (a project on the GitHub host with the fake `gh` of `tests/fakes/fake_cli.py`, as `tests/test_deliver.py` uses; a bare project is on the manual host, where only pushed branches hold a ticket); a ticket whose branch is pushed only to a local bare `upstream` (held) and one pushed only to a local bare `origin` (not held); and an in-progress ticket with no such branch (DEC-DLV-06 accepted a proof that is not a failing test). What stays untested is the `remote: upstream` case of `next` itself: `tests/test_deliver.py` already asserts the WAIT lines of the other reasons with the default remote, and US-HOST-15/AC6 covers the host listing.
- `<remote>` is defined once in `template/playbooks/deliver.md` (AC1), as the person chose on 2026-12-23: the `remote` key of `kitchen.yml`, without the `kitchen_lib.py --config` command; the first command that uses it is in "Picking" (AC6), a code block that cannot hold the sentence, so the sentence goes in the prose before it. `review.md` and the CONTRIBUTING row each carry a short clause saying what `<remote>` is (AC2, AC3), because they are read without `deliver.md`; `define.md` says "the configured remote".
- This task has eight live criteria, over the default `split_threshold` of 6, which the refine check applies to stories. The person chose on 2026-12-24 to keep them in one task: four of them (AC2, AC5, AC6, AC7) are restatements that must live in the ticket that replaces the original, and splitting AC3 off would add a one-criterion task.
- The requirements need no change: DLV-R30, DLV-R34, and DLV-R41 do not name `origin`, and CONF-R34's first sentence ("Wherever the workflow names a git remote, it means the configured remote") covers the playbooks' commands and the review's diff range, though its list does not name them. DLV-R01 says "a pushed branch" for AC5. GRD-R46 and DEF-R55 are cited because the guard row and the `--refine` sentence restate them.
- `template/playbooks/deliver.md` and `template/CONTRIBUTING.md` are also edited by TASK-DLV-08 (the "Replaced criteria" step, delivered); the lines differ, and a delivery merges the default branch before it starts.
- What a delivery updates: the files named above, the root copies (through `init.py update`), and `CHANGELOG.md`.

## Open questions

- None. The person settled on 2026-12-23 where the playbook says `<remote>` comes from (AC1).
