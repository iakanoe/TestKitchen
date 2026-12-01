# Delivery record: US-INST-25

- Branch: `us-inst-25-tell-the-person-how-to-finish-a-host-switch`
- Ticket: US-INST-25
- Change request: #46

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-INST-25 Tell the person how to finish a host switch (requirements INST-R37, INST-R31). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-INST-25/AC1 | In `tests/test_init_host_switch.py`, an install for GitHub (the origin is GitHub) from a fake source, then `init.py update --source <v2> --host gitlab --dry-run`: the plan (the output before `Dry run:`) holds a line naming `host:`, `kitchen.yml`, and "must be set to gitlab". The same on a run that answers the confirmation question with a decline through a pty (so the plan is shown before `Apply this update?`, which a `--yes` run never prints), and for `--host manual` and, from a GitLab install, `--host github`. The line is in the plan on `--dry-run` too, and `kitchen.yml` is byte-for-byte unchanged afterwards. A lock with no `options.host` counts as `manual` (as doctor reads it): `update --host github --dry-run` on such a lock prints the line (the agent's choice, logged) |
| US-INST-25/AC2 | The same update as a real run with `--yes` (it prints no question, so its plan is the output before `Updated Test Kitchen to`): the line appears there, and again after `Updated Test Kitchen to …` (two occurrences, the second after that line); `kitchen.yml` is unchanged, the lock records the new host, and the old host's CI files stay on disk (US-INST-16/AC2). A declined confirmation, answered `n` through a pty so the question is really asked, stops with `Stopped. Nothing was written.`, exit code 1, one occurrence of the line (the plan's), and an unchanged tree (US-INST-07/AC4). A run with no `--yes` and no terminal stops with the existing "no terminal" error, also with nothing written |
| US-INST-25/AC4 | `doctor` on an install for GitHub whose `kitchen.yml` says `host: gitlab` (and, in another case, with the `host:` line removed and the origin changed to GitLab): the WARN names the two hosts as before (US-INST-20/AC1), and its fix offers both directions: setting `host:` in `kitchen.yml` to `github`, the installed host, and running `update --host gitlab`, the other host, in a command that names `update --host gitlab`. With no mismatch there is no such fix. A lock with no `options.host` is read as `manual`, so doctor on it with a `host: github` in `kitchen.yml` warns and offers both directions (set `host:` to `manual`, or `update --host github`). Following AC1 literally, the `update --host <that host>` direction prints the "must be set to <host>" line even when `kitchen.yml` already says it; the wording ("must be set to") is kept, and the choice is logged |

AC3 (no line without a host change) already held, so `gate red` refused it. With the owner's yes (the 2026-11-29 rule "Criteria that already hold move to an adopted story", applied here), it moved to the new done story US-INST-28 (`adopted: true`), and US-INST-25 keeps a placeholder. Its test is tagged `us_inst_28_ac1` in `tests/test_init_host_switch.py`: an install for GitHub, then `update --host github` (the same host) and `update` with no `--host`, each with `--dry-run` and as a real run, with `kitchen.yml` edited to say another host: neither the plan nor the end of the run holds a "must be set to" line.

