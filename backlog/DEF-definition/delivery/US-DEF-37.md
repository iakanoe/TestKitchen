# Delivery record: US-DEF-37

- Branch: `us-def-37-let-a-fully-replaced-done-story-pass-readiness`
- Ticket: US-DEF-37
- Change request: #81 https://github.com/iakanoe/TestKitchen/pull/81

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DEF-37 Let a fully replaced done story pass readiness (requirement DEF-R56). Status: `done`.

## Plan

All new tests are in `tests/test_def_replaced_story_readiness.py`. Each builds a small project from the baseline of `tests/test_backlog_check.py` (`Base`, `BASELINE`) and the fixture helpers (`tests/helpers/kitchen_project.py`: `ticket`), changes one ticket, and runs `backlog_check.py` as a subprocess, the way `tests/test_def_replaces.py` does. The file carries no no-trace marker, so its test names are real tags of US-DEF-37, and ticket references such as `US-PAY-01/AC2` are joined from parts so this repository's own trace scan never reads them as tags. The replacing tickets named in placeholders are ones the baseline already has (`US-PAY-01`, `TASK-PAY-02`), so no test depends on whether the named ticket exists (US-DEF-38 may later check that). The error under test is the existing one, `needs at least one live acceptance criterion`. A story or task is built with every criterion as a `(removed 2026-12-14, ...)` placeholder, so no criterion is live.

`gate red` needs a failing test per criterion, and AC2 and AC3 describe an error that is reported today. So every AC2 and AC3 test is a pair: it asserts the error for the denied ticket and also that the same ticket with every criterion crossed out as replaced and status `done` passes. The second half fails today, so the test proves the new boundary and not a rule that already holds.

| Criterion | Tests |
| --- | --- |
| US-DEF-37/AC1 | Allowed: a `done` story with two criteria, both `(removed 2026-12-14, replaced by US-PAY-01)` → exit 0, no ERROR; a `done` task with one such criterion → exit 0; replaced by different tickets (`US-PAY-01`, `TASK-PAY-02`) → exit 0; a `done` story with one replaced criterion and one live criterion → exit 0 (unchanged). The match is textual: no test asserts what happens for an ID of a ticket that does not exist (the gap is US-DEF-38). |
| US-DEF-37/AC2 | Denied, each paired with its all-replaced twin: a `done` story with no criterion at all; one replaced criterion and one `(removed 2026-12-14, no longer needed)`; all criteria removed for another reason; `(removed 2026-12-14, replaced by)` with no ID; `replaced by US-PAY-01 and TASK-PAY-02` (two IDs); `replaced by AC4` and `replaced by` a ticket-and-criterion reference (not a ticket ID); a malformed ID (`US-PAY-1`, `us-pay-01`); one valid ID followed by more text (`replaced by US-PAY-01 (see notes)`, `replaced by US-PAY-01.`, `replaced by US-PAY-01, done`); `(removed 2026-12-14, not replaced by US-PAY-01)`. Each exits 1 with the existing error. |
| US-DEF-37/AC3 | Denied, each paired with the `done` twin: a `ready` story and an `in-progress` story (with `refined`) whose every criterion is replaced; the same two statuses for a task; a `ready` story with a replaced and an other-reason criterion; a `ready` story with none at all. Each exits 1 with the existing error. |

Files to change: `tests/test_def_replaced_story_readiness.py` (new); `template/scripts/backlog_check.py` (`Ticket.removed` keeps the text of each crossed-out criterion; a `REPLACED_BY` pattern accepts exactly `(removed YYYY-MM-DD, replaced by <ticket ID>)` with a ticket ID (whatever `kitchen_lib.TICKET_ID` accepts, so no new rule about epics) and nothing after it; `_readiness` skips the error for a `done` story or task with at least one criterion, all of them replaced; the module docstring and the comment say why); `template/backlog/README.md` and `guide/concepts.md` (the "Readiness" text); `CHANGELOG.md`; the root copies (`scripts/backlog_check.py`, `backlog/README.md`, `kitchen.lock`) through `python3 init.py update --source . --yes`; and `backlog/DEF-definition/US-DEF-06-enforce-readiness.md` (AC2 crossed out as `(removed <today>, replaced by US-DEF-37)`, as `backlog/README.md` says). `tests/test_backlog_check.py` needs no change: its only no-live-criterion case is a `ready` story, which AC3 keeps an error.

Data changes: none. Interfaces: the `backlog_check.py` command and its error text are unchanged; only a case that was an error no longer is. No user-visible text changes.

Constrained by: no accepted ADRs. Related: DEF-R56 (replaced DEF-R09), US-DEF-06/AC2 (replaced by this ticket), US-DEF-33 (checks `replaces:` from the replacing ticket's side), US-DEF-38 (draft, the placeholder-side check). Unblocks US-CONF-20.

## Gaps found

- US-DEF-38 (draft, filed before this delivery): nothing checks from a `replaced by <ID>` placeholder that the named ticket exists, is done, and lists the criterion. Until it is delivered, a hand-written placeholder with a well-formed ID passes this ticket's rule.

## Decisions

- The ID after `replaced by` is whatever `kitchen_lib.TICKET_ID` accepts (an epic ID too); the placeholder is matched literally, so a looser spelling fails closed; `Ticket.removed` keeps each crossed-out criterion's text; the AC2 and AC3 tests are pairs with an all-replaced `done` twin, because those errors already held. Log: US-DEF-37 the readiness check accepts a fully replaced done story

## Platform changes

- None

## Test changes

None

## Review report

Plan review (`plan` mode): CRITICAL 0, WARNING 2, SUGGESTION 2. Taken: denied cases for one valid ID followed by text and for malformed IDs were added; the plan now says the test file carries no no-trace marker and uses IDs the baseline already has. The warning about epic IDs: I first planned to exclude them and test it, then dropped both after the tests review, since no criterion states it.

Tests review (`tests` mode): CRITICAL 1, WARNING 1, SUGGESTION 3. Taken: the literal `DEC-PAY-01` in the test file made this repository's own backlog check fail (CRITICAL), so fixture IDs of tickets that do not exist here are joined from parts; the epic exclusion and its test were removed (WARNING), and the pattern accepts whatever `kitchen_lib.TICKET_ID` accepts; a comma-separated two-ID case and an all-other-reasons case for `ready` and `in-progress` were added. Not taken: the diagnostic order of the pair tests (the twin runs first), harmless.

Diff review (`diff` mode): no CRITICAL and no WARNING. Two SUGGESTIONs, not taken: the test file's docstring says "story, task, decision, or spike ID" next to "whatever `TICKET_ID` accepts" (the file is frozen; the log entry states that epic IDs are accepted), and the placeholder needs single spaces (it fails closed, which the log entry records).

Reviewed commit: 149d357480725cb2814ed12d3400f1cb8d600684
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

`python3 scripts/deliver.py gate red US-DEF-37` before implementing: `PASS red: every live criterion of US-DEF-37 has a failing tagged test` (16 tests, 28 failures counting subtests, all on the all-replaced twins). `python3 scripts/deliver.py check`: `PASS check` (506 passed). `python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings (decided DECs to revisit, the same count as before), with US-DEF-06/AC2 crossed out. `python3 init.py update --source . --yes`: doctor passes, and the root copies equal `template/`. By hand: not tried outside the tests, which run `backlog_check.py` as a subprocess on throwaway projects.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
