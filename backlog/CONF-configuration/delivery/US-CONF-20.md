# Delivery record: US-CONF-20

- Branch: `us-conf-20-find-the-default-branch-on-the-configured-remote`
- Ticket: US-CONF-20
- Change request: #79 https://github.com/iakanoe/TestKitchen/pull/79

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-CONF-20 Find the default branch on the configured remote (requirements CONF-R33, CONF-R34). Status: `done`.

## Plan

All new tests are in `tests/test_conf_default_branch_remote.py`. Each one builds a throwaway git project (`tests/helpers/kitchen_project.py`, no network), sets the refs it needs with `git update-ref` and `git symbolic-ref`, and calls `kitchen_lib.default_branch(root)`. AC1 to AC4 run twice (each AC2 test also holds a competing `master`, so it proves `main` is found and not merely the fallback of AC4): with `remote` unset (the remote is `origin`, proving the default of US-CONF-19/AC1) and with `remote: upstream` (the refs are then under `refs/remotes/upstream/`, proving the setting).

| Criterion | Tests |
| --- | --- |
| US-CONF-20/AC1 | Allowed: `refs/remotes/<remote>/HEAD` points to `trunk` → `trunk`, even when a local `main` and `<remote>/main` exist (HEAD wins); a branch with a slash (`release/1`) is returned whole. Limit: with no `kitchen.yml` in the repository, `origin/HEAD` is used (CONF-R30 default). |
| US-CONF-20/AC2 | Allowed: no `<remote>/HEAD`, and `main` exists only as `<remote>/main` (the local branch is named `dev`) → `main`; `main` exists only as a local branch → `main`. Limit: `<remote>/trunk` exists without HEAD → still `main` (never guessed from other branches). |
| US-CONF-20/AC3 | Allowed: no `<remote>/HEAD`, no `main`, `master` only as `<remote>/master` → `master`; only as a local branch → `master`. Limits: `main` and `master` both exist → `main`; with `remote: upstream`, `origin/main` exists but `upstream/master` also does and there is no local `main` → `master` (a branch of another remote does not count). |
| US-CONF-20/AC4 | Allowed: no `<remote>/HEAD`, no `main`, no `master` (the local branch is `dev`, plus `<remote>/trunk`) → `main`. Limit: a repository with no remote at all and a local `dev` branch → `main`. |
| US-CONF-20/AC5 | Denied: `remote: upstream`, `origin/HEAD` → `trunk`, no `upstream/HEAD`, no `main` or `master` anywhere → `main` (not `trunk`). Limit: the same with `remote` unset → `trunk`, so the answer changes only with the setting. |
| US-CONF-20/AC6 | Denied: `remote: upstream`, `master` only as `origin/master` (no `upstream/master`, no local `master`), no `main` → `main`. Limit: the same with `remote` unset → `master`. |

