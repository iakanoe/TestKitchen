# Delivery record: US-DEF-36

- Branch: `us-def-36-check-refine-branches-on-the-configured-remote`
- Ticket: US-DEF-36
- Change request: #88 https://github.com/iakanoe/TestKitchen/pull/88

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DEF-36 Check refine branches on the configured remote (requirements DEF-R55, CONF-R34). Status: `ready`.

## Plan

Every test runs the real `backlog_check.py --refine` as a subprocess in a throwaway project (the helpers of `tests/helpers/kitchen_project.py`) that has two bare remotes, `origin` and `upstream`, holding different branches, so a check that still reads `origin` gives the wrong answer. The new file is `tests/test_def_refine_configured_remote.py`; tests are tagged `us_def_36_acN`. The tickets are `in-progress` stories (and one task and one spike) whose branch is the file name without `.md`, lowercased.

| Criterion | Tests |
| --- | --- |
| US-DEF-36/AC1 | `remote: upstream`; a story, a task, and a spike `in-progress`; their branches are on `origin` only, then on neither remote: each is listed as ``in-progress, but branch `x` is not on upstream``, none as "not on origin", exit 0, no warning. A ticket that is `ready` or `done` is never listed for its branch. |
| US-DEF-36/AC2 | The same ticket, with its branch on `origin` only (listed), then pushed to `upstream` (no longer listed, though `origin` still lacks or has it), exit 0. Another ticket still not on `upstream` stays listed, so only the pushed one drops. |
| US-DEF-36/AC3 | `remote: upstream` and `upstream` exists but its URL points to a missing repository (`origin` stays readable, so its branches must not stand in): the output has a `WARN` line naming `upstream` and saying the branches were not checked, no "in-progress, but branch" line, the other findings (a draft ticket with no release slice while releases are on) are still listed, exit 0. The same with no `remote` key and an unreadable `origin`: the `WARN` line names `origin`. |
| US-DEF-36/AC4 | No `remote` key, `upstream` present: a ticket whose branch is on `upstream` only is listed naming `origin` and stops being listed once the branch is pushed to `origin`. Because this default already holds on the current code and `gate red` needs a failing test, the same test also sets `remote: upstream` on the same project and expects the ticket no longer listed (a contrast that fails before the change, the pattern of the decision log entry "Unchanged-behavior criteria get a boundary test"). |
| US-DEF-36/AC5 | `remote: upstream` and no remote named `upstream` (`origin` exists and holds the branches): every `in-progress` ticket is listed as not on `upstream`, no `WARN` line, exit 0. The same in a git repository with no remote at all and in a folder that is not a git repository (`Project(git=False)`), with `remote: upstream`; and with no `remote` key and no `origin`: every ticket listed naming the remote, no warning. |

Files to change: `template/scripts/backlog_check.py` (`refine` names `bl.cfg.remote` in its line; the lister `origin_branches(root)` becomes `remote_branches(root, cfg)` and builds `hosts.Host(root, cfg)` so it reads the configured remote, and its docstring says so; the `("origin", …)` warning label becomes the configured remote; the script's self-test, which has no git, gains a check that calls `refine(bl, set())` on a configuration with `remote: upstream` and an `in-progress` ticket, and expects the line to name `upstream`), `template/scripts/hosts.py` (only the docstring of `Host.remote`, which says `backlog_check.py` still builds a host with no configuration; no code changes there), the root copies `scripts/backlog_check.py` and `scripts/hosts.py` and `kitchen.lock` through `python3 init.py update --source . --yes` in a separate `chore:` commit, `tests/test_def_refine_configured_remote.py` (new), `CHANGELOG.md` (a new Changed entry, and the US-HOST-15 entry's parenthesis "`backlog_check.py --refine` still builds one for its in-progress branch check" reworded to say the check now reads the configured remote, since both entries ship together), `docs/decision-log.md`, and the done ticket `US-DEF-16` (AC6 crossed out as replaced by this ticket). The existing `--refine` test in `tests/test_backlog_check.py` (`test_refine`) asserts the line for a project with no `remote` key, which keeps its text, so it is not changed.

Data changes: none. Interfaces: `python3 scripts/backlog_check.py --refine`, run by anyone; no new interface. User-visible parts: the `REFINE` line now reads ``in-progress, but branch `x` is not on <remote>`` and the warning label is the remote's name (`WARN  <remote>: branches not checked: …`); with no `remote` key both read `origin`, as before.

Constrained by: no accepted ADR is listed by `deliver.py context`. DEC-CONF-04 (Name of the git remote): done, option (b). No open DEC applies (the open ones are DEC-DLV-06, which is about `deliver.py next`, and the spikes). Related: US-HOST-15 (done; the configured remote's pushed branches), US-CONF-19 (done), US-DEF-16 (done; AC6 is replaced here).

## Gaps found

- None

## Decisions

- The lister is renamed `remote_branches(root, cfg)` and builds the host from the loaded configuration; the warning keeps its text after a label that is now the configured remote; the `Host.remote` docstring and the CHANGELOG sentence that said `--refine` still builds a host with no configuration are updated; the self-test checks the line with no git; `test_refine` is not changed. Log: US-DEF-36 refine checks branches on the configured remote

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (CRITICAL: 0, WARNING: 2, SUGGESTION: 2):

- WARNING, the `Host.remote` docstring in `template/scripts/hosts.py` says `backlog_check.py` still builds a host with no configuration and becomes false: fixed. The plan now lists `hosts.py` (docstring only) and its root copy.
- WARNING, the plan said the US-HOST-15 CHANGELOG sentence about `--refine` "stays true", but both entries ship together and it would be wrong: fixed. The plan now rewords that sentence.
- SUGGESTION, "a folder with no remote at all" was ambiguous: taken. AC5 now names a git repository with no remote and a folder that is not a git repository.
- SUGGESTION, say how the self-test checks the line without git: taken. The plan says it calls `refine(bl, set())` on a configuration with `remote: upstream`.

**Tests review** (CRITICAL: 0, WARNING: 0, SUGGESTION: 2):

- SUGGESTION, the AC3 tests pinned the whole warning text `WARN  <remote>: branches not checked:`, though the criterion says only a warning naming the remote: taken. They check the `WARN  <remote>:` prefix.
- SUGGESTION, the AC4 test held four steps, so an early failure hides the later ones: taken. It is split in three tests; the one that flips `remote: upstream` is the contrast `gate red` needs.

**Final review** (diff `origin/main...HEAD`): no finding of any kind. It confirmed the five criteria are implemented and tested, the frozen tests are unchanged since the freeze commit, the root and `template/` copies are identical, and that the delivery record, decision-log entry, and crossing out of US-DEF-16/AC6 (written at capture, after the reviewed commit) were outside its range.

Reviewed commit: 35b16aadb13198ec49fa86520a326456110b83d0
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS (583 passed, the four scripts' self-tests PASS), run on the head before the capture commit (which changes only `backlog/` and `docs/`).
- `python3 scripts/backlog_check.py`: exit 0, 0 errors, after capture.
- `gate red` before implementing: PASS. 14 tests tagged `us_def_36_ac1` to `ac5`; 10 failed for the missing behavior and 4 passed (the no-key AC3 and AC5 cases, and the two AC4 tests that describe the default that already held), and every criterion had at least one failing test.
- By hand: `python3 scripts/backlog_check.py --refine` in this repository, with `remote` unset, ran and exited 0; the tests exercise `remote: upstream`, an unreadable remote, a missing remote, and no git.
