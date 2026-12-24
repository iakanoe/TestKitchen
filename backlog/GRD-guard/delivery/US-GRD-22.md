# Delivery record: US-GRD-22

- Branch: `us-grd-22-name-the-configured-remote-in-the-guards-other-messages`
- Ticket: US-GRD-22
- Change request: #99

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-22 Name the configured remote in the guard's other messages and comments (requirements CONF-R34, GRD-R39, GRD-R46). Status: `ready`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-22/AC1 | `tests/test_guard_configured_remote_messages.py`: with `remote` unset and with `remote: upstream`, `git push -f\|--force\|--force-with-lease <remote> <branch>`, `git push <remote> +<branch>`, and `git push -u --force <remote> <branch>` ask; the reason holds `on <remote>` and names no other remote (no `upstream` under origin, no `origin` under upstream). |
| US-GRD-22/AC2 | Same file: with each remote, `glab mr create --push`, `--push=true`, `glab mr new --push`, `glab mr create --fill`, `-f`, `gh repo sync owner/repo`, `gh repo sync --force`, and host API calls that merge, move, or delete a branch (`gh api -X POST repos/o/r/merges`, `-X PATCH .../git/refs/heads/x` as a move, `-X DELETE .../git/refs/heads/x`, `-X POST .../git/refs`, `-X PUT .../contents/...`; a merge endpoint with a standalone `merge` word, as `pulls/1/merge`, is denied by the plain-command rule before this message and is not a case of it) are denied; each message is exactly today's text with `<remote>` in place of `origin`, so it names `git push [-u] <remote> <branch>` and no other remote. |
| US-GRD-22/AC3 | Same file: with no `remote` key each message of AC2 equals today's text with `origin`; then, in the same project, setting `remote: upstream` in `kitchen.yml` changes the text to name `upstream`. A default that is only a hard-coded text cannot show it comes from the absent key, and the second half is what fails before the implementation, as `gate red` needs. |
| US-GRD-22/AC4 | Same file: in a project whose `kitchen.yml` is invalid (so the remote cannot be read), each message of AC2 that reaches its own refusal (`glab mr create --push`, `--fill`, `gh repo sync`, a ref-deleting API call) is a denial equal to today's text, naming `git push [-u] origin <branch>`, for two ways of not loading (an invalid `kitchen.yml` and a missing script of `scripts/`); the same project with `remote: upstream` and a valid `kitchen.yml` names `upstream` (the second half fails before the implementation, as for AC3). The force-push ask is not tested here: it cannot show on a project that does not load, as the ticket says. |
| US-GRD-22/AC5 | Same file, reading `template/claude/hooks/guard.py` and `CHANGELOG.md`: the comment on `TIMEOUT` says the gate fetches the configured remote and holds no `origin`; the docstring of `guard_glab_create` (read with `ast`) names `git push [-u] <remote> <branch>` and holds no `origin`; the CHANGELOG sentence that begins `A forced push still asks` holds no `origin` and names `<remote>`. |
| US-GRD-22/AC6 | Same file: `.claude/hooks/guard.py` is byte for byte `template/claude/hooks/guard.py`; and the root copy, installed in a throwaway project with `remote: upstream`, gives the `glab mr create --push` denial naming `upstream` (the behavior the byte comparison stands for; it fails before the implementation and passes once `init.py update` has copied the template). |

Files to add or change: `tests/test_guard_configured_remote_messages.py` (new); `template/claude/hooks/guard.py` (the messages of `guard_glab_create`, the `gh repo sync` denial, the host-API denial, and the force-push ask; the comments on `TIMEOUT` and in `guard_glab_create`); `CHANGELOG.md` (one sentence of the US-GRD-20 entry, no new entry); the delivery record under `backlog/GRD-guard/delivery/`; `docs/decision-log.md` (one entry: the wording chosen for the `CHANGELOG.md` sentence and the comments, and that `help_line()` now shares `push_remote()`); the ticket file. The root `.claude/hooks/guard.py` and `kitchen.lock` change only through `python3 init.py update --source . --yes`.

Implementation: a module function `push_remote()` returns the configured remote from `KITCHEN` (`origin` when the project does not load, or when no `Kitchen` exists); `help_line()` is rebuilt on it; the four host messages call it when they are made (at denial time, as `help_line()` does, because the remote comes from the loaded `kitchen.yml`); the force-push ask uses the `remote` already loaded in the push check.

