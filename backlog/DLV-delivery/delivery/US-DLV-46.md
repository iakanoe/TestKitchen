# Delivery record: US-DLV-46

- Branch: `us-dlv-46-use-the-configured-remote-in-the-gates-and-status`
- Ticket: US-DLV-46
- Change request: #91 https://github.com/iakanoe/TestKitchen/pull/91

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-46 Use the configured remote in the gates and status (requirements DLV-R72, DLV-R73, DLV-R74, CONF-R34). Status: `ready`.

## Plan

Every test runs the real `deliver.py` as a subprocess in a throwaway project (the helpers of `tests/helpers/kitchen_project.py`) that has two bare remotes, `origin` and `upstream`, in different states, and `remote: upstream` in `kitchen.yml`, so a script that still reads `origin` gives the wrong answer. The default case (no `remote` key) runs once besides, with `upstream` present and different. The new file is `tests/test_dlv_configured_remote.py`; tests are tagged `us_dlv_46_acN`. A change request is built the way the workflow builds it: a pushed ticket branch with a freeze commit, an implementation commit, and a committed delivery record; the host is the fake `gh` of `tests/fakes`.

| Criterion | Tests |
| --- | --- |
| US-DLV-46/AC1 | Where the base is: with `remote: upstream`, a non-ticket change request (`docs/` branch) that changes `src/a.py`, `upstream/main` before the change and `origin/main` already holding it. `gate pr --body-file` (no `--base`) must report the change to `src/a.py` (measured from `upstream/main`, not `origin/main`); the same with `--from-record`. `gate merge` on a ticket branch whose `origin/main` equals the branch head (a hard-coded `origin` base finds no freeze commit and fails) passes with `PASS merge 7`, because it measures from `upstream/main`. Fallback: no `upstream` remote, `origin/main` present: `gate pr` prints `NOTE upstream/main does not exist: measuring from the local main branch`, exits 0, and never prints `origin/main`. Neither exists (the local `main` renamed): exit 1 with `upstream/main` and `--base=<rev>` in the message, never `origin/main`. With `--base=<rev>` given the base is used as it is. Which checkout's `remote`: `kitchen.yml` of the checkout says `remote: upstream` as an uncommitted edit while the committed `kitchen.yml` (the `--head` revision's) has no `remote` key: `gate pr` still measures from `upstream/main` (the base is chosen before the revision is read, and the checkout is the one the person runs the gate in). `gate merge` where `upstream/main` never existed (no `upstream` remote, `origin/main` present): fails (exit 1) with `upstream/main` in a message, never `origin/main`, with no traceback; the local `main` serves as the base with the NOTE (as for `gate pr`), and the failures of AC2 and AC3 are the verdict. The default case: no `remote` key, `origin` base is used, with the same NOTE and failure naming `origin/main`. |
| US-DLV-46/AC2 | `gate merge` with `remote: upstream` where `upstream/main` moved on and `origin/main` did not: fails with `the branch is behind upstream/main: merge it in, push, and wait for the check`, and the other way round (`origin/main` moved on, `upstream/main` did not) passes, so `origin` is never consulted. The default case: no `remote` key, `origin/main` moved on, fails naming `origin/main`. |
| US-DLV-46/AC3 | `gate merge` with `remote: upstream` and `upstream` unreadable (its URL points to a missing repository, `origin` stays readable): fails with `could not fetch upstream/main, so cannot tell whether the branch is up to date with upstream/main`. The default case: no `remote` key and an unreadable `origin`: the message names `origin/main`. |
| US-DLV-46/AC4 | `gate merge` with `remote: upstream` and the host reporting `CONFLICTING`: the failure keeps `cannot be merged (CONFLICTING)` and ends `merge upstream/main into the branch, push, and wait for the check`. The default case names `origin/main`. `merge_failures` keeps working when called with three arguments (the existing unit test). |
| US-DLV-46/AC5 | `status` with `remote: upstream` and an `in-progress` ticket whose branch is on `upstream` (last fetch) shows `on upstream`; one whose branch is on `origin` only shows `not on upstream`; never `on origin`. These assertions sit in tagged AC5 tests that also check the remote name, so the first failing test is the missing behavior. A blocked ticket shows `blocked by <ID>` for each unfinished blocker (a done blocker is not listed), and an open decision and an open spike appear under OPEN DECISIONS AND SPIKES with their status while a done and a deferred one do not. The default case: no `remote` key shows `on origin` / `not on origin` for a branch pushed to `origin` only or to `upstream` only. |
| US-DLV-46/AC6 | `status` with `remote: upstream`, host `github`: a ready ticket claimed by an open change request, and one whose branch is pushed to `upstream`, are not listed under READY, one pushed to `origin` only still is (it is not claimed on the configured remote), and the order is `next`'s. Host unreadable (the fake `gh` exits 1): the line `NOTE claimed branches read from the last fetch: …` is printed and the ticket whose branch is in `refs/remotes/upstream/` is left out of READY while one on `origin` only stays. A configured remote that cannot be listed (manual host, unreadable `upstream`): the same NOTE, and the claim comes from the last fetch of `upstream`. The default case: no `remote` key reads `origin`. |

