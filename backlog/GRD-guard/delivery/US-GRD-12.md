# Delivery record: US-GRD-12

- Branch: `us-grd-12-ask-about-git-config-only-for-the-config-subcommand`
- Ticket: US-GRD-12
- Change request: #38

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-12 Ask about git config only for the config subcommand (requirements GRD-R27). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-12/AC1 | `git add config`, `git diff -- config`, `git log -- config`, `git --no-pager log -- config` each get no decision with the reason "This is a git setting change" |
| US-GRD-12/AC2 | `git -C config status`, `git --git-dir config log`, `git --git-dir=config log`, `git --work-tree config status` get no decision with that reason |

Not criteria, kept as a guard against loosening US-GRD-07/AC1: `git config core.fsmonitor ./x.sh`, `git -C . config core.sshCommand x`, and `git -C config config core.sshCommand x` still ask with the reason.

Files: add `tests/test_guard_git_config.py`; change `template/claude/hooks/guard.py` (`guard_git`: test the word at `git_subcommand()`'s index instead of any `config` word; the arguments are those after it), reinstall `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `docs/decision-log.md` (the delivery entry of step 10). With no subcommand (`git --version`: `git_subcommand()` returns None) no config check runs. No data changes, no new interfaces, no new texts (the existing ask text stays).

Constrained by: no accepted ADR. DEC-GRD-02 (done, option a), US-GRD-07 (done).

## Gaps found

- None

## Decisions

- `guard_git` asks as a git setting change only when git's subcommand is `config`; no subcommand means no check. Log: 2026-11-30 — How US-GRD-12 was delivered

## Platform changes

- None

## Test changes

None

## Review report

- Plan review (4 SUGGESTION, 0 CRITICAL, 0 WARNING): added `--git-dir=config`, `--work-tree config`, and `git --no-pager log -- config` cases; stated that the decision-log edit is the step-10 entry and that no subcommand means no config check.

## Checks

- Tests review (3 SUGGESTION, 0 CRITICAL, 0 WARNING): marked `git --git-dir=config log` as an already-holding regression guard and added stacked-global-option cases (`git --no-pager -C config status`, `git -C a --git-dir config log`, and their `config` subcommand counterparts). The suggestion about reads was left: US-GRD-07 already covers them.
- Diff review (1 SUGGESTION, 0 CRITICAL, 0 WARNING): `--exec-path` and `--list-cmds` in `GIT_VALUE_OPTIONS` could make `git --exec-path config …` skip the check. Tried with git 2.39.5: a bare `--exec-path` prints the path and exits without running a subcommand, so no setting is written. Not changed; noted in the decision log.

Reviewed commit: de0adae6425a79d5e44f746299e130264da21ef4
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py gate red US-GRD-12`: PASS red (AC1 and AC2 fail, the rest pass).
- `python3 scripts/deliver.py check`: PASS check, 377 passed.
- By hand: ran the hook on `git add config` style commands through the new tests (no setting-change ask) and `git config core.sshCommand x` (still asks); tried `git --exec-path config --version` in git 2.39.5 (prints the path, runs nothing).
