# Delivery record: US-DLV-51

- Branch: `us-dlv-51-list-parked-tickets-in-status`
- Ticket: US-DLV-51
- Change request: #122

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-51 List parked tickets in status (requirements DLV-R91). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-DLV-51/AC1 | `tests/test_dlv_status_parked.py`: allowed: a draft and a ready request with markers list their tickets in natural ID order (US-PAY-2 before US-PAY-10) as `  <ID> (branch `<branch>`): <reason>` under `PARKED <n>`, between OPEN DECISIONS AND SPIKES and GAPS; a ticket whose status in the checkout is `ready` (what a real park leaves on the default branch) is listed; an ordinary reply after the marker does not hide it; two requests on one branch give `PARKED 1` and one line; limits: reason is trimmed and only the first line (also with CRLF); latest marker within a request; highest number among the marked requests on one branch (a higher unmarked one does not count), whatever order the host lists them |
| US-DLV-51/AC2 | `tests/test_dlv_status_parked.py`: empty: no open requests, and open requests with no marker, print `PARKED 0` in the same position |
| US-DLV-51/AC3 | `tests/test_dlv_status_parked.py`: denied: `parked:`, a leading space, `Note: PARKED:`, `PARKED:` on a later line, no comments, a branch matching no ticket (or an epic's name) list nothing |
| US-DLV-51/AC4 | `tests/test_dlv_status_parked.py`: limit: `PARKED:` alone, and followed only by blanks before more lines, gives `(no reason given)` |
| US-DLV-51/AC5 | `tests/test_dlv_status_parked.py`: denied: GitLab, a missing `gh`, a failing `gh` with a multi-line message, and output of an unexpected shape each print one `NOTE parked tickets not read: <first line>` in the same position, no `PARKED` line, exit 0 |
| US-DLV-51/AC6 | `tests/test_dlv_status_parked.py`: empty: manual host prints no `PARKED` and no parked NOTE and calls no CLI |

Files: `template/scripts/deliver.py` (a helper that turns the listed requests into `{branch: reason}` and one that prints the section from `cmd_status`, module docstring), `template/AGENTS.md.tmpl` (its `deliver.py status` line), `README.md`, `guide/workflow.md`, `CHANGELOG.md` (new entry, and the US-HOST-16 entry's "no command calls it yet" is no longer true), the root copies through `init.py update`, and the new test file.

Data changes: none.

Interfaces: `deliver.py status` output only. It reads `Host.open_change_requests()` (HOST-R32), catches `HostError` (`NotSupported` included), and chooses silence over the NOTE by the configured host `manual`. Read-only; anyone who runs the script.

User-visible: the `PARKED <n>` section, its lines, `(no reason given)`, and `NOTE parked tickets not read: ...`, all as the criteria word them.

Constrained by: no accepted ADR exists. No open DEC applies. SPK-HOST-03 (open): until decided, what US-HOST-16 returns is read.

## Gaps found

- A change request from a fork with a ticket's branch name may claim or mark that ticket (not tried): SPK-DLV-11.
- A park comment beyond what `gh` returns for a long thread is not seen, with no NOTE (already filed): SPK-HOST-03.

## Decisions

- A control character (a tab apart), or a character stdout's encoding lacks, in a printed reason or error prints as `?`. Log: US-DLV-51: status lists the parked tickets
- The root `AGENTS.md` status line was merged by hand from the copy `init.py update` wrote beside it; the guard's sandbox opt-in let it through. Log: US-DLV-51: status lists the parked tickets

## Platform changes

- None

## Test changes

- `tests/test_dlv_configured_remote.py`: `status` now makes a second `gh pr list` call (the comments), which the fixture's fake `gh` did not answer, so AC5 printed a NOTE where US-DLV-46/AC6 asserts none. The fixture answers it with an empty list; no assertion changed.
- `tests/test_dlv_status_parked.py`: two tests added for the findings of the final reviews (an encoding that lacks a character; control characters). No existing test changed after the freeze.

## Review report

Plan review (CRITICAL 0, WARNING 2, SUGGESTION 2):

- WARNING, no test listed a ticket whose status is `ready` in the checkout: added to the plan and tested.
- WARNING, no test put an ordinary reply after the marker: added to the plan and tested.
- SUGGESTION, assert `PARKED 1` with two requests on one branch: done.
- SUGGESTION, control characters and unencodable characters in a reason: fixed after the final reviews.

Tests review 1 (CRITICAL 1, WARNING 2, SUGGESTION 1):

- CRITICAL, a literal decision ID in the fixture failed `backlog_check.py`: the fixture ticket was removed.
- WARNING, the ordering test used an invalid ticket ID: now 99 and 100.
- WARNING, the highest-number rule was not separated from the latest comment: fixture changed.
- SUGGESTION, only `ready` stories were listed: an `in-progress` spike added.

Tests review 2 (CRITICAL 0, WARNING 0, SUGGESTION 2):

- SUGGESTION, an empty latest marker after one with text: test added.
- SUGGESTION, a `done` ticket with a marked request: test added.

Tests review 3 (CRITICAL 0, WARNING 1, SUGGESTION 1):

- WARNING, no reason held a colon: added.
- SUGGESTION, the NOTE line was not asserted whole: the GitLab case now does.

Diff review 1 (CRITICAL 0, WARNING 1, SUGGESTION 2):

- WARNING, `status` crashed on a reason stdout cannot encode: fixed, with a test.
- SUGGESTION, control characters reach the terminal: fixed (see review 2).
- SUGGESTION, a fork's request can mark a ticket: filed as SPK-DLV-11.

Diff review 2 (CRITICAL 0, WARNING 1, SUGGESTION 0):

- WARNING, control characters in a reason reach the terminal: fixed, with a test.

Diff review 3 (CRITICAL 0, WARNING 0, SUGGESTION 2):

- SUGGESTION, the `?` replacement needs a decision-log entry and both test files listed: done.
- SUGGESTION, invisible format characters (category `Cf`, such as a right-to-left override) still pass through: noted, not changed; no criterion asks for it, and the decision-log entry says so.

Reviewed commit: b43b9538d80ef75be4d52bf471a7c61c3ac948f3
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS, 697 tests passed.
- `gate red US-DLV-51` before implementing: PASS (16 tests in the new file, 15 failing; the one passing is the manual host's silence, and AC6's other test failed).
- By hand: `python3 scripts/deliver.py status` in this repository, against real GitHub, printed `PARKED 0` between the decisions and the gaps.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
