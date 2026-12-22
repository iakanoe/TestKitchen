# Delivery record: US-INST-30

- Branch: `us-inst-30-doctor-reads-the-host-only-from-kitchen-yml-and-accepts-remote`
- Ticket: US-INST-30
- Change request: #92

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-INST-30 Doctor reads the host only from kitchen.yml and accepts remote (requirements INST-R42, INST-R43, INST-R44, INST-R13, CONF-R30, CONF-R31). Status: `ready`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-INST-30/AC1 | New `tests/test_init_doctor_host_remote.py`, `doctor` run as a subprocess on a throwaway project installed for one host: a GitHub lock with `host: gitlab` (and `host: manual`) and a GitLab lock with `host: github` each print the exact line `WARN  kitchen.yml says host <x>, but the CI files installed are for <y>` (fails first: today's text starts `kitchen.yml or the origin remote says`) and a fix naming `update --host <x>`; a fake `glab` that fails and a passing fake `gh` show the CLI checked is `<x>`'s (`WARN  glab not signed in`, no `gh` line; `host: manual` checks none); matching hosts print no warning; a valid `host: gitlab` in a `kitchen.yml` that fails for another reason (an unknown key) still prints the warning. `tests/test_init_host_switch.py`: the three `us_inst_25_ac4` tests keep working (their `says host ...` substring still matches), and `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` is reworked to set `host: gitlab` against the GitHub lock (name and tag kept), not removed. |
| US-INST-30/AC2 | Same new file, a case per unreadable or unusable configuration: `kitchen.yml` missing, not valid YAML, a list (not a mapping), not UTF-8 bytes; `host` absent, `host:` empty, `host: bitbucket`, a list, a mapping, a number; each beside an `origin` URL on gitlab.com and a GitHub lock. Each asserts no `says host` line, no `Traceback` and no `unhashable` in the output, a `FAIL  kitchen.yml:` line (the failed check of US-INST-18/AC2 and US-INST-29/AC3), `gh` (the lock's CLI) checked with a failing fake `glab` unused, and, with a `git` shim on PATH that logs its arguments, that no git call mentions a remote. Also `host: false` and `host: 0` (so that usability is not read by truthiness) (after the tests review: near-miss and padded hosts, a one-element list, and a manual lock with a GitLab `origin`; the unreadable-file case was dropped, see the decisions). Fails first: the not-UTF-8 case and a `host` that is a list or a mapping raise; a `kitchen.yml` that is missing, invalid, or a list, an absent or empty `host`, and a falsy `host` fall back to the origin URL and pick `glab`; `host: bitbucket` and a number print a `says host ...` warning. |
| US-INST-30/AC3 | Same new file: `kitchen.yml` with `remote` absent, `remote:` empty, `remote: upstream`, `remote: ' upstream '`, `remote: a.b_c-d`, and `9x` each print `PASS  kitchen.yml valid` and no `unknown key`; invalid values (`' -x '`, bare `yes`, `'orígin'`, `''`, `'   '`, `.hidden`, `-x`, `a/b`, `has space`, bare `123`, a list) each print a `FAIL  kitchen.yml:` line that names `remote` and holds the value's Python `repr`; a misspelled key beside a valid `remote` reports only the misspelled key; the stdout of these runs is read as UTF-8 with `PYTHONIOENCODING=utf-8` set, so the non-ASCII case does not depend on the locale. Fails first: `remote` is an unknown key today, and no invalid value is checked. |
| US-INST-30/AC4 | Same new file: a new install's `kitchen.yml` (from the real `template/kitchen.yml.tmpl`) holds a line starting `# remote:` with a `   # optional: ...` explanation on the same line, parses as YAML with no `remote` key, and still holds the other commented optional keys it held. Fails first: no such line. |

Files to change: `init.py` (`CONFIG_KEYS` and its comment, a copy of the loader's remote pattern, `load_config` for the `remote` check and for an unreadable (not UTF-8) file, `run_doctor`: the host comes from `kitchen.yml` only, else the lock's; `detect_host` is no longer called by `doctor`), `template/kitchen.yml.tmpl` (the `# remote:` line), `guide/install.md`, `guide/configuration.md`, `CHANGELOG.md`; tests: new `tests/test_init_doctor_host_remote.py`, reworked `tests/test_init_host_switch.py`. Capture edits: `US-INST-20` (AC1 crossed out as replaced by US-INST-30), `US-INST-25` (its AC4 and one Note repointed to US-INST-30/AC1, as TASK-DLV-08 allows), `docs/decision-log.md`.

Data changes: none. Interfaces: `init.py doctor` (anyone); no new command or flag. User-visible texts: the host-mismatch warning (wording fixed by AC1), the `remote must be a git remote name (...), got <repr>` configuration failure, and `kitchen.yml is not UTF-8 text` (my wording; no criterion fixes it), and the template's `# remote:` line.

Decided here, to log: the `remote` failure text follows `doctor`'s `host must be one of ...` style and the loader's pattern and `repr`; an invalid `host` in an otherwise readable `kitchen.yml` also falls back to the lock's host for the CLI check (AC2). A `kitchen.yml` that exists but cannot be read (permissions) keeps raising: no criterion lists it, and no test of it can fail when run as root.

Constrained by: no accepted ADR binds (`docs/architecture/` lists none besides its README); DEC-CONF-04 done (option b) and DEC-INST-01 done (option a: the warning's fix offers both directions, kept), no open DEC applies (the one open DEC, DEC-DLV-06, is about `deliver.py next`).

## Gaps found

- None

## Decisions

- The failure text for an invalid `remote`, the `kitchen.yml is not UTF-8 text` text, `host` usability decided by type and value and not by truth value, a valid `host` still compared when the configuration fails otherwise, and an unreadable file left as it is. Log: 2026-12-22 — US-INST-30 doctor reads the host only from kitchen.yml and accepts remote
- Replaced criteria: US-INST-20/AC1 is crossed out as `(removed 2026-12-22, replaced by US-INST-30)`; the references to it in US-INST-25 (its AC4 and a Note) and TASK-DLV-08 (a sentence of its description) are repointed to US-INST-30/AC1, the one live criterion that holds the replaced behavior. Log: 2026-12-22 — US-INST-30 doctor reads the host only from kitchen.yml and accepts remote
- Noted, not filed (two SUGGESTIONs of the diff review, no criterion unmet): no test compares `init.py`'s copies of the known keys and the remote pattern with `scripts/kitchen_lib.py`'s, and a `kitchen.yml` with keys of mixed types makes `doctor` raise a `TypeError`. Log: 2026-12-22 — US-INST-30 doctor reads the host only from kitchen.yml and accepts remote

## Platform changes

- None

## Test changes

- `tests/test_init_doctor_host_remote.py`: the helper `DoctorCase.lines` returned each checklist line with its `WARN  ` or `FAIL  ` status while the assertions compared titles, so the AC1 wording assertions and the `FAIL  kitchen.yml:` checks could never pass. It now returns the title without the status. The test was wrong, not the ticket; no assertion was weakened or removed, and no tagged test was lost. Found when the first implementation ran against the frozen tests.
- `tests/test_init_host_switch.py` was changed before the freeze (in the freeze commit): `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` keeps its name and tag and now sets `host: gitlab` against the GitHub lock, as the ticket's Notes say.

## Review report

Plan review (`ticket-reviewer`, plan mode): CRITICAL 0, WARNING 1, SUGGESTION 5.
- WARNING, "Constrained by" omitted DEC-INST-01 (done): added.
- SUGGESTION, the plan said a list-shaped `kitchen.yml` raises today: it does not (it falls back to `origin`); the plan's "fails first" sentence was corrected.
- SUGGESTION, `host: false` and `host: 0`: added to the cases, and the implementation does not use truthiness.
- SUGGESTION, the `OSError` decision had no test: the handling was dropped instead (see Decisions), so nothing untested ships.
- SUGGESTION, the non-ASCII `repr` depends on the locale: the tests run `doctor` with `PYTHONIOENCODING=utf-8` and read UTF-8.
- SUGGESTION, a valid `host` in a `kitchen.yml` that fails otherwise: added (an unknown key).

Tests review (`ticket-reviewer`, tests mode): CRITICAL 0, WARNING 3, SUGGESTION 2.
- WARNING, a YAML date as `remote` was not tried: added `2024-01-01`.
- WARNING, whitespace trimming tried only with spaces: added a tab and a newline around the value.
- WARNING, the unreadable-file test skipped itself when run as root: dropped (the criterion lists no such case).
- SUGGESTION, near-miss hosts (`GitHub`, a padded `github`, a one-element list) and a manual lock: added.
- SUGGESTION, the AC4 regex pins the `   # optional: ` style of the sibling lines: kept, since it is the template's format.

Diff review (`ticket-reviewer`, diff mode), after the capture edits were pending: CRITICAL 0, WARNING 1, SUGGESTION 2.
- WARNING, the frozen helper changed after the freeze without a record: recorded under Test changes above and in the log entry.
- SUGGESTION, no test compares `init.py`'s known keys and remote pattern with `scripts/kitchen_lib.py`'s: noted in the log entry, not filed (no criterion unmet).
- SUGGESTION, `load_config` raises a `TypeError` for keys of mixed types: noted in the log entry, not filed; no criterion covers it.

The final review's closing lines, quoted:

Reviewed commit: 4d43ec591582e1fef19a94bc9aa3192ae80d01b3
CRITICAL: 0, WARNING: 1, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS, 622 passed (run on `4d43ec5`, after merging `origin/main`, which was already up to date).
- `gate red` before implementing: PASS (every live criterion of US-INST-30 has a failing tagged test; 10 of the 12 tests of the new file failed, the other two guard behavior that already held).
- By hand: `python3 init.py doctor --target .` on this checkout: all checks passed (no warning, `gh signed in`). The new tests run `doctor` on throwaway installs for each case of the criteria.
