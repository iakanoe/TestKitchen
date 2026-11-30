# Delivery record: US-DLV-41

- Branch: `us-dlv-41-refuse-a-delivery-that-leaves-replaced-criteria-live`
- Ticket: US-DLV-41
- Change request: #36

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-41 Refuse a delivery that leaves replaced criteria live (requirements DLV-R51). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-DLV-41/AC1 | `tests/test_dlv_gate_pr_replaces.py`, through `deliver.py gate pr --head=<rev>` run as a subprocess on a fixture branch built the way the workflow builds it (the helpers of `tests/test_deliver.py` and `tests/test_dlv_gate_pr_at_head.py`). The base holds a done story with live AC1 and AC2. Allowed: the fixture story replaces one of them, and in a second case both, each crossed out at `--head` as `(removed YYYY-MM-DD, replaced by <fixture ID>)`; the output has `PASS pr: <fixture ID>` and exit 0, also when run from the claim commit, where the criteria are still live. Contrast: a ticket with no `replaces:` passes as before. Denied (AC1 read strictly, as the owner approved on 2026-11-30): a replaced criterion crossed out naming another ticket (`US-PAY-77`, and `US-PAY-990`, which starts with the delivered ID), or giving another reason, prints exactly `FAIL <done ID>/AC<n> is crossed out but not as replaced by <ID>: cross it out as (removed YYYY-MM-DD, replaced by <ID>)` for it, no line for the one crossed out correctly, and exit 1; a placeholder with a malformed date is refused too. |
| US-DLV-41/AC2 | Same file. One replaced criterion still live at `--head` (the other crossed out): exactly the line `FAIL <done ID>/AC<n> is replaced but still live: cross it out as (removed YYYY-MM-DD, replaced by <fixture ID>)` for it, no such line for the crossed-out one, and exit 1. Crossed out only in the checkout (an uncommitted edit) but live at the head still fails. Both replaced criteria live: one FAIL line each. |

Files: `template/scripts/deliver.py` (`replaced_failures`, called from `gate_pr`), installed into `scripts/deliver.py` by `python3 init.py update`; `tests/test_dlv_gate_pr_replaces.py`; `template/playbooks/deliver.md` (step 10, "Replaced criteria") and `template/CONTRIBUTING.md` (the enforcement table), installed into the root copies; `guide/concepts.md` (the `deliver.py gate pr` row of the gates table); the ticket (AC1 wording, approved by the owner; status); `backlog/DLV-delivery/DEC-DLV-04-context-lists-replaced-tickets.md`; `docs/decision-log.md`. No data changes. Interface: `deliver.py gate pr`, run by CI and the agent; nothing new about who may call it. User-visible text: the two FAIL lines, worded as AC1 and AC2 state them.

Entries the check cannot resolve (not a criterion reference, or a ticket or criterion that does not exist at `--head`) are skipped by this check and left to `backlog_check.py`, which already reports each with its own error (US-DEF-33); an untagged plumbing test shows the gate prints no traceback and no refusal line for one.

Constrained by: no ADRs; DEC-DEF-04 (done); US-DEF-33 (done); TASK-DLV-02 (done); US-DLV-38 (done: `gate pr` reads tickets at `--head`).

## Gaps found

- `deliver.py context` does not list the tickets named in `replaces:` among related tickets (the ticket's Notes; no criterion asks for it): filed as DEC-DLV-04 (draft).

## Decisions

- US-DLV-41/AC1 is read strictly and reworded with the exact FAIL text, decided by Ianick Noejovich. Log: gate pr reads replaced criteria strictly
- The FAIL wording, the shared meaning of "crossed out" with `backlog_check.py`, and leaving unresolvable entries to `backlog_check.py`. Log: How US-DLV-41 was delivered

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (before the claim, in an earlier session): its findings were handled in the plan above (suggestion 3: a test shows the gate prints no traceback for an unresolvable entry). Its full report was not carried into this description.

**Tests review 1** (CRITICAL: 0, WARNING: 2, SUGGESTION: 1):
- WARNING: AC1 was reworded in the working tree with no recorded approval. Done: the owner approved option (a) and the exact wording in the session; recorded in the decision log ("gate pr reads replaced criteria strictly").
- WARNING: the "another ticket" case could not catch a prefix match. Fixed: added `US-PAY-990`.
- SUGGESTION: the unresolvable-entry test carried no tag. Tagged to AC2 at first; reverted after tests review 2.

**Tests review 2** (CRITICAL: 0, WARNING: 2, SUGGESTION: 2):
- WARNING: the unresolvable-entry test tagged AC2 cannot fail first and no criterion requires it. Fixed: untagged again (plumbing), and it now also asserts no "crossed out" line.
- WARNING: no case with a wrong date part. Fixed: a malformed-date placeholder test (exit 1 and a refusal line for that criterion).
- SUGGESTION: the no-`replaces:` test carries an AC1 tag but already passes. Kept as a guard against refusing too much.
- SUGGESTION: the `context` gap in the Notes. Filed as DEC-DLV-04.

**Final review 1** (CRITICAL: 0, WARNING: 3, SUGGESTION: 1):
- WARNING: the docstring cites a decision-log entry not yet written. Done at capture.
- WARNING: the `context` gap stays only in a done ticket's Notes. Filed as DEC-DLV-04.
- WARNING: `template/playbooks/deliver.md` and `template/CONTRIBUTING.md` do not name the new check. Fixed and reinstalled.
- SUGGESTION: an unresolvable entry passes `gate pr` and is left to `backlog_check.py` in `check`. Noted: by design, documented in the docstring.

**Final review 2** (CRITICAL: 0, WARNING: 2, SUGGESTION: 1):
- WARNING: the decision-log entry is missing. Done at capture: "gate pr reads replaced criteria strictly" and "How US-DLV-41 was delivered".
- WARNING: the `context` gap needs its own ticket. Filed as DEC-DLV-04.
- SUGGESTION: an empty criterion line or a duplicated number gets the "crossed out" message rather than "still live". Noted, not applied: `backlog_check.py` already reports both as errors (decision log, "How US-DLV-41 was delivered").

Reviewed commit: 5c49f91042d69d46d4633f0f4dc87577ae54678e
CRITICAL: 0, WARNING: 2, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (363 passed), on 5c49f91.
- `python3 scripts/deliver.py gate red US-DLV-41` before implementing: `PASS red: every live criterion of US-DLV-41 has a failing tagged test` (5 failing: AC1's two refusal tests, AC2's three; 3 passing guards and plumbing).
- `python3 scripts/backlog_check.py`: 0 errors, 0 warnings.
- By hand: `python3 -m unittest tests.test_dlv_gate_pr_replaces` ran 8 tests, OK, after the implementation.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
