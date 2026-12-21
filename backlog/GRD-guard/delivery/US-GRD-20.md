# Delivery record: US-GRD-20

- Branch: `us-grd-20-push-only-through-the-configured-remote`
- Ticket: US-GRD-20
- Change request: #87

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-20 Push only through the configured remote (requirements GRD-R39, GRD-R46, GRD-R42, GRD-R44, CONF-R34). Status: `ready`.

## Plan

Every test runs the installed guard as Claude Code does (a subprocess fed the PreToolUse JSON, in a throwaway project with the real scripts, as `tests/test_guard.py` and `tests/test_guard_configured_remote_fetch.py` do), once with `remote` unset (the remote is `origin`, which proves the default) and once with `remote: upstream` (which proves the setting). The new file is `tests/test_guard_configured_remote_push.py`; tests are tagged `us_grd_20_acN`.

| Criterion | Tests |
| --- | --- |
| US-GRD-20/AC1 | Allowed: `git push <remote> <branch>`, `-u`, and `--set-upstream`, each alone and with each of `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, `--verbose` before the remote, between the remote and the branch, and after the branch, and with several options at once; from the project root and from a subfolder. Denied (the same calls, so the shape and not the remote is what changes): the same push naming the other remote. |
| US-GRD-20/AC2 | Denied, for both remotes: the default branch (`main`, `MAIN`, `+main`, and the `trunk` that `<remote>/HEAD` points to, in any case, with the branch named in the message, while `main` is then allowed); `feature:main`, `HEAD:refs/heads/main`, `:main`, `:`, `'a*'`, `'refs/heads/*:refs/heads/*'`, `HEAD`; the prefixes `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, and `<remote>/`, each also as a local branch that exists (so the prefix rule, not a missing branch, refuses it); a branch that does not exist; the other remote (`origin` while `remote: upstream`, and the reverse); several branches; no branch; a bare `git push`; `--all`, `--mirror`, `--no-verify`, `--follow-tags`. With `remote: my.remote`, the local branch `myXremote/x` is allowed and `my.remote/x` is denied. The push denial and the help line of denials of other kinds (a control character, an unterminated quote, `$`, a program outside the list, a subcommand outside the list, a run-time subcommand, a run-time program word, a merge with `--admin`, a merge by branch name, a push with `--no-verify`, a git alias that pushes) name `git push [-u] <remote> <branch>` and never `origin` when `remote: upstream`; with an invalid `kitchen.yml` the help line stays `origin`. |
| US-GRD-20/AC3 | With `remote.<remote>.push` set, and with `remote.<remote>.mirror` set, every push shape (plain, `-u`, `--dry-run`) is denied and the reason names `remote.<remote>.push` and never `remote.origin.push` when `remote: upstream`; once the setting is unset the same push goes through. The same setting on another remote (`remote.origin.*` while `remote: upstream`, and the reverse) denies nothing. With `remote: my.remote`, `remote.myXremote.push` denies nothing and `remote.my.remote.push` denies. |
| US-GRD-20/AC4 | The workflow's command blocks of steps 1, 5, 8, 11, and 12 and the check watch, written with `<remote>` (a pull of `<remote> <default>`, the commit and `git push -u <remote> <branch>`, the same push followed by `gh pr create --draft` or `glab mr create --draft`, `git fetch <remote>` then `git merge <remote>/<default>`, the record, `backlog_check.py --pr-body`, `gate pr`, then `git push <remote> <branch>`, the push followed by `gh pr edit`/`gh pr ready` and `glab mr update`, `gh pr checks --watch`) all go through, with `remote` unset and with `remote: upstream`. |

Files to change: `template/claude/hooks/guard.py` (the push rule, the branch pattern shared with the fetch rule, the push-setting check, the help line), its installed copy `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update --source .` in a separate `chore:` commit, `tests/test_guard_configured_remote_push.py` (new), `guide/agents.md` (the push rule, line 22), `CHANGELOG.md`, the four replaced criteria (US-GRD-03/AC1, AC2, AC4 and US-GRD-02/AC4), `docs/decision-log.md`, and a note in US-GRD-22 (its Notes list the guard comments this story also updates).

Data changes: none. Interfaces: the guard's decision for a Bash call that names a push; callers are Claude Code sessions and subagents; no new interface. User-visible parts: the guard's denial texts. The push denial becomes "Push one branch to `<remote>` by name: `git push [-u] <remote> <branch>` ..."; the settings denial becomes "remote.`<remote>`.push or remote.`<remote>`.mirror is set, ..." (the same text as today when the remote is `origin`); the help line printed with every denial names `<remote>` (`origin` when `remote` is unset, or when the project does not load, because the guard cannot know the remote).

