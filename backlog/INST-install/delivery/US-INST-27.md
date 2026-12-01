# Delivery record: US-INST-27

- Branch: `us-inst-27-report-a-broken-lock-version-or-options`
- Ticket: US-INST-27
- Change request: #47

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-INST-27 Report a broken lock version or options (requirements INST-R36). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-INST-27/AC1 | In `tests/test_init_lock_errors.py`, an install from a fake source, then the lock's `version` set to `main`, `1.2`, `1.2.3.4`, `1.2.x`, `v`, `""`, `" 1.2.3"`, `1.2.3\n`, and (not a string) `123` and `["1.2.3"]`: `init.py update` prints `error: kitchen.lock` … `Restore it from git history.` on standard error, no `Traceback`, exits 1, and writes nothing (the project tree is byte-for-byte unchanged). Not an error, as before: `1.2.3` and `v1.2.3` update normally (exit 0), the form `normalize_version` already accepts for `--version` |
| US-INST-27/AC2 | The lock with no `version` key (and with `"version": null`): the same error on standard error, exit 1, nothing written |
| US-INST-27/AC3 | The lock's `options` set to `"x"`, `[]`, `["host"]`, `7`, and `null` (anything that is not a table): the same error, no `Traceback`, exit 1, nothing written. Not an error: an `options` table, as written by an install, and a lock with no `options` key at all (the agent's choice, listed under Decisions: INST-R36 names a value that is not a table, and an absent key is read as an empty table, as before; `null` and `[]` were accepted before through `or {}` and are now refused, which the migration note says) |

Not criteria, kept so the fix stays narrow (no criterion tag; the tests are named `test_…_unchanged` or `test_doctor_…` so `gate red` and the test-debt report read them as untagged): `doctor` reports the same broken lock as `FAIL  kitchen.lock unreadable` with the same message, for a bad version, a missing version, and a non-table `options` (it ends in no traceback; before this ticket a string `options` made it fail with one); a lock with no `options` key still updates, and `doctor` still reads it; the other broken-lock errors are unchanged (`update` on a lock that is not valid JSON, or has no `files` table, still prints its own `error: kitchen.lock …` line and exits 1: US-INST-22/AC2); a missing lock still says Test Kitchen is not installed (exit 2).

Design: in `init.py`, `read_lock` (the one place that reads and checks the lock, used by `update` and `doctor`) gains two checks after the existing `files` check, each raising `Failure` with the same closing sentence as its neighbors: a `version` that is missing or not a string matching `v?\d+\.\d+\.\d+` (the pattern `normalize_version` uses; shared through a module-level compiled pattern, so the two cannot drift, and matched with `fullmatch` so `1.2.3\n` is refused) raises `kitchen.lock has no version, or its version is not X.Y.Z (got <value>). Restore it from git history.`; an `options` key whose value is not a dict raises `kitchen.lock's options is not a table. Restore it from git history.`. The Failure path already prints `error: <message>` on standard error without a traceback and exits 1 (US-INST-22). Because `doctor` calls `read_lock` too, a lock with such a version or options now makes doctor print `FAIL  kitchen.lock unreadable` with the same message, instead of a PASS or a traceback (a consequence of reading the lock in one place, and of INST-R36's "the same failure as other broken locks": doctor already reports those as `FAIL  kitchen.lock unreadable`; keeping the checks out of `read_lock` would leave doctor ending in a traceback on a string `options`; the choice is listed under Decisions).

Files: change `init.py`; add `tests/test_init_lock_errors.py`; `CHANGELOG.md` (a change and a migration note); `guide/install.md` if it lists what a broken lock reports (checked at step 9); `docs/decision-log.md` (the step-10 entry). `init.py` is not in `kitchen.lock`, so there is no reinstall. No data changes, no new interfaces, two new error texts.

Constrained by: no accepted ADR. DEC-INST-04 (done, option (a) as widened on 2026-11-26), US-INST-13 (done; a lock whose version is `X.Y.Z` or `vX.Y.Z` still updates as it records), US-INST-22 (done; the other lock errors and the exit codes stay).

## Gaps found

- None

## Decisions

- The checks live in `read_lock`, so `doctor` reports the same broken lock as `FAIL  kitchen.lock unreadable` (not a PASS or a traceback); a lock with no `options` key is still accepted (an absent key reads as an empty table), while `null` and `[]` are refused; the two error texts; JSON `null` counts as no version. Log: How US-INST-27 was delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (before the claim): CRITICAL 1, WARNING 3, SUGGESTION 2.
- CRITICAL, scope: the checks live in `read_lock`, which `doctor` also calls, so doctor's output changes; no criterion covers it, and Decisions said "None". Done: the doctor consequence is listed under Decisions (keeping the checks out of `read_lock` would leave doctor ending in a traceback on a string `options`) and covered by an untagged test.
- WARNING, `doctor` on `"options": "x"` was an unfiled gap if the fix were narrowed. Done: covered by the same decision and test.
- WARNING, the absent-`options` choice said "logged" while Decisions said "None". Done: listed under Decisions.
- WARNING, `null` and `[]` options were accepted before. Done: the CHANGELOG migration note says so.
- SUGGESTION, `fullmatch`. Done, stated in the plan and the code.
- SUGGESTION, name the untagged tests so they read as untagged. Done.

Tests review (before the freeze): CRITICAL 0, WARNING 1, SUGGESTION 3.
- WARNING, the untagged doctor test pins behavior no criterion names. Kept: it is the recorded decision above, with a comment in the test saying so.
- SUGGESTION, the other broken locks' regression test is untagged. Kept.
- SUGGESTION, `null` for `version` or `options` is not named by the ticket. Done: logged as readings.
- SUGGESTION, no `--yes` run of a broken lock. Done: one broken case per criterion is also run with `--yes`.

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 0, SUGGESTION 2.
- SUGGESTION, the decision-log entry (step 10). Done: "How US-INST-27 was delivered".
- SUGGESTION, `guide/install.md` says only that the lock must be readable. Unchanged, still true.

Reviewed commit: e8619242eabff4492391c05b2d2b59dbe367332f
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py gate red US-INST-27` before implementing: `PASS red: every live criterion of US-INST-27 has a failing tagged test` (the broken-lock tests failed with a traceback or an exit 2; the two "still updates" guards passed).
- `python3 scripts/deliver.py check`: `PASS check`, 427 passed in 116 s.
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, in a throwaway install: with the lock's version set to `main`, `python3 init.py update --yes` printed `error: kitchen.lock has no version, or its version is not X.Y.Z (got 'main'). Restore it from git history.` and exited 1, and `doctor` printed `FAIL  kitchen.lock unreadable` with the same message; with `options` set to 5, `update` printed `error: kitchen.lock has an 'options' value that is not a table. Restore it from git history.` and exited 1; no traceback.
