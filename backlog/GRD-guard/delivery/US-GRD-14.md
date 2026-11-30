# Delivery record: US-GRD-14

- Branch: `us-grd-14-ask-before-writes-the-guard-cannot-see`
- Ticket: US-GRD-14
- Change request: #40

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-14 Ask before writes the guard cannot see (requirements GRD-R33). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-14/AC1 | In a project with a `kitchen.lock` and in one without: `git apply fix.diff`, `git apply -`, `git apply --apply fix.diff`, `git -C . apply fix.diff`, `git --git-dir=x apply fix.diff`, `GIT_DIR=x git apply fix.diff`, `git apply --summary fix.diff`, `git apply -R fix.diff`, `patch -p1 < fix.diff`, `patch -p1 -i fix.diff`, `/usr/bin/patch -p1 < fix.diff`, `env patch -p1 < fix.diff`, `bash -c 'git reset --hard'`, `git reset --hard`, `git reset --hard HEAD~1`, `git reset -q --hard`, `git -C . reset --hard`, `git reset HEAD~1 --hard`, `git reset --har`, and a chain (`cd x && git apply fix.diff`) ask, and the reason contains the marker `through a patch or the history` |
| US-GRD-14/AC2 | In both projects, `git apply --check fix.diff`, `--stat`, `--numstat` (alone and combined, e.g. `--stat --check`) and `patch --dry-run -p1 < fix.diff` are allowed (no ask at all, so any other rule's ask would fail them). `git apply --stat --apply fix.diff`, `--apply --check`, `--check --apply`, `--apply` after the file, the abbreviations `--check --ap` and `--stat --app`, and the negations `--stat --no-stat`, `--check --no-check`, `--numstat --no-numstat`, `--check --no-ch` ask with the marker (`--check --no-add` stays allowed). Not a flag: `git apply -- --check` (a file named `--check`) and `patch -i --dry-run` (the value of `-i`) ask |

Not criteria, kept so the fix stays narrow: `git reset` without `--hard` (`--soft`, `--mixed`, plain, `git reset HEAD file`), `git reset -- --hard` (a path), `git add apply`, and `git log -- patch` do not ask with the marker. Sandbox mode (`KITCHEN_GUARD_SANDBOX=1`): this is a normal, non-firm ask like every other, so a test shows `git reset --hard` is allowed there (the ticket says "asks" and is silent on sandbox; the existing opt-in applies to every non-firm ask).

Text: the ask reads "`git apply`, `patch`, and `git reset --hard` may change protected files through a patch or the history, which the guard cannot read; a person approves it." The tests check the substring `through a patch or the history`.

Design: a new `guard_unseen(cmd)` in `template/claude/hooks/guard.py`, called per command from `guard_bash` next to `guard_git`, so it runs in every project whether or not a lock exists and also for nested commands (`bash -c`, `env`, chains), which `analyze` already flattens. `git` commands find the subcommand with `git_subcommand`; `patch` by the program name (`base()` of the program word). Options are read only before a bare `--`, and the word after a value-taking option (`patch`: `-i`, `--input`, `-d`, `-o`, `-r`, `-B`, `-Y`, `-z`, `-V`, `-F`, `-D`, `-g`; `git apply`: `--directory`, `--include`, `--exclude`, `--whitespace`) is skipped. `git apply` asks unless it has `--check`, `--stat`, or `--numstat` and no `--apply`; a prefix of `--apply` from `--ap` on counts as `--apply` (git accepts unambiguous abbreviations, tried here with git 2.39: `--ap` and `--app` apply, `--a` is ambiguous); an abbreviated `--check` is not recognized, so it asks (the safe side). `patch` asks unless `--dry-run` is present. `git reset` asks when `--hard` or an abbreviation from `--h` on is present (tried here: `--h` and `--ha` run a hard reset).

Files: add `tests/test_guard_unseen_writes.py`; change `template/claude/hooks/guard.py` (the function, its call, the docstring line), reinstall `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `docs/decision-log.md` (the step-10 entry). No data changes, no new interfaces, one new ask text.

Constrained by: no accepted ADR. DEC-GRD-04 (done, option a), US-GRD-09 (done; its behavior for `git apply` and `patch` changes, the ticket stays as the record), US-GRD-15 and US-GRD-16 (ready, other parts of DEC-GRD-04, not touched here).

## Gaps found

- None

## Decisions

- The ask text and marker; abbreviations of `--apply` (from `--ap`) and `--hard` (from `--h`) count, an abbreviated `--check`/`--stat` does not; option scanning stops at `--` and skips values of value-taking options; any negation of `--check`, `--stat`, or `--numstat` asks (it reads against AC2's literal wording, the safe side); the ask is non-firm (sandbox relaxes it). Log: How US-GRD-14 was delivered

## Platform changes

- None

## Test changes

`tests/test_guard_unseen_writes.py`: after the freeze, five cases were added (no frozen test changed or removed): `--stat --no-stat`, `--check --no-check`, `--numstat --no-numstat`, `--check --no-ch` in the asking list, and `--check --no-add` in the allowed list. Reason: the final review's critical finding that a negated option turns `git apply` back on and a patch writes with no ask.

## Review report

Plan review (CRITICAL 0, WARNING 6, SUGGESTION 2): the reason marker was made exact; the AC2 tests assert `allow` outright; abbreviation rows and prefix lengths were added and stated; option scanning stops at `--` and skips option values; the sandbox behavior was stated as a normal ask and tested; Decisions lists the agent's choices; wrapper and nested shapes were added as rows.

Tests review (CRITICAL 0, WARNING 3, SUGGESTION 3; the first run was cut off by a dropped connection and rerun): added `--apply` after the file, a non-vacuous sandbox test, pipeline and chain cases, an over-asking guard for clean chains, the file-named-like-a-flag cases in their own test, and an abbreviated `--check`. Not applied: tagging the two non-criterion tests (they are deliberate guards, noted in the log).

Diff review, round 1 (CRITICAL 1, WARNING 0, SUGGESTION 1): CRITICAL fixed in 9288efe: `git apply --stat --no-stat` applies the patch, so any negation of the read-only options asks; five tests added (see Test changes). SUGGESTION: `patch --dry-run -o <file>` writes its output file; noted in a code comment and the log, since AC2 allows the form.

Diff review, round 2 (CRITICAL 0, WARNING 2, SUGGESTION 2): WARNING: negation rule against AC2's literal text, and an out-of-date Decisions and Test changes: both now recorded here and in the decision log. SUGGESTION: tag the two non-criterion tests: not applied (reviewed tests). SUGGESTION: `guide/agents.md` list: added a line.

Reviewed commit: 9288efe155d33cfb92e8e2fa2e3e04a6b0c9396c
CRITICAL: 0, WARNING: 2, SUGGESTION: 2

## Checks

- `deliver.py check`: PASS, 386 passed (run after the negation fix).
- `gate red` before implementing: PASS, with 72 failing subtests (the first 54 plus the added cases) across the three criterion tests.
- By hand: ran about 60 commands through the real hook and the forms against real git 2.39 and GNU patch (the reviewer and I); `git apply --stat --no-stat` changed the file, which is why the negations ask.
