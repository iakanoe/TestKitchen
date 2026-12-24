# Delivery record: TASK-DLV-09

- Branch: `task-dlv-09-use-the-configured-remote-in-the-playbooks-and-contributing-guide`
- Ticket: TASK-DLV-09
- Change request: #98

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-09 Use the configured remote in the playbooks, the contributing guide, and next's wait reasons (requirements CONF-R34, DEF-R55, DLV-R01, DLV-R30, DLV-R34, DLV-R41, GRD-R42, GRD-R46). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-09/AC1 | No tagged test (an untestable task: playbook text, verified by review, as US-DLV-36's note says). Shown by the diff of `template/playbooks/deliver.md`: one sentence at the start of "## Picking", in the prose before the code block, says `<remote>` is the `remote` of `kitchen.yml` and `origin` when the key is not set (CONF-R30); and `grep -nw origin template/playbooks/deliver.md` finds only the sentence that says what `<remote>` is (no command, and no quoted command, names `origin`) (the pull in step 1, the push in step 5, the push in step 11, the pull in step 12, and the pull in step 14 now name `<remote>`). The final reviewer confirms. |
| TASK-DLV-09/AC2 | No tagged test. Shown by the diff of the "Reviews" section of `template/playbooks/deliver.md` (the diff range reads `<remote>/<default>...HEAD`) and of the `diff` row of the table in `template/playbooks/review.md` (the same range, followed by "(`<remote>` is the configured remote)"); the rest of the paragraph that says what the review is given (the fresh context, the inputs, never the reasoning) is unchanged in the diff. The final reviewer confirms. |
| TASK-DLV-09/AC3 | No tagged test. Shown by the diff of step 1 of `### refine` in `template/playbooks/define.md` ("with no branch on origin" becomes "with no branch on the configured remote", no `origin` left in the sentence) and of the guard row (line 40) of the table in `template/CONTRIBUTING.md` (`git push [-u] <remote> <branch>`, the clause that `<remote>` is the `remote` of `kitchen.yml` and `origin` when it is not set, and `remote.<remote>.push` and `remote.<remote>.mirror`). The final reviewer confirms. |
| TASK-DLV-09/AC4 | No tagged test. Shown by a command: in each of the four changed `template/` files, the new text with `<remote>` replaced by `origin` and the four clauses of AC1, AC2, AC3 removed equals the text at `origin/main` (`git show origin/main:<file>`), so `diff` prints only the lines of those clauses and the reworded `--refine` clause. The output is pasted under Checks. The final reviewer confirms. |
| TASK-DLV-09/AC5 | No tagged test and no `gate red`: the behavior is already in `template/scripts/deliver.py` (SPK-DLV-07 checked it with `remote: upstream` on 2026-12-21; DEC-DLV-06 accepted a proof that is not a failing test). Shown by the output of `python3 scripts/deliver.py next` run in a throwaway project (outside the repository, made with `tests/helpers/kitchen_project.py`) whose `kitchen.yml` has `remote: upstream`, one case per reason: a ticket with `assignee_type: human` (`WAIT <ID>: assigned to a person`); a ticket with an unfinished blocker; a ticket whose branch is held by an open change request (a project on the GitHub host with the fake `gh` of `tests/fakes/fake_cli.py`, as `tests/test_deliver.py` uses; a bare project is on the manual host, where only pushed branches hold a ticket); a ticket whose branch is pushed only to a local bare `upstream` (WAIT, held) and one pushed only to a local bare `origin` (offered, nothing held); and an in-progress ticket whose branch is pushed only to the local bare `origin` (so `WAIT <ID>: in-progress with no branch` shows both the reason and that a branch pushed only to another remote holds nothing). The output is pasted under Checks. What stays untested is `next` with `remote: upstream` itself (the Note of the ticket says so). The final reviewer confirms. |
| TASK-DLV-09/AC6 | No tagged test. Shown by the diff of the "## Picking" block of `template/playbooks/deliver.md` (`git fetch <remote>` then `python3 scripts/deliver.py next`), and by the unchanged sentences below it ("Never pick by your own judgment over the script's order. If you think the order is wrong, say so and ask.") which already say to take the `NEXT` ticket. The final reviewer confirms. |
| TASK-DLV-09/AC7 | No tagged test. Shown by the diff of step 8 of `template/playbooks/deliver.md` (`git fetch <remote>` and `git merge <remote>/<default>`, each in a call of its own), and by the unchanged sentences below the blocks, which already say `deliver.py check` runs in a separate call, must pass in full, and that user-facing work is tried as a user would and what was seen noted. The final reviewer confirms. |
| TASK-DLV-09/AC8 | No tagged test. Shown by `python3 init.py update --source . --yes` refreshing the root copies, then `diff -r template/playbooks playbooks` and `diff template/CONTRIBUTING.md CONTRIBUTING.md` printing nothing; `git status` after the update shows no framework file touched but `playbooks/deliver.md`, `playbooks/review.md`, `playbooks/define.md`, `CONTRIBUTING.md`, and `kitchen.lock`. The final reviewer confirms. |

