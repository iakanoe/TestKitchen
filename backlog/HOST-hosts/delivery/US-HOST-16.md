# Delivery record: US-HOST-16

- Branch: `us-host-16-list-open-change-requests-with-their-comments`
- Ticket: US-HOST-16
- Change request: #121

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-HOST-16 List open change requests with their comments (requirements HOST-R32). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-HOST-16/AC1 | New `tests/test_host_change_request_comments.py`, fake `gh`. Allowed: requests come back as `OpenChangeRequest(number, branch, comments)` in gh's order (numbers deliberately not sorted), from exactly one call with exactly the argv of the command; bodies kept verbatim (leading/trailing space, newlines, CRLF, empty string, and non-ASCII printed as raw UTF-8, read in a child process whose locale encoding is ASCII); comments sorted by `createdAt` as strings (input out of order; two values whose string order differs from their time order); equal `createdAt` keeps gh's order; a request with no comments; extra keys ignored. |
| US-HOST-16/AC2 | Output empty, whitespace only, `null`, `[]` each give an empty list. Denied neighbours are under AC3. |
| US-HOST-16/AC3 | Each wrong shape raises HostError (not NotSupported) naming the command: two JSON documents (`[] []`, `null null`); not a list (object, string, number, boolean, including the falsy `{}`, `""`, `0`, `false`); entry not an object; `number` missing, `2.0`, `true`, `0`, `-1`, `"2"`, `null`; `headRefName` missing, not a string, `""`; `comments` missing, `null`, not a list (including `{}`, `""`, `0`, `false`); comment not an object; `body` and `createdAt` missing or not a string. Every per-entry case sits second in the list and asserts the full command, the entry position, and the field name where there is one. |
| US-HOST-16/AC4 | GitLab raises NotSupported with the message; the fake CLI log is empty. |
| US-HOST-16/AC5 | Manual raises NotSupported with the message; the fake CLI log is empty. |
| US-HOST-16/AC6 | `gh` absent from PATH: HostError with the existing "`gh` is not installed or not on PATH" message; `gh` exiting non-zero: HostError naming the full command and carrying stderr; output that is not JSON (text, truncated, JSON then text): HostError naming the command. |

Files:

- `template/scripts/hosts.py`: `OpenChangeRequest` dataclass; `Host.open_change_requests()` (manual: NotSupported), GitHub and GitLab overrides; a strict parser for the `gh pr list` output; this call's output is decoded as UTF-8 (`kitchen_lib.run` gains an `encoding` argument);
- `template/scripts/kitchen_lib.py` (that argument); docstring; one recorded `pr list` sample with comments in `self_test`.
- `tests/test_host_change_request_comments.py` (new).
- `guide/hosts.md` (adapter interface, the GitHub command, "Adding a host"), `backlog/HOST-hosts/epic.md` (description), `CHANGELOG.md` (Unreleased).
- Reinstall with `python3 init.py update --source . --yes`: `scripts/hosts.py`, `scripts/kitchen_lib.py` and `kitchen.lock`.

Data changes: none.

Interfaces: new public method `Host.open_change_requests() -> list[OpenChangeRequest]`, read-only, called by the delivery scripts (the consumer is US-DLV-51; nothing calls it in this change).

User-visible: the two NotSupported messages (given by AC4, AC5) and the HostError for a wrong shape: "`<command>` printed an unexpected shape: entry N of the list: `<field>` ...". N counts from 1. A fault of the whole document (more than one JSON document, not a list) has no entry or field, so the message names the command and says what the document was. An entry that is not an object reads "entry N of the list is not an object". A comment's fault names `comments[M]` (not an object), `comments[M].body` or `comments[M].createdAt`, M counting from 1. These wordings are logged as decisions.

Constrained by: no accepted ADR. DEC-HOST-03 (deferred) concerns reading one change request and is not decided here. No open DEC (DEC-DEF-08, DEC-DLV-09, DEC-DLV-10, DEC-INST-06) touches this.

## Gaps found

- SPK-HOST-04: the other host CLI and git reads are decoded with the locale's encoding, and the listing's error output, if not UTF-8, would be reported as "not JSON" (unverified; read from the code).

## Decisions

- Wrong-shape error wording, with entry and comment positions counted from 1, and no entry or field for a fault of the whole document. Log: US-HOST-16: listing open change requests with their comments
- The listing decodes `gh`'s output as UTF-8 whatever the locale is (`kitchen_lib.run` gains an optional `encoding`). Log: US-HOST-16: listing open change requests with their comments
- `hosts.py --self-test` gains a recorded `pr list` sample with comments. Log: US-HOST-16: listing open change requests with their comments

## Platform changes

- None

## Test changes

None

## Review report

Plan review (CRITICAL: 0, WARNING: 2, SUGGESTION: 3):

- WARNING, the non-ASCII case did not test decoding, which used the locale's encoding: fixed. The test prints raw UTF-8 and reads it under an ASCII locale, and the call decodes UTF-8.
- WARNING, the wording choices were not listed as decisions: fixed (Decisions, decision log).
- SUGGESTION, messages for a non-object entry or comment undefined: fixed in the plan.
- SUGGESTION, falsy non-lists not covered: fixed in the tests.
- SUGGESTION, assert the full command and stderr: fixed in the tests.

Tests review 1 (CRITICAL: 0, WARNING: 1, SUGGESTION: 2):

- WARNING, faults always at entry 2 and comment 2: fixed with a test at other positions, before the freeze.
- SUGGESTION, record the UTF-8 decoding and file the other reads: done (decision log, SPK-HOST-04). Its note that the locale test's precondition fails where the C locale is already UTF-8: noted, not changed.
- SUGGESTION, the tests pin a message format: recorded as a decision.

Tests review 2 (CRITICAL: 0, WARNING: 1, SUGGESTION: 1):

- WARNING, the tests require a message format and comment position AC3 does not state: recorded as a decision (decision log).
- SUGGESTION, no test for bytes that are not UTF-8: noted. The code raises the "not JSON" HostError for them; no test.

Final review 1 (reviewed f00abdf5de5dc091a2f5e326b0eb25a9e51c5dc0; CRITICAL: 0, WARNING: 0, SUGGESTION: 2):

- SUGGESTION, the `NotSupported` docstring was out of date: fixed, then reviewed again.
- SUGGESTION, no decision-log entry yet: written at capture.

Final review 2:

- SUGGESTION, no decision-log entry yet: written at capture.
- SUGGESTION, a non-UTF-8 byte on `gh`'s stderr is reported as "not JSON": filed in SPK-HOST-04.

Reviewed commit: ba40e0b9780f5d74b95f2ac21add0ff71ea019bd
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check` on ba40e0b: PASS, 679 tests passed; `backlog_check.py` 0 errors.
- `gate red US-HOST-16` before implementing: PASS (all 19 tests failing; the method did not exist).
- By hand: `GitHub.open_change_requests()` against this repository listed this pull request with its branch and no comments. A real request with several comments was not tried (order and long threads: SPK-HOST-03).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
