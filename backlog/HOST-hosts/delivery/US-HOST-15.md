# Delivery record: US-HOST-15

- Branch: `us-host-15-list-the-branches-pushed-to-the-configured-remote`
- Ticket: US-HOST-15
- Change request: #84

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-HOST-15 List the branches pushed to the configured remote (requirements HOST-R28, HOST-R29, HOST-R04, HOST-R05, CONF-R34). Status: `done`.

## Plan

All new tests are in `tests/test_host_configured_remote.py`. Each builds a throwaway project (`tests/helpers/kitchen_project.py`, a bare local `origin`, no network), adds a second bare remote named `upstream` holding different branches than `origin`, and calls the adapter through `hosts.get_host(cfg, root)`, as the scripts do. `gh` and `glab` are the fakes of `tests/fakes/fake_cli.py`. Every test that names a remote runs with `remote: upstream` while `origin` is also present with different branches, so a hard-coded `origin` fails it; the default (no `remote` key) runs once beside it. Tests are tagged `us_host_15_acN`.

| Criterion | Tests |
| --- | --- |
| US-HOST-15/AC1 | Allowed: with `remote: upstream`, `GitHub.open_branches()` is the head branches `gh pr list --state open --json headRefName --limit 1000` returns plus the branches on `upstream` (and none of `origin`'s); the only host call is that one `gh pr list` command, with those arguments. Limit: a pull request head that is on no remote still counts, and a branch pushed without a pull request still counts; with no `remote` key the same listing adds `origin`'s branches (the default). |
| US-HOST-15/AC2 | Allowed: with `remote: upstream`, a first `glab mr list` page of 100 and a second page of 1 give the source branches of both pages plus `upstream`'s branches, and the calls are exactly pages 1 and 2 with `--per-page 100`. Limits: a full first page followed by an empty page stops after page 2; a first page of 99 (the "fewer than 100" boundary) is the only page read; a CLI that keeps returning full pages is read to page 50 and not further, and `upstream`'s branches are still in the result (the page limit of US-HOST-02/AC3 that AC2 cites); with no `remote` key the result adds `origin`'s branches. |
| US-HOST-15/AC3 | Allowed: the manual host with `remote: upstream` lists exactly `upstream`'s branches and the fake CLI log is empty (no host CLI called); with no `remote` key it lists `origin`'s. Denied: whatever `origin` holds, with `remote: upstream` the manual host's result never contains an `origin` branch, and the fake CLI log stays empty after the call (no host CLI called). `view` and `merge_argv` are HOST-R28 behavior already tested in `tests/test_hosts.py`, not repeated here. |
| US-HOST-15/AC4 | Denied: with `remote: upstream` and only `origin` present (with branches), `pushed_branches()` and the manual host's `open_branches()` are exactly the empty set, and the GitHub and GitLab hosts' `open_branches()` are exactly the head branches their fake CLI returns (the fixture's `origin` holds other branches, so a leak changes the set). Limit: with no `remote` key and `origin` removed the result is empty; a repository that is not a git repository (the ticket's note: a failing `git remote` call gives the empty set) is empty. |
| US-HOST-15/AC5 | Denied: with `remote: upstream` present but unreadable (its URL points to a missing path) while `origin` is readable, `pushed_branches()` and `open_branches()` on the manual, GitHub, and GitLab hosts (the fake CLI answering normally) each raise `HostError`, and the message names `upstream`; with no `remote` key and an unreadable `origin` the same. Not a guess: nothing is returned from `origin` in the first case. |
| US-HOST-15/AC6 | Allowed: with branches on both `origin` and `upstream`, `remote: upstream` returns only `upstream`'s, and no `remote` key returns only `origin`'s. Limit: a host built with no loaded configuration (`hosts.Host(root)` and `hosts.GitHub(root)`, `cfg=None`) lists `origin` and does not raise; `remote: upstream` read from a real `kitchen.yml` through `kitchen_lib.load_config` also works. |

Decided and logged (step 10, `docs/decision-log.md`), not tested beyond the name: the wording of the error. HOST-R29 says only that a HostError is raised; the delivery names the configured remote in it (`git ls-remote --heads <remote> failed: …`), and the test only checks that it names `upstream`.

Files to change: `tests/test_host_configured_remote.py` (new); `template/scripts/hosts.py` (`Host.pushed_branches` lists `git ls-remote --heads <remote>` for the configured remote, with `origin` when there is no loaded configuration; the module and method docstrings, the `Host` interface line, and the error text say the configured remote instead of `origin`); the root copy `scripts/hosts.py` and `kitchen.lock` through `python3 init.py update --source . --yes`, in a separate `chore:` commit; `guide/hosts.md` line 38 (the manual host's open branches are the branches pushed to the configured remote; line 42 belongs to US-DLV-46); `CHANGELOG.md` (a Changed entry); `docs/decision-log.md` (one entry at capture: the error wording, the `cfg=None` rule through one property, and the callers left on `origin`); `backlog/HOST-hosts/US-HOST-02-list-the-branches-open-change-requests-and-pushes-claim.md` (AC1, AC2, AC4, AC5, AC6 crossed out as replaced by this ticket; AC3 stays live). `GitHub.open_branches` and `GitLab.open_branches` already add `self.pushed_branches()`, so they need no edit. `deliver.py` (`next`, `status`) and the guard call `get_host(cfg, root)`, which gives the adapter the configuration, so they get the setting unchanged. `backlog_check.py`'s `origin_branches(root)` builds `hosts.Host(root)` without a configuration, so it keeps listing `origin` until US-DEF-36 (blocked by this ticket) gives it the configured remote; the change request says so. The `refs/remotes/origin/` read in `deliver.py` (`status` fallback) belongs to US-DLV-46.

Data changes: none. Interfaces: `Host.pushed_branches()` and `Host.open_branches()` keep their names and signatures; `get_host(cfg, root)` and `Host(root, cfg=None)` are unchanged. The configured remote is read as `self.cfg.remote` when `cfg` is not `None`, else `origin` (`kitchen_lib.DEFAULT_REMOTE`), through one small property so the rule lives in one place. Callers: `deliver.py`, the guard, and `backlog_check.py`. User-visible parts: the HostError text, `git ls-remote --heads <remote> failed: <git's message>`, with the configured remote's name where it said `origin`; `guide/hosts.md` and the changelog entry.

Constrained by: no accepted ADRs. Related DECs: DEC-CONF-04 (done, option (b)); no open DEC. Replaces US-HOST-02/AC1, AC2, AC4, AC5, AC6. HOST-R05 is `(observed in code)`, held for SPK-HOST-01; this ticket keeps its listing unchanged apart from the added remote.

## Gaps found

- None

## Decisions

- The error text for a configured remote that cannot be listed names it (`git ls-remote --heads <remote> failed: …`), the tests check only that the name appears, and the rule "the loaded configuration's `remote`, else `origin`" lives in one property, `Host.remote`. Log: US-HOST-15 the host adapters list the configured remote's branches

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL 0, WARNING 2, SUGGESTION 1. Taken: the AC3 row no longer tags the `NotSupported` and `merge_argv` assertions (HOST-R28 behavior, already tested) and its denied case is now the manual host never returning an `origin` branch and calling no CLI; the error wording is listed as a decision with a decision-log entry in the files to change; the AC4 row states the exact set each host returns. The plan was not rerun after these edits.

Tests review (`tests` mode): CRITICAL 0, WARNING 0, SUGGESTION 2. Taken: a test for a first page of 99 entries pins the "fewer than 100" boundary (added before the freeze, and `gate red` rerun). Kept on purpose: the AC5 tests assert that the HostError names the remote, a pin of the error wording beyond the criterion, which the ticket's note supports and the decision log records.

Diff review (`diff` mode): no findings. The reviewer ran the host tests, `backlog_check.py`, and the full suite (538 tests, OK), and read the diff against the six criteria, the ticket's notes, and the callers left on `origin`. It noted that the decision-log entry and the delivery record come after the review (step 10 and 11), as in earlier deliveries.

Reviewed commit: ee04de4443a389f92fe4cbcbcedd8ebb640708a2
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

`python3 scripts/deliver.py gate red US-HOST-15` before implementing: `PASS red: every live criterion of US-HOST-15 has a failing tagged test` (16 tests; 9 failed on the old code, each on a wrong set or a HostError not raised; the 7 that passed pin the unchanged default). `python3 scripts/deliver.py check` on the branch (main merged, already up to date): `PASS check` (538 passed). `python3 scripts/backlog_check.py`: exit 0. `python3 scripts/hosts.py --self-test`: `PASS self-test`. `python3 init.py update --source .` refreshed `scripts/hosts.py` and `kitchen.lock`, and `init.py doctor` passed all checks. By hand: not tried outside the tests, which build throwaway repositories with two bare remotes and fake `gh` and `glab`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
