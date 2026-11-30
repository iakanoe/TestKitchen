# Delivery record: US-GRD-11

- Branch: `us-grd-11-ask-after-a-cd-the-guard-cannot-follow`
- Ticket: US-GRD-11
- Change request: #37

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-11 Ask after a cd the guard cannot follow (requirements GRD-R32). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-11/AC1 | `tests/test_guard_cd.py`: `cd /tmp && cd - && echo x > kitchen.yml` asks (denied case); a write before `cd -` (`echo x > notes.txt && cd /tmp && cd -`) stays allowed; `cd - && echo x > notes.txt` asks (every later write asks) and `cd - && ls` stays allowed (reads are free); the folder stays unknown after a later plain `cd` (`cd - && cd backlog && echo x > notes.txt` asks); run through the hook, as users' calls are. |
| US-GRD-11/AC2 | Same file: `pushd /tmp && popd && echo x > kitchen.yml` asks; `echo x > notes.txt && pushd /tmp && popd` stays allowed. |
| US-GRD-11/AC3 | Same file: `(cd /tmp) && echo x > kitchen.yml` and `{ cd /tmp; } && echo x > kitchen.yml` ask; a write inside the group after the cd asks; `echo x > notes.txt && (cd /tmp)` stays allowed (the ticket's note); a plain `cd docs && echo x > product.md` still asks and `cd backlog && echo x > notes.txt` stays allowed (US-GRD-09/AC4 unchanged). |
| US-GRD-11/AC4 | Same file: `sh -c 'cd /tmp' && echo x > kitchen.yml` for each of `sh bash zsh dash ksh`; `echo $(cd /tmp) && echo x > kitchen.yml` and the backtick form ask; `echo x > notes.txt && sh -c 'cd /tmp'` and `echo x > notes.txt && echo $(cd /tmp)` stay allowed; a write inside the scope after the cd asks (`sh -c 'cd /tmp && echo x > notes.txt'`, `(cd /tmp; echo x > notes.txt)`). |
| US-GRD-11/AC5 | Same file: `cd /tmp | true && echo x > kitchen.yml` and `true | cd /tmp && echo x > kitchen.yml` ask; `echo x > notes.txt && cd /tmp | true` stays allowed; `a || cd /tmp && echo x > notes.txt` is no pipeline stage: the `cd` is plain and `notes.txt` stays allowed; `true |& cd /tmp && echo x > kitchen.yml` asks (`|&` is a pipe); the folder stays unknown after a later plain `cd` following a subshell cd (`(cd /tmp) && cd backlog && echo x > notes.txt` asks). |

Files: `template/claude/hooks/guard.py` (the lexer marks commands in `( )`, `{ }`, pipeline stages, `-c` scripts and `$(…)`/backticks as scoped; command substitutions are read right after their owner so order is kept; `guard_writes` sets the folder to unknown after `cd -`, `popd`, or a scoped `cd`/`pushd`; the module docstring says so); the installed root copy `.claude/hooks/guard.py` through `init.py update` only; `tests/test_guard_cd.py` (new); `docs/decision-log.md` (a delivery entry at capture: lexer choices, order of substitutions, `|&`, reading `cd` in `-c`/pipeline writes as unknown); `guide/` mentions if any state the old behavior.
Data changes: none. Interfaces: the PreToolUse hook only. User-visible: the existing ask text "This command writes after `cd` to a folder known only at run time; …" is reused.
Constrained by: no accepted ADR; DEC-GRD-01 (done, option (a)); US-GRD-09 (done).

## Gaps found

- None

## Decisions

- The lexer marks scoped commands, `$(…)` texts are read right after their owner, `&` and `<(…)` count as scoped. Log: How US-GRD-11 was delivered

## Platform changes

- None

## Test changes

None

## Review report

- Plan review (earlier session): 0 critical, 3 warnings, 2 suggestions; all worked into the plan above.
- Tests review: 0 critical, 1 warning (backtick and `$(…)` cases asked at red for the `kitchen.yml` write alone, so backticks were unproven): fixed with cases that write `notes.txt`. Suggestion (the `a || cd /tmp` case pins behavior beyond the criteria): kept, the plan review asked for it. Suggestion (no `-c` script without a `cd`): added `sh -c 'true' && echo x > notes.txt`.
- Diff review: no findings.

Reviewed commit: 9a33fb7c96485584efa8fc0cd75d6a6618ad422c
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `gate red` before implementing: PASS, every live criterion has a failing tagged test (6 of 11 tests failed, all `'allow' != 'ask'`).
- `python3 scripts/deliver.py check`: PASS, 374 passed.
- By hand: `echo x > notes.txt && (cd /tmp)` and `cd backlog && echo x > notes.txt` stay allowed, and the five calls from the criteria ask, through the installed hook (the tests run exactly that).
