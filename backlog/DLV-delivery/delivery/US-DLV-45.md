# Delivery record: US-DLV-45

- Branch: `us-dlv-45-list-replaced-tickets-in-the-context`
- Ticket: US-DLV-45
- Change request: #60

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-45 List replaced tickets in the context (requirements DLV-R71). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-DLV-45/AC1 | `tests/test_dlv_context_replaces.py`, through `deliver.py context` run as a subprocess in a throwaway project (`tests/helpers/kitchen_project.py`): the fixture story lists `replaces: [<T>/AC1]` and `<T>` is a done story titled "Old rule"; the "Related tickets" section is exactly `- <T> (Old rule): done; replaces AC1`. Also with `<T>` in-progress (the status shown is the live one). |
| US-DLV-45/AC2 | Same file. `replaces:` names `<T>/AC2` and `<T>/AC4` in each of the orders and repetitions `2,4`, `4,2`, `2,4,2,4`, and `10,4,2,4,10` (the last checks numeric, not text, order, `AC2` before `AC10`): one line, `- <T> (Old rule): done; replaces AC2, AC4` (or `AC2, AC4, AC10`), each criterion once. A second test replaces criteria of two tickets (listed in reverse, interleaved): one line each, in ticket order. |
| US-DLV-45/AC3 | Same file. `<T>` also named in the body, in `blocked_by`, in `fixes`, and in all three at once: the section has exactly one line for it, with the `; replaces AC1` suffix. A second test with another related ticket named in the body checks the order stays that of `ticket_sort_key` (the replaced ticket, numbered lower, before the neighbor, which an append-last implementation would get wrong) and that only the replaced ticket's line gains the suffix. |
| US-DLV-45/AC4 | Same file. `replaces: [<GONE>/AC3]` where `<GONE>` has no ticket file (it is not named elsewhere; the code path is the one AC3 covers for an existing ticket): the section is exactly `- <GONE>: does not exist; replaces AC3`; with `AC3, AC1, AC3` it is `...; replaces AC1, AC3`. |
| US-DLV-45/AC5 | Same file. `<T>` has ten criteria and `replaces:` names `<T>/AC11` (and, separately, `<T>/AC99`): the line still reads `- <T> (Old rule): done; replaces AC11` (`backlog_check.py` is what rejects it, as the ticket's notes say). |

Also, untagged (the ticket's notes give it no criterion): a malformed `replaces:` entry (`not-a-reference`, a bare ticket ID, `<T>/AC`) is skipped and the valid entry is still listed (it fails today only because the valid entry is not listed yet).

Files: `template/scripts/deliver.py` (`cmd_context`: collect the replaced criteria per ticket from `replaces:` with the same `AC_REF.fullmatch` the `fixes:` lines use, add those tickets to the related set, and print `; replaces AC<n>, ...` after the status or after `does not exist`; the criteria are a set of integers printed in numeric order), installed into `scripts/deliver.py` by `python3 init.py update`; `tests/test_dlv_context_replaces.py`; `template/playbooks/deliver.md` step 1 (one clause saying `context` names the replaced criteria on the related-ticket lines: no criterion asks for it, but step 1 says what `context` prints, and AGENTS.md's "Document everything" asks for the text to follow the command), installed into `playbooks/deliver.md` by `python3 init.py update --source .` (from this checkout, not a pinned release); `CHANGELOG.md` (`## Unreleased`, Changed: the context output, citing DLV-R71, DEC-DLV-04, US-DLV-45); the ticket (status); `docs/decision-log.md` (the delivery entry added at capture; `## Decisions` stays `None` because the choices left to the agent, the criteria order and the skipped malformed entries, were logged on 2026-12-01). No data changes. Interface: `deliver.py context <ID>`, read-only, run by agents and reviewers; nothing new about who may call it. User-visible text: the suffix `; replaces AC<n>` and the line `- <T>: does not exist; replaces AC<n>`, worded as AC1 to AC4 state them. `docs/requirements/DLV-delivery.md` (DLV-R05) is not touched: DLV-R71 adds to it and the person has approved that wording.

Constrained by: no ADRs; DEC-DLV-04 (done), implemented here through DLV-R71; US-DLV-03/AC5 (done, adopted; the lines of tickets without `replaces:` do not change, and the existing context test guards that).

## Gaps found

- None

## Decisions

- The playbook clause, the CHANGELOG entry, and where `cmd_context` records the DEC (not in the script comment, which the fixture-project scan would flag). Log: US-DLV-45 is delivered

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (CRITICAL: 0, WARNING: 1, SUGGESTION: 4):
- WARNING: no `CHANGELOG.md` entry in the plan. Fixed: added under `Unreleased`, `Changed`.
- SUGGESTION: the playbook clause has no criterion behind it. Fixed: the plan says why it is in scope (step 1 says what `context` prints; "Document everything").
- SUGGESTION: the log entry's purpose, with `## Decisions` as `None`. Fixed: the plan says the entry is the delivery entry; `## Decisions` later names it for the wording choices made here.
- SUGGESTION: a missing ticket also named in the body or `blocked_by` is untested. Noted, not taken: the code path is the one AC3 tests for an existing ticket.
- SUGGESTION: which source `init.py update` reads. Fixed: the plan says `--source .`.

**Tests review** (CRITICAL: 0, WARNING: 2, SUGGESTION: 2):
- WARNING: the ordering test could not tell sorting from appending (the neighbor sorted after the replaced ticket either way). Fixed: the neighbor is `US-PAY-11`, so the replaced `US-PAY-10` sorts first; an append-last implementation would fail.
- WARNING: the malformed-entry test's comment said it held on today's code, but it fails today. Fixed: the comment says it fails only because the valid entry is not yet listed.
- SUGGESTION: no test replaces criteria in two tickets. Fixed: a test with two tickets, listed in reverse and interleaved.
- SUGGESTION: the module docstring's `DEC-DLV-04` makes `backlog_check.py` warn that the DEC is decided. Noted: the warning is the revisit prompt, as in other test files.

**Final review** (CRITICAL: 0, WARNING: 0, SUGGESTION: 0). No finding.

Reviewed commit: c2bbb87cff305bf428af72b5e2b0668edbd1407e
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS, 435 passed (it failed once with 1 failed, 434 passed: a `DEC-DLV-04` mention in the `cmd_context` comment was scanned in a fixture project where that DEC does not exist; removed from the comment, reinstalled, rerun).
- `gate red US-DLV-45` before implementing: PASS, every live criterion has a failing tagged test (7 tagged tests failed, each on the missing line).
- By hand: `python3 scripts/deliver.py context <ID>` on this repository still prints its related tickets as before for a ticket with no `replaces:` (US-DLV-45 itself); the new lines are shown by the 8 tests, one per case.
- `python3 init.py update --source . --yes` installed `scripts/deliver.py` and `playbooks/deliver.md`; `doctor`: all checks passed. `python3 scripts/backlog_check.py` exits 0.
