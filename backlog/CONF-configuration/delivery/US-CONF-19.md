# Delivery record: US-CONF-19

- Branch: `us-conf-19-name-the-git-remote-in-kitchen-yml`
- Ticket: US-CONF-19
- Change request: #78 https://github.com/iakanoe/TestKitchen/pull/78

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-CONF-19 Name the git remote in kitchen.yml (requirements CONF-R30, CONF-R31, CONF-R23). Status: `done`.

## Plan

All new tests are in `tests/test_conf_remote_setting.py`, in throwaway projects (`tests/helpers/kitchen_project.py`) and through `kitchen_lib.parse_config`, `kitchen_lib.load_config`, and `python3 scripts/kitchen_lib.py --config` run as a subprocess.

| Criterion | Tests |
| --- | --- |
| US-CONF-19/AC1 | Allowed: a `kitchen.yml` with no `remote` key, and one with `remote:` left without a value, each loaded with `load_config` (with and without an `origin` remote in the project): `cfg.remote == "origin"`; `--config` exits 0 and prints the line `remote: 'origin'`; `parse_config` of a mapping without the key gives `origin`; a hand-built `Config` defaults to `origin`. Limit: the key is listed once in `--config` and the other lines are unchanged (`remote` sits after `host`, as CONF-R31 lists it). |
| US-CONF-19/AC2 | Allowed: `remote: upstream`, and `remote: " upstream "` (quoted, with surrounding spaces), each loaded: `cfg.remote == "upstream"`, and `--config` prints `remote: 'upstream'`. Limits (valid forms): digits, `.`, `_`, `-` inside (`r2`, `my.remote`, `a_b-c`), mixed case (`Upstream`), and a quoted `"123"`, which is text. |
| US-CONF-19/AC3 | Denied: `""`, `"   "`, `-x`, `.hidden`, `" -x "`, `orígin`, `a b`, `a/b`, `a:b`, a non-ASCII digit (`٣`) and a full-width letter (`ａ`), and the non-text values `123`, `yes`, `1.5`, a date, `[a]`, `{a: b}`: `parse_config` and `load_config` raise `ConfigError` with exactly one line that names `` `remote` `` and shows the value in its Python `repr` (`' -x '` with its spaces, `True` for `yes`, `'orígin'`); `--config` exits 1 and prints the same as an `ERROR` line; `deliver.py status` and `backlog_check.py` stop with the error. Limit: a bad `remote` does not hide the other problems (a second bad key reports two lines, with no "unknown key"). |
| US-CONF-19/AC4 | Allowed: `remote: upstream` with a misspelled key (`remtoe`): exactly one error line, naming only the misspelled key, whose known-keys list includes `remote` (and `remote` is in `KNOWN_KEYS`, after `host`); the line does not name `remote` as unknown. Limit: a misspelled `remote` key alone is reported the same way, and `--config` reports it too. |

Files added or changed: `tests/test_conf_remote_setting.py` (new); `template/scripts/kitchen_lib.py` (`KNOWN_KEYS`, `Config.remote`, `REMOTE_PATTERN`, `DEFAULT_REMOTE`, the validation in `parse_config`, the `--self-test` cases); the root copy `scripts/kitchen_lib.py` and `kitchen.lock` through `python3 init.py update --source . --yes`; `guide/configuration.md` (a `remote` row in the optional-keys table); `CHANGELOG.md` (an Added entry under Unreleased).

Data changes: none. The loaded `Config` gains a `remote` field (default `origin`), which `--config` prints as `remote: 'origin'`. Existing configurations are unchanged because the default is `origin`.

Interfaces: `kitchen_lib.parse_config`, `kitchen_lib.load_config`, `Config.remote`, `kitchen_lib.py --config`. The scripts and the guard read `cfg.remote` only in later stories (US-CONF-20, US-GRD-20, US-GRD-21, US-HOST-15, US-DLV-46, US-DEF-36); this story changes none of them, and `init.py` keeps its own copy of the known keys (US-INST-30).

User-visible texts: one new error text, ``kitchen.yml: `remote` must be a git remote name (ASCII letters, digits, `.`, `_`, `-`; not starting with `-` or `.`), got <repr>``, and `remote` in the unknown-key error's list.

Constrained by: no accepted ADRs. Related DEC: DEC-CONF-04 (done, option (b), decided 2026-12-04). Related tickets that wait on this one: US-CONF-20, US-GRD-20, US-GRD-21, US-HOST-15, US-DLV-46, US-DEF-36, US-INST-30.

## Gaps found

- None

## Decisions

- The pattern is a module constant `REMOTE_PATTERN` in ASCII classes (not `\w`) used with `fullmatch`; the default is `DEFAULT_REMOTE`; a bad value is one error line and loading goes on so every problem is reported at once; a hand-built `Config` defaults `remote` to `origin`; the error text is new. Log: US-CONF-19 the loader reads and validates the remote setting

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL 0, WARNING 0, SUGGESTION 4. Taken: a non-ASCII digit and a full-width letter were added to the denied values; `remote` is placed after `host` in `KNOWN_KEYS`; the hand-built `Config` default is tested under AC1; the decisions the plan listed are now in `## Decisions` and the decision-log entry. Not taken: asserting the known-keys list as a parsed list was already done in the tests.

Tests review (`tests` mode): CRITICAL 0, WARNING 0, SUGGESTION 2. `gate red` first showed two tests passing for the wrong reason (the old "unknown key `remote`" error also contains the word `remote`), so I strengthened them to assert the value's repr and the absence of "unknown key" before the freeze. The reviewer's suggestions: two tests pin the position of `remote` after `host` although no criterion names an order (kept: the order follows CONF-R31's listing, and the decision-log entry says so); the `deliver.py status` and `backlog_check.py` test depends on how those scripts print configuration errors (kept: it follows from "when the configuration is loaded").

Diff review (`diff` mode): no CRITICAL and no WARNING. One SUGGESTION: the `KNOWN_KEYS` line is about 105 characters. Not taken: no line-length rule is configured, other lines are longer, and a code change after the review would have to be reviewed again.

Reviewed commit: 365d1c548f17e7fa1bfac5d8b5aba1b94390fe99
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

`python3 scripts/deliver.py gate red US-CONF-19` before implementing: `PASS red: every live criterion of US-CONF-19 has a failing tagged test` (16 tests, all failing for the missing behavior). `python3 scripts/deliver.py check`: `PASS check` (490 passed). `python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings (decided DECs to revisit, the same count as before). `python3 scripts/kitchen_lib.py --self-test`: `PASS self-test`. By hand: `python3 scripts/kitchen_lib.py --config` in this repository prints `remote: 'origin'` right after `host: 'github'`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