Not covered by a criterion and not tested here (a gap, see below): what the lookup does with an invalid `kitchen.yml`. A missing `kitchen.yml` uses `origin` (the ticket's note), tested as an AC1 limit; the invalid case is covered only by the loader's `--self-test`.

Files to change: `tests/test_conf_default_branch_remote.py` (new); `template/scripts/kitchen_lib.py` (`default_branch` takes the remote from the loaded configuration, and its docstring says so; the self-test gets a case); the root copy `scripts/kitchen_lib.py` and `kitchen.lock` through `python3 init.py update --source . --yes`; `guide/configuration.md` (the sentence that states the order); `CHANGELOG.md` (a Changed entry); `backlog/CONF-configuration/US-CONF-06-find-the-default-branch.md` (AC1 to AC4 crossed out as replaced by this ticket, as `backlog/README.md` says; this needed US-DEF-37, delivered first). `deliver.py` and the guard call `kitchen_lib.default_branch(root)` and are not changed: the lookup reads the configured remote itself, so every caller gets it. Their other uses of `origin` (fetches, pushes, `refs/remotes/origin/<default>`) belong to US-HOST-15, US-GRD-20, US-GRD-21, and US-DLV-46.

Data changes: none. Interfaces: `kitchen_lib.default_branch(root)` keeps its signature (no new argument; a later story adds one if it needs it). It reads the working-tree `kitchen.yml` under `root` for `remote`. The gates in `deliver.py` that judge a revision (DLV-R48) also call it, so they get the checkout's `remote`, not the revision's; US-DLV-46 owns making the gates read the revision's configuration, and the change request says so. The `CHANGELOG.md` entry and the guide sentence say only that the default-branch lookup uses the configured remote, since fetches and pushes follow in US-HOST-15, US-GRD-20, US-GRD-21, and US-DLV-46. No user-visible text changes.

Constrained by: no accepted ADRs. Related DEC: DEC-CONF-04 (done, option (b)). Replaces US-CONF-06/AC1 to AC4.

## Gaps found

- US-CONF-21 (draft, filed in this change): no criterion says what the default-branch lookup does with a missing or invalid `kitchen.yml`. The delivery chose `origin` for a missing file and `ConfigError` for an invalid one; only the loader's self-test covers the second. Proposed criteria and an open question are in the draft.
- Crossing out all four criteria of US-CONF-06 left a done story with no live criterion, which `backlog_check.py` rejected. The person chose to define and deliver the fix first: DEF-R56, US-DEF-37 (delivered in PR #81), and the draft US-DEF-38 for a related check; this ticket waited for it.

## Decisions

- The lookup reads the remote itself, with its signature unchanged; no `kitchen.yml` means `origin`; an invalid `kitchen.yml` raises `ConfigError` (fail closed); the gates that judge a revision read the checkout's `remote` here (US-DLV-46 owns that). Log: US-CONF-20 the default-branch lookup reads the configured remote
- DEF-R56 and US-DEF-37 (the readiness exception that unblocked this ticket) were decided with the person before this delivery. Log: A fully replaced done story passes the readiness check

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL 1, WARNING 1, SUGGESTION 2. Taken: the optional `remote` argument of `default_branch` was dropped (no criterion needs it); the invalid-`kitchen.yml` behavior was listed as a decision; the gates reading the checkout's `remote` and the interim state (fetches and pushes still name `origin`) were stated in the plan, the changelog, and the guide. The plan review was not rerun after the argument was dropped.

Tests review (`tests` mode): CRITICAL 1, WARNING 1, SUGGESTION 1. Taken: the AC2 tests got a competing `master` so they prove `main` is found; the test that covers AC4 was retagged `ac4`; the untagged tests for invalid-`kitchen.yml` behavior were dropped because no criterion backs them, and the behavior is a gap (US-CONF-21).

Diff review (`diff` mode): no CRITICAL, one WARNING, one SUGGESTION. The WARNING: the test file's docstring calls the invalid-`kitchen.yml` behavior a gap while the plan had promised tests and called it a decision. Resolved by treating it as a gap everywhere: the plan, this description, the decision log, and the draft US-CONF-21. The test file is frozen and was not changed. The SUGGESTION (the missing-file test is tagged `ac1` though it comes from the ticket's note) is kept: the note supports it.

Reviewed commit: 614a004b37b16f5d6312133c0f854d6fdc7f7f9a
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

`python3 scripts/deliver.py gate red US-CONF-20` before implementing: `PASS red: every live criterion of US-CONF-20 has a failing tagged test` (16 tests; 8 failed on the old code). `python3 scripts/deliver.py check` on the merged branch: `PASS check` (522 passed). `python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings (decided DECs to revisit, the same count as before). `python3 scripts/kitchen_lib.py --self-test`: `PASS self-test`. `python3 init.py update --source . --dry-run`: nothing to change; the root copies equal `template/`. By hand: not tried outside the tests, which build throwaway repositories.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