Design, decided here and logged: (1) the help line is built when a denial is made, from the loaded configuration, by one function, so every denial of every call names the configured remote, also the ones a call that names no push or merge reaches (a git alias that pushes); (2) one branch pattern, parameterized by the remote, serves the push and the fetch rules (the push rule's pattern did not know the remote, and the two refused the same prefixes); (3) the push-setting check reads `git config -z --get-regexp` for all `remote.*.push` and `remote.*.mirror` keys and compares the key to the configured remote's name in Python, so a remote name with a `.` or `-` is never a regular expression; (4) the module docstring's push rule and the comment on the help line, which the push rule makes false, are updated here although SPK-DLV-07 lists them for US-GRD-22; the force-push ask, the `glab`/`gh` messages, and the other comments stay US-GRD-22's.

One regression test, tagged `us_grd_03_ac5` (a live criterion that stays), checks that a forced push through the configured remote (`-f`, `--force`, `--force-with-lease`, `+<branch>`) still asks, for both remotes, and that a forced push of the default branch is still denied, because the push rule is rewritten around the remote.

Constrained by: no accepted ADR binds this ticket (none listed by `deliver.py context`). DEC-CONF-04 (Name of the git remote): done, option (b). No open DEC applies: the open DECs are DEC-DLV-06 (US-DLV-01/AC4, `deliver.py next`), and none of this plan's decisions answers its question. Related: US-GRD-21 (done), US-CONF-19 (done), US-CONF-20 (done), SPK-DLV-07 (done), US-GRD-22 (draft; owns the other guard messages).

## Gaps found

- None

## Decisions

- The help line is built when a denial is made, from the loaded configuration, so every denial names the configured remote; one branch pattern parameterized by the remote serves the push and fetch rules; the push-setting check compares keys in Python. Log: US-GRD-20 the guard pushes only through the configured remote
- The guard's docstring push rule, the comment on the help line, and `guide/agents.md` line 22, which SPK-DLV-07 and US-GRD-22's Notes assign to US-GRD-22, are updated here because this story changes the rule they state; US-GRD-22 keeps the rest. Log: US-GRD-20 the guard pushes only through the configured remote

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (CRITICAL: 0, WARNING: 2, SUGGESTION: 1):

- WARNING, the plan's design decisions were not listed under `## Decisions`, and moving the guard docstring, the help-line comment, and `guide/agents.md` line 22 from US-GRD-22 to this ticket is a decision: fixed. Both are now bullets under `## Decisions` with their log entry, and the decision log says what is left for US-GRD-22 (its Notes were updated).
- WARNING, the help-line tests did not reach every place that appends the help line (merge denials, `--no-verify`, run-time words): fixed. The AC2 help-line test now includes a merge with `--admin`, a merge by branch name, `--no-verify`, and run-time subcommand and program words.
- SUGGESTION, no test that a forced push through the configured remote still asks: taken. One test tagged `us_grd_03_ac5` checks it for both remotes (a forced push of the default branch is still denied).

**Tests review** (CRITICAL: 0, WARNING: 1, SUGGESTION: 3):

- WARNING, the forced-push test is tagged US-GRD-03/AC5, not a criterion of this ticket, so `gate red` does not count it: kept on purpose, as the plan says. US-GRD-03/AC5 stays live and the push rule is rewritten around the remote; the test is new, not a change after the freeze. AC2's "another option such as `--no-verify`" is read as leaving the force options to AC5 (the guard asked about a forced push before and still does); a person may reword AC2 through `/define change`.
- SUGGESTION, `...help_line_keeps_origin_when_the_guard_cannot_know_the_remote` already passes: kept, it guards the load-failure behavior the ticket's note states against an over-correction.
- SUGGESTION, a test tagged `ac1` checked the other-remote denial that belongs to AC2: fixed, retagged `ac2` before the freeze.
- SUGGESTION, a test pinned the exact phrase of the settings denial: fixed, the assertion that pinned it was dropped; the denial still has to name the setting's key.

**Diff review, first run** (reviewed commit e7ea2e5eb8ad25ae4907fa35e5b11096d34b9352; CRITICAL: 0, WARNING: 0, SUGGESTION: 1):

- SUGGESTION, the `Kitchen` docstring said only pushes, merges, fetches, and pulls load the project, but a denial now loads it for the help line: fixed in `34d714e` (docstring), the installed copy refreshed, `deliver.py check` rerun, and the review rerun.

**Diff review, second run** (reviewed commit 34d714e38d9cf3efca074af5da1ef76ecacbbe37; CRITICAL: 0, WARNING: 2, SUGGESTION: 1):

- WARNING, no decision-log entry yet: fixed in step 10; the entry "US-GRD-20 the guard pushes only through the configured remote" records the four built choices the reviewer named and more.
- WARNING, the replaced criteria were still live: fixed in step 10; US-GRD-03/AC1, AC2, AC4 and US-GRD-02/AC4 are crossed out as `(removed 2026-12-21, replaced by US-GRD-20)`.
- SUGGESTION, a failing `git config` call leaves the push setting unchecked: noted as a known limit in the decision-log entry (unchanged from before this ticket; git itself reports an unreadable configuration).

Both WARNINGs of the second run were step 10 work that the reviewer said it counted outside the diff; no code or test file changed after the reviewed commit.

Reviewed commit: 34d714e38d9cf3efca074af5da1ef76ecacbbe37
CRITICAL: 0, WARNING: 2, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check` at the reviewed commit: PASS (backlog check, the scripts' self-tests, and `python3 -m pytest`: 569 passed).
- `python3 scripts/deliver.py gate red US-GRD-20` before implementing: `PASS red: every live criterion of US-GRD-20 has a failing tagged test` (15 of the 16 tagged tests failed, one passed because it pins the load-failure behavior that does not change; the unittest run counted 190 failing subtests).
- By hand: the new tests drive the installed guard as Claude Code does (a subprocess fed the PreToolUse JSON in a throwaway project) with `remote` unset and with `remote: upstream`, 17 tests; the guard's own test files all pass (142 tests). `python3 init.py update --source . --yes` refreshed this repository's installed guard, and its `doctor` passed. The check after the merge (`verify:` in `kitchen.yml`) is for after the merge.