Files to change: `tests/test_dlv_configured_remote.py` (new); `template/scripts/deliver.py` (the usage text and docstrings that name `origin`; `default_base` takes the remote from the loaded configuration and its NOTE, failure, and docstring name it; `gate_merge` measures from `default_base` (so `<remote>/<default>`, else the local default branch with the NOTE, else a failure naming `<remote>/<default>`, never a traceback), fetches `<remote>`, and names `<remote>` in the behind and fetch failures; `merge_failures` takes a `remote` argument (default `origin`, so its existing callers and tests keep working) for the cannot-be-merged message; `origin_tracking` becomes `remote_tracking(p)` and reads `refs/remotes/<remote>/`; `status` prints `on <remote>` / `not on <remote>` and its fallback NOTE keeps its text); `template/scripts/kitchen_lib.py` (only the docstring of `default_branch`, which says US-DLV-46 owns reading the revision's `remote`: it now says the gates read the checkout's); the root copies `scripts/deliver.py`, `scripts/kitchen_lib.py`, and `kitchen.lock` through `python3 init.py update --source . --yes` in a separate `chore:` commit; `guide/hosts.md` line 42 (the gate's "behind `<remote>/<default>`"); `CHANGELOG.md` (a new Changed entry); `docs/decision-log.md`; and the done tickets US-DLV-15 (AC3), US-DLV-17 (AC2, AC6), and US-DLV-20 (AC2, AC3), each crossed out as replaced by this ticket, with every reference to them in the done tickets repointed as `playbooks/deliver.md` step 10 says. The existing tests that pin `origin` text with no `remote` key (`tests/test_deliver.py`) keep their text and are not changed.

Data changes: none. Interfaces: `deliver.py gate pr`, `gate merge`, and `status`, run by anyone, plus the module functions `default_base(p)`, `merge_failures(cr, head, default, word, remote)`, and `remote_tracking(p)`; no new command or option. User-visible parts: `NOTE <remote>/<default> does not exist: measuring from the local <default> branch`; `neither <remote>/<default> nor a local <default> branch exists: pass --base=<rev>`; `the branch is behind <remote>/<default>: merge it in, push, and wait for the check`; `could not fetch <remote>/<default>, so cannot tell whether the branch is up to date with <remote>/<default>`; `merge <remote>/<default> into the branch, push, and wait for the check`; `on <remote>` and `not on <remote>` in IN PROGRESS. With no `remote` key every one reads `origin`, as before.

Constrained by: no accepted ADR is listed by `deliver.py context`. DEC-CONF-04 (Name of the git remote): done, option (b). No open DEC applies: DEC-DLV-06 (draft) is about `deliver.py next` and its WAIT line, which this change does not touch (`status` shares `plan_next` with `next`, and `plan_next` is unchanged); the other open items are spikes. Related: US-CONF-19, US-CONF-20, US-HOST-15, TASK-DLV-08 (all done).

## Gaps found

- The Notes of US-CONF-21 (draft) say US-DLV-46 would make the gates read the revision's `remote`, but no criterion of this story asks for it and the gates read the checkout's; whether a gate that judges `--head=<rev>` should read `<rev>`'s `remote` is for a person to settle in US-CONF-21, which now carries a note saying so.

## Decisions

- The gates read the `remote` of the checkout's `kitchen.yml`, not of the `--head` revision: the base is chosen before the revision is read, `gate merge` requires a clean checkout of the head, and `kitchen_lib.default_branch` already reads the checkout. `gate merge` takes its base from `default_base`, so AC1's fallback and failure apply to it. Log: US-DLV-46 the gates and status use the configured remote
- `merge_failures` takes the remote as an optional fifth argument that defaults to `origin`, so the three-argument calls of the existing `tests/test_deliver.py` keep working; the one real caller passes the configured remote. Log: US-DLV-46 the gates and status use the configured remote
- The fetch failure of `gate merge` now ends `up to date with <remote>/<default>` (AC3), and `status` prints `on <remote>` / `not on <remote>` (AC5); the fallback NOTE keeps its text. Log: US-DLV-46 the gates and status use the configured remote
- Replaced criteria, crossed out as `(removed 2026-12-22, replaced by US-DLV-46)`: US-DLV-15/AC3, US-DLV-17/AC2, US-DLV-17/AC6, US-DLV-20/AC2, and US-DLV-20/AC3. Log: US-DLV-46 the gates and status use the configured remote
- Repoint in US-HOST-13: `US-DLV-20/AC2` becomes `US-DLV-46/AC6`, the one live criterion that restates the whole replaced criterion; no other change to the ticket. Log: US-DLV-46 the gates and status use the configured remote
- Repoint in TASK-DLV-08: `US-DLV-20/AC2` becomes `US-DLV-46/AC6`, as above; no other change to the ticket. Log: US-DLV-46 the gates and status use the configured remote

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (CRITICAL: 0, WARNING: 2, SUGGESTION: 2):

- WARNING, the plan chose the checkout's `remote` over the `--head` revision's without listing it as a decision: fixed. It is listed under Decisions with a log entry, and a test pins it (an uncommitted `remote: upstream` in the checkout, none in the committed `kitchen.yml`).
- WARNING, `gate merge` passed a fixed base and never reached AC1's fallback and failure: fixed. The plan has `gate merge` take its base from `default_base`, with a test where the remote never existed (a failure naming it, no traceback).
- SUGGESTION, `Constrained by` named DEC-DLV-06 without its status and without saying `next` is untouched: taken.
- SUGGESTION, keep the AC5 assertions together so the red failure is the missing behavior: taken. The blocked and open lists sit in an AC5 test that also checks `on upstream`.

**Tests review** (CRITICAL: 0, WARNING: 0, SUGGESTION: 3):

- SUGGESTION, the explicit `--base` test is tagged AC1 though AC1 begins "Given no `--base`" and it passes before the change: taken. A comment says it guards the `--base` path.
- SUGGESTION, no `gate merge` test for "neither the remote's default branch nor a local one exists": taken. A test removes both and expects the failure naming `upstream/main` and `--base=<rev>`.
- SUGGESTION, a comment for why the "never existed" test expects the NOTE after the fetch failure: taken.

**Final review** (diff `origin/main...HEAD`): all six criteria are implemented and tested; the frozen tests are unchanged; `template/scripts` and `scripts` are identical. It reported two WARNINGs about capture that was not yet written (the decision-log entry the code comments cite, and the five replaced criteria still live): both done in the capture commit, after the reviewed commit. One SUGGESTION, make `merge_failures`'s `remote` argument required once the existing callers are updated: noted in the decision-log entry, not filed.

Reviewed commit: a7e46860e3d9e571eff48bbf9d7f9f338f5b4f91
CRITICAL: 0, WARNING: 2, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (610 passed, the four scripts' self-tests PASS), run on the head `ea18af2`, before the docs and capture commits (which change only `CHANGELOG.md`, `guide/`, `backlog/`, and `docs/`).
- `python3 scripts/backlog_check.py`: exit 0, 0 errors, after capture.
- `gate red` before implementing: PASS. 27 tests tagged `us_dlv_46_ac1` to `ac6`; 18 failed for the missing behavior and 9 passed (seven default-case tests, the explicit `--base` test, and the host-readable READY list, all guards of behavior that already held), and every criterion had at least one failing test.
- By hand: `python3 scripts/deliver.py status` in this repository, with `remote` unset, printed `on origin` for this branch; the tests exercise `remote: upstream`, an unreadable remote, a remote that never existed, and no base at all.