This is an untestable task in the sense of `playbooks/deliver.md` "Tasks": every criterion is about text, or (AC5) about behavior that already exists, so step 6 (tests first, `gate red`, the freeze) is skipped, and each row says how its criterion is shown.

Files to add or change: `template/playbooks/deliver.md`, `template/playbooks/review.md`, `template/playbooks/define.md`, `template/CONTRIBUTING.md`; their root copies `playbooks/deliver.md`, `playbooks/review.md`, `playbooks/define.md`, `CONTRIBUTING.md`, and `kitchen.lock` (refreshed only by `init.py update --source .`); `CHANGELOG.md` (one entry under `## Unreleased`, "Changed"); the ticket file; `docs/decision-log.md`; the delivery record. Done tickets, edited as `playbooks/deliver.md` step 10 ("Replaced criteria") allows: US-DLV-01 (AC4), US-DLV-23 (AC2), US-DLV-26 (AC2), US-DLV-33 (AC1), each crossed out as `- AC<n>: (removed 2026-12-24, replaced by TASK-DLV-09)`; and the references to them in the bodies of US-DLV-46 (its Note) and SPK-DLV-07 (its Context), repointed: US-DLV-01/AC4 to TASK-DLV-09/AC5, US-DLV-23/AC2 to TASK-DLV-09/AC6, US-DLV-26/AC2 to TASK-DLV-09/AC7, and US-DLV-33/AC1 to TASK-DLV-09/AC2. Each of those four is held in full by the one criterion named (AC5 restates all four reasons `next` waits on, AC6 the fetch, `next`, and taking `NEXT`, AC7 the fetch, merge, check, and trying it, AC2 the fresh context, the inputs, and the range), so the repoint needs no further yes. `grep -rnE 'US-DLV-(01/AC4|23/AC2|26/AC2|33/AC1)([^0-9]|$)' backlog` before the edit lists, outside `delivery/`, only those two tickets and this ticket's own `replaces:` line (the records under `delivery/`, `backlog/delivery/docs-refine-remote-stories.md` and `backlog/GRD-guard/delivery/US-GRD-20.md` among them, are history and are not edited).

Data changes: none. Interfaces: none (no script, no command). User-visible parts: the new texts, chosen here as wording a criterion requires: the sentence of AC1 ("`<remote>` is the `remote` of `kitchen.yml`, and `origin` when the key is not set (CONF-R30)"), the clause of AC2 in `review.md`, the reworded `--refine` clause ("no branch on the configured remote"), and the clause of the CONTRIBUTING row; they are listed under Decisions and in the decision-log entry.