Data changes: none. Interfaces: none new; the guard's decisions are unchanged, only reasons and comments change. User-visible parts: the reasons of the force-push ask, the `glab mr create --push` and `--fill` denials, the `gh repo sync` denial, and the host-API denial name the configured remote; with no `remote` key they read as today.

Constrained by: no accepted ADR binds this ticket (`context` lists none). Related DECs: none open (every DEC is `done` or `deferred`). Requirements CONF-R34, GRD-R39, GRD-R46.

## Gaps found

- None

## Decisions

- The wording the criteria require and do not name: the new `CHANGELOG.md` sentence ("A forced push still asks, and its ask names `<remote>` as the remote whose branch is rewritten (US-GRD-22)."), the `TIMEOUT` comment ("the configured remote"), the docstring clause of `guard_glab_create`, and the comments of `push_remote()` and at the force-push ask. The messages keep their words; only the remote changes. Log: US-GRD-22 delivered: the guard's other messages and comments name the configured remote
- A module function `push_remote()` gives the remote at the time a message is made (the configured remote, or `origin` when the project does not load, as AC4 says); `help_line()` is built on it with no change of behavior. Log: US-GRD-22 delivered: the guard's other messages and comments name the configured remote
- AC3 and AC4 state defaults that a hard-coded `origin` satisfies before the work, and `gate red` needs a failing test for each criterion, so their tests also set `remote` (AC3) or repair the load failure (AC4) and expect the message to follow. Log: US-GRD-22 delivered: the guard's other messages and comments name the configured remote

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL: 0, WARNING: 1, SUGGESTION: 3.

- WARNING (AC2 row): no call that merges was tested. Fixed: the row now lists `gh api -X POST repos/o/r/merges` and a `PATCH` of a ref as a move, and says why a merge endpoint with a standalone `merge` word is not a case of this message (the plain-command rule denies it first).
- SUGGESTION (Implementation): `push_remote()` repeats an expression of `help_line()`. Done as planned: `help_line()` is rebuilt on `push_remote()`, so the expression exists once and the behavior is unchanged.
- SUGGESTION (AC5, Decisions): say in the plan that the decision-log entry records the wording chosen. Done: the plan names it, and the Decisions above list it.
- SUGGESTION (AC4): a second way of not loading. Done: the AC4 tests cover an invalid `kitchen.yml` and a missing script.

Tests review (`tests` mode): CRITICAL: 0, WARNING: 0, SUGGESTION: 3.

- SUGGESTION (AC5 docstring test): it demands the literal `git push [-u] <remote> <branch>`. Kept: the plan states this wording, and it is the form the guard's help line uses.
- SUGGESTION (AC5 CHANGELOG test): it is coupled to the sentence's wording. Kept for the same reason; the sentence is the one the ticket names.
- SUGGESTION (AC2 test): every command ran twice, once for the exact text and once for `assertIn`/`assertNotIn`. Fixed: the second loop is removed, since the exact text implies it.

Final review (`diff` mode, `origin/main...HEAD`): all six criteria implemented and tested; no findings. The step 10 work (this record, the decision-log entry, the ticket `done`) follows the reviewed commit and touches no code or test file.

Reviewed commit: 62370401262bcb385f520be271b25b4d81973030
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS (632 passed; backlog check, the four scripts' self-tests, and the full test run), run on the reviewed commit `6237040` before the capture edits.
- `gate red` before implementing: PASS (every live criterion of US-GRD-22 has a failing tagged test; nine of ten tests failed, the AC6 byte comparison passed because the root copy equalled the unchanged template).
- `python3 scripts/backlog_check.py`: exit 0 (0 errors) with the ticket `done`.
- AC6: `python3 init.py update --source . --yes` replaced `.claude/hooks/guard.py` and refreshed `kitchen.lock`; `cmp .claude/hooks/guard.py template/claude/hooks/guard.py` prints nothing; `doctor` passed.
- By hand: the guard was fed each message's command through the test file's throwaway projects with `remote` unset and `remote: upstream`; the force-push ask and the four refusal texts name the configured remote, and an invalid `kitchen.yml` makes them name `origin`.
