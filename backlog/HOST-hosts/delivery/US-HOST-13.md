# Delivery record: US-HOST-13

- Branch: `us-host-13-report-unreadable-host-cli-output`
- Ticket: US-HOST-13
- Change request: #44

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-HOST-13 Report unreadable host CLI output (requirements HOST-R26). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-HOST-13/AC1 | Through `get_host(...).open_branches()` with the fake CLIs (exit 0): `gh pr list` printing text that is not JSON (`gh: warning: update available`, `<html>`, a truncated `[{"headRefName": "a"`, JSON followed by text) raises `hosts.HostError` whose message names the command (`gh pr list`); the same for `glab mr list` on its first page and on a later page (page 1 full, page 2 text). Allowed, not raised: empty output and whitespace-only output (no open change requests, today's behavior, the ticket's open question), `[]`, and valid JSON. |
| US-HOST-13/AC2 | Through `get_host(...).view(7)`: `gh pr view` and `glab mr view` printing text, truncated JSON, or nothing at all raise `HostError` naming the command (`gh pr view`, `glab mr view`); `gh pr view` or `glab mr view` printing a JSON object followed by text, or two JSON objects (more than one JSON value, which is no single document), raise `HostError` too; the GitLab jobs call `glab api --paginate projects/:fullpath/pipelines/55/jobs` printing text, or JSON followed by text, raises `HostError` naming `glab api --paginate` and the jobs path. Not raised: the jobs call printing nothing or `[]` (no jobs), and the existing valid outputs. |

Not criteria, kept so the fix stays narrow (these few cases carry no criterion tag, as earlier tickets' did): a CLI that exits non-zero still raises the existing `failed:` HostError (US-HOST-03); `deliver.py next` and `status` already turn any HostError into their own message (US-DLV-01/AC5, US-DLV-20/AC2, proved by `tests/test_deliver.py`), so no script test is added here; the two scripts are tried by hand with a fake `gh` printing text, under Checks. Valid JSON of the wrong shape (`[]` or `null` from `pr view`) is JSON, so this ticket does not touch it; it is filed as a gap below.

Design: in `template/scripts/hosts.py`, a `Host._json(args, out, empty_ok)` beside `_cli` parses the CLI's output with `_json_values` and raises `HostError(f"`{cli} {args}` printed output that is not JSON")` on a `ValueError` (`json.JSONDecodeError`); the message carries the command and no part of the output, so a banner or an error page never reaches a terminal or the `status` NOTE. The list calls (`gh pr list`, each `glab mr list` page) and the jobs call use `empty_ok=True` (their output may be empty, as today; `_json_values` already returns no values for whitespace); a comment at that seam says empty output stays as it is until a real glab project shows what it prints (in words: the installed script must not name this repository's tickets, which `backlog_check.py` would read as mentions that must exist). The two `view` calls use `empty_ok=False` and require exactly one JSON value, as the `json.loads` they replace did. `_items` is unchanged; callers pass it the parsed values.

Files: add `tests/test_host_unreadable_output.py`; change `template/scripts/hosts.py` (the helper, its calls, a `self_test()` case for it as US-HOST-08 does for the other parsing, and the two docstrings that say a HostError means the CLI is missing, signed out, or failed: `HostError` and `Host.view`'s header line); reinstall `scripts/hosts.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `docs/decision-log.md` (the step-10 entry). `guide/hosts.md` was read: it lists no host error text, so it needs no change (rechecked at step 9). No data changes, no new interfaces, one new error text.

Constrained by: no accepted ADR. DEC-HOST-01 (done, the fix decided 2026-11-25), SPK-HOST-01 (draft: what `glab` prints for an empty list; until decided, empty output counts as no open change requests), US-HOST-02 and US-HOST-03 (done; their behavior for this case is left to their Notes), US-DLV-01 and US-DLV-20 (done; their messages for a HostError).

## Gaps found

- Valid JSON of the wrong shape (`null`, `[]`, or a string from `gh pr view` or `glab mr view`) still ends in a traceback; HOST-R26 covers only output that is not JSON. DEC-HOST-03 (draft) holds it.

## Decisions

- The wording of the new error text (it names the command and carries none of the output), the rule that `view` needs exactly one JSON value, empty list output staying "no change requests", and the self-test case. Log: How US-HOST-13 was delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (before the claim): CRITICAL 2, WARNING 2, SUGGESTION 2.
- CRITICAL, scope creep: the plan refused valid JSON that is not an object, which no criterion asks for. Done: the refusal and its tests are dropped.
- CRITICAL, an unfiled gap and decision: the wrong-shape gap was in the plan text but filed nowhere. Done: filed as DEC-HOST-03, and the wording choices are listed under Decisions.
- WARNING, `view` and several JSON values: the plan did not say what `view` does with two documents or a document followed by text. Done: `view` requires exactly one JSON value; the two cases are tested.
- WARNING, the quoted snippet of the CLI's output was a user-visible choice that could echo a banner. Done: the snippet is dropped; the message names the command only.
- SUGGESTION, a comment at the empty-output seam. Done (in words, see Plan).
- SUGGESTION, the docstrings and a self-test case. Done; `guide/hosts.md` lists no host error text and is unchanged.

Tests review (before the freeze): CRITICAL 0, WARNING 2, SUGGESTION 2.
- WARNING, an imported `TestCase` ran a second time. Done: the module is imported, and only the test-free `HostCase` is bound.
- WARNING, two script-level tests pinned behavior outside the criteria. Done: removed; the two scripts were tried by hand (see Checks).
- SUGGESTION, the command name also matches the `failed:` message. Done: each test checks the error is not the `failed:` one and that the fake CLI was called.
- SUGGESTION, valid JSON of the wrong shape. Done: filed as DEC-HOST-03.

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 0, SUGGESTION 2.
- SUGGESTION, valid JSON of the wrong shape still ends in a traceback. Filed in DEC-HOST-03.
- SUGGESTION, `guide/hosts.md` could say unreadable output is a host error. Noted, not applied; the CHANGELOG covers it.

Reviewed commit: 3b86ba1b2427bb07408fd0d36bcda592447928ce
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py gate red US-HOST-13` before implementing: `PASS red: every live criterion of US-HOST-13 has a failing tagged test` (the tests that expect a HostError failed with a raw `JSONDecodeError`; the two that keep empty and valid output working passed).
- `python3 scripts/deliver.py check`: `PASS check`, 407 passed in 105 s. An earlier run failed `test_framework_files_listed_in_kitchen_lock_are_not_scanned` because a new comment in the installed script named a decision of this repository; the comment was reworded and the run repeated.
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, with a fake `gh` that exits 0 and prints a banner: `python3 scripts/deliver.py next` printed `FAIL cannot tell which branches are taken: \`gh pr list --state open --json headRefName --limit 1000\` printed output that is not JSON`, and `status` printed `NOTE claimed branches read from the last fetch: …` with the same text; neither printed a traceback.