Not criteria, kept so the fix stays narrow (no criterion tag, as earlier tickets' did): the existing `host: <host>; Claude Code files: …` line is still printed, and `update` still never writes `kitchen.yml` (US-INST-13/AC6, asserted by the byte-for-byte check above).

Design: in `init.py`, `cmd_update` compares the host it will install (`args.host` when given) with the installed host (the lock's `options.host`, `manual` when the lock has none, as doctor reads it). When `--host` is given and differs, it says `  kitchen.yml is not changed: `host:` in `kitchen.yml` must be set to <host> (update never writes it).` once in the plan, right after the existing `host: <host>; Claude Code files: …` line, so it shows on `--dry-run` and before the confirmation, and once more after `Updated Test Kitchen to <version>.`, before the commit hint and doctor. A `--host` equal to the installed host, or no `--host`, prints neither. The fix text of doctor's host warning (the `config_host != installed_host` branch of the doctor checks) becomes two lines: `Set `host:` in kitchen.yml to <installed host>, or run: <rerun update --host <config host>>`. The wording of both texts is mine; the tests check the words the criteria name.

Files: change `init.py` (`cmd_update`, the doctor warning); add `tests/test_init_host_switch.py` and the done adopted story `backlog/INST-install/US-INST-28-no-host-switch-line-without-a-host-change.md`; `guide/install.md` (the update paragraph and the doctor line about a different host) and `guide/hosts.md` (the switching sentence) say it; `CHANGELOG.md` (a change and a migration note); `docs/decision-log.md` (the step-10 entry). `init.py` is one file and has no installed copy (it is not in `kitchen.lock`), so there is no `init.py update` step. No data changes, no new interfaces, two new texts.

Constrained by: no accepted ADR. DEC-INST-01 (done, option (a), as made exact on 2026-11-26), US-INST-07, US-INST-13, US-INST-16, and US-INST-20 (done; their behavior for a host switch and for doctor's host check is changed here and stays as their record).

## Gaps found

- None

## Decisions

- AC3 already held, so with the owner's yes it moved to the new done adopted story US-INST-28; US-INST-25 keeps a placeholder. Log: How US-INST-25 was delivered
- The wording of the two new texts (the plan line and doctor's two-line fix), a lock with no host counting as `manual`, and the line printing for any `--host` that changes the installed host. Log: How US-INST-25 was delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 2, SUGGESTION 3.
- WARNING, the declined-confirmation test never reached the "Stopped" branch: a run with no terminal fails with a "no terminal" error before it asks. Done: the decline is answered `n` through a pty; the no-terminal run stays a separate stated case.
- WARNING, "the plan" of a `--yes` run had no boundary (that run prints no question). Done: the plan-before-the-question claim uses the pty run; the `--yes` plan is bounded by `Updated Test Kitchen to`.
- SUGGESTION, `update --host <that host>` (doctor's second direction) prints the line even when `kitchen.yml` already says it. Done: follows AC1 literally; logged.
- SUGGESTION, a lock with no `options.host`. Done: cases for `update` and doctor added; the choice is logged.
- SUGGESTION, `guide/install.md`'s doctor line. Done: updated.

AC3 already held, so `gate red` refused it. Done: with the owner's yes (option (a) of three) it moved to US-INST-28.

Tests review (before the freeze): CRITICAL 0, WARNING 0, SUGGESTION 2.
- SUGGESTION, only a `--yes` run was "confirmed". Done: a confirmed run answered `y` through the pty is added.
- SUGGESTION, the no-line assertion scanned the whole output, doctor's report included. Done: narrowed to the line's shape.

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 1, SUGGESTION 2.
- WARNING, no decision-log entry yet (step 10). Done: "How US-INST-25 was delivered".
- SUGGESTION, the "set `host:`" direction is asserted loosely. Noted, not applied (tests are frozen).
- SUGGESTION, the test file's docstring names DEC-INST-01, which makes a "revisit this seam" warning. Noted; other test files share it.

Reviewed commit: d179f833b3b2cbc842558a279b2f4309f77e7516
CRITICAL: 0, WARNING: 1, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py gate red US-INST-25` before implementing: `PASS red: every live criterion of US-INST-25 has a failing tagged test` (9 tagged tests failed on the missing line or fix, none errored). It had first refused AC3, which moved to US-INST-28.
- `python3 scripts/deliver.py check`: `PASS check`, 420 passed in 112 s.
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, on this repository's own install (GitHub): `python3 init.py update --source . --host gitlab --dry-run` printed the plan with the line `kitchen.yml is not changed: host: in kitchen.yml must be set to gitlab by hand (update never writes it).` and "Dry run: nothing was written."; the same with `--host github` printed no such line; nothing in the working tree changed.