Constrained by: no accepted ADR (`docs/architecture/` holds only its README); CONF-R34, DEF-R55, DLV-R01, DLV-R30, DLV-R34, DLV-R41, GRD-R42, GRD-R46 are the cited requirements. Related DECs: DEC-DLV-06 (done, option (a): AC5 restates US-DLV-01 AC4 and is shown by the output of `next`, not by a failing test), DEC-CONF-04 (done, the setting's name). No open DEC applies.

## Gaps found

- None

## Decisions

- The wording the criteria require and do not name: the sentence that defines `<remote>` in "Picking", the `--refine` clause ("on the configured remote"), and the clause in the CONTRIBUTING row ("where `<remote>` is the `remote` of `kitchen.yml` (`origin` when it is not set),"); the clause in `review.md` is the criterion's own words. Chosen here. Log: TASK-DLV-09 delivered: the playbooks and the contributing guide use the configured remote
- Crossed out US-DLV-01 AC4, US-DLV-23 AC2, US-DLV-26 AC2, and US-DLV-33 AC1 as `(removed 2026-12-24, replaced by TASK-DLV-09)`; each is held in full by one criterion of this ticket (AC5, AC6, AC7, AC2). Log: TASK-DLV-09 delivered: the playbooks and the contributing guide use the configured remote
- Repointed in US-DLV-46 (its Note): US-DLV-01/AC4 to TASK-DLV-09/AC5, US-DLV-23/AC2 to TASK-DLV-09/AC6, and US-DLV-26/AC2 to TASK-DLV-09/AC7; no other change to the ticket. Log: TASK-DLV-09 delivered: the playbooks and the contributing guide use the configured remote
- Repointed in SPK-DLV-07 (its Context): US-DLV-01/AC4 to TASK-DLV-09/AC5, US-DLV-23/AC2 to TASK-DLV-09/AC6, US-DLV-26/AC2 to TASK-DLV-09/AC7, and US-DLV-33/AC1 to TASK-DLV-09/AC2; no other change to the ticket. Log: TASK-DLV-09 delivered: the playbooks and the contributing guide use the configured remote

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL: 0, WARNING: 0, SUGGESTION: 3.

- SUGGESTION (AC5 row): make the in-progress case a ticket whose branch is pushed only to the local bare `origin`, so one case shows both the reason and that a branch pushed to another remote holds nothing. Done: the row says so, and the demonstration below has that case (US-PAY-06).
- SUGGESTION (Plan, user-visible parts): list the new texts and the four repoints under Decisions, the repoints as bullets ending `Log: <entry title>`. Done: the bullets above.
- SUGGESTION (Plan, replaced criteria): name the delivery records the grep also finds. Done: the paragraph says "outside `delivery/`" and names `backlog/delivery/docs-refine-remote-stories.md` and `backlog/GRD-guard/delivery/US-GRD-20.md`.

Tests review: not run (an untestable task: step 6 is skipped as the playbook's Tasks variant says, so there are no tests to review).

Final review (`diff` mode, `origin/main...HEAD`): AC1, AC2, AC3, AC4, AC6, AC7, and AC8 met; AC5 is shown by the output of `next` and has no diff, as the plan says; no CRITICAL, no WARNING. One SUGGESTION: the step 10 work (the `CHANGELOG.md` entry, the four crossed-out criteria, the repoints, the decision-log entry, the ticket `done`, and the record) was not in the diff yet, since it follows the review. Done in the capture step: all of it is in this change request, and `backlog_check.py` exits 0. The review's closing lines:

Reviewed commit: f9368a8105e89bee0ec4f6faa1f56da0b598afdf
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (622 passed; backlog check, the four scripts' self-tests, and the full test run), run on the reviewed commit `f9368a8` and again after the capture edits (backlog, `CHANGELOG.md`, `docs/decision-log.md`).
- `gate red`: not run (an untestable task, no tagged tests).
- `python3 scripts/backlog_check.py`: exit 0 with the four criteria crossed out, the references repointed, and the ticket `done`.
- AC8: `python3 init.py update --source . --yes` replaced `CONTRIBUTING.md`, `playbooks/define.md`, `playbooks/deliver.md`, and `playbooks/review.md`; `diff -r template/playbooks playbooks` and `diff template/CONTRIBUTING.md CONTRIBUTING.md` print nothing; `git status` showed no other framework file touched but `kitchen.lock`; `doctor` passed.
- AC1: `grep -nw origin template/playbooks/deliver.md` finds one line, the sentence that says what `<remote>` is (line 31).
- AC4: a script put `origin` back for `<remote>`, removed the three added clauses (the `<remote>` sentence in `deliver.md`, the clause in `review.md`, the clause in the CONTRIBUTING row), and undid the `--refine` rewording; each of the four `template/` files then equals `git show origin/main:<file>`:

  ```
  template/playbooks/deliver.md IDENTICAL
  template/playbooks/review.md IDENTICAL
  template/playbooks/define.md IDENTICAL
  template/CONTRIBUTING.md IDENTICAL
  AC4 PASS
  ```

- AC5: `deliver.py next` in a throwaway project (the test helpers, the fake `gh`, a local bare `origin` and a local bare `upstream`) whose `kitchen.yml` has `host: "github"` and `remote: "upstream"` (`kitchen_lib.py --config` prints `remote: 'upstream'`). US-PAY-03's branch is held by an open change request, US-PAY-04's is pushed only to `upstream`, US-PAY-05's and US-PAY-06's only to `origin`, US-PAY-01 is `assignee_type: human`, US-PAY-02 is blocked by US-PAY-09, US-PAY-06 and US-PAY-07 are in-progress:

  ```
  NEXT US-PAY-09 (Fixture ticket) branch `us-pay-09-free`
  READY US-PAY-05 (Fixture ticket)
  WAIT US-PAY-01: assigned to a person
  WAIT US-PAY-02: blocked by US-PAY-09
  WAIT US-PAY-03: branch `us-pay-03-open-cr` is taken (open change request or pushed branch)
  WAIT US-PAY-04: branch `us-pay-04-on-upstream` is taken (open change request or pushed branch)
  WAIT US-PAY-06: in-progress with no branch: ask who holds it
  WAIT US-PAY-07: in-progress with no branch: ask who holds it
  ```

  One case per reason: assigned to a person, an unfinished blocker, a branch held by an open change request, a branch pushed to the configured remote (held), a branch pushed only to `origin` (US-PAY-05 is offered, US-PAY-06 waits as in-progress with no branch), and in-progress with no such branch.
