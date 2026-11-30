# Delivery record: US-DLV-40

- Branch: `us-dlv-40-print-the-playbooks-ticket-line-for-spikes-and-decisions`
- Ticket: US-DLV-40
- Change request: #35

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-40 Print the playbook's Ticket line for spikes and decisions (requirements DLV-R50). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-DLV-40/AC1 | `tests/test_dlv_pr_body_types.py`, through `deliver.py pr-body <ID>` run as a subprocess in a throwaway project. Allowed: for a spike, the Ticket section starts `None. Spike <ID>: ` (followed by its title) and the Plan section starts `None.`. Denied: the old `None. Delivers` wording does not appear. |
| US-DLV-40/AC2 | Same file: for a decision, the Ticket section starts `None. Decides <ID>` and the Plan section starts `None.`; `None. Delivers` does not appear. |
| US-DLV-40/AC3 | Same file: for the epic `EP-PAY`, the output has a `FAIL` line saying an epic is not delivered, no `## Ticket` (no skeleton section at all), and exit code 1. Contrast: an ID that names no ticket still fails as before (US-DLV-22/AC3), so the epic refusal is its own message. |
| US-DLV-40/AC5 | Same file, with `autonomy: supervised`, for each of a story, a task, a spike, and a decision: the Plan section ends with the empty lines `Plan approved by: ` and `Tests approved by: ` (they are its last lines, right before `## Gaps found

- None

## Decisions

- AC4 and AC5 moved to an adopted story because they already hold and cannot pass `gate red`. Log: Criteria that already hold move to an adopted story
- The epic refusal, the Ticket lines' wording after the prefixes, the `replaces:` field and the cross-outs in US-DLV-04. Log: How US-DLV-40 was delivered
- The per-type Ticket lines and the epic refusal: DEC-DLV-03 (done). Log: pr-body prints the playbook's Ticket line per type

## Platform changes

- None

## Test changes

- `tests/test_deliver.py` (`CommandsTest.test_pr_body`): expected the replaced `None. Delivers SPK-PAY-01 Probe.`, which contradicts this ticket's AC1; it now expects the `None. Spike SPK-PAY-01: ` prefix. Changed in the freeze commit.

## Review report

**Plan review** (plan mode): CRITICAL: 0, WARNING: 0, SUGGESTION: 2.
1. SUGGESTION: check that the approval lines are the Plan's last lines, not only present. Done: the test cuts the Plan section and checks its end (now US-DLV-44/AC2's test).
2. SUGGESTION: never name the decided DEC by ID in the test file or the shipped code. Done: both cite DLV-R50 and the decision-log title; the fixture decision's ID is assembled from parts.

**Stop at step 6:** `gate red` refused AC4 and AC5 ("every tagged test already passes"): they restate behavior that already holds. Asked the owner with four options; the owner chose (a), moving them to the adopted story US-DLV-44, and approved the drafted edits.

**Tests review** (tests mode): AC1 to AC3 fail for the missing behavior (`gate red` PASS); US-DLV-44's tests pass on the code they describe. CRITICAL: 0, WARNING: 1, SUGGESTION: 1.
1. WARNING: the tests required the spike's title after `None. Spike <ID>: `, which AC1 does not ask for. Fixed before the freeze: they check only the prefix; the title is logged wording.
2. SUGGESTION: the epic test pinned one exact phrase. Fixed: it checks for "epic" and "not delivered".

**Final review** (diff mode, origin/main...HEAD): AC1 to AC3 implemented and tested; root copy identical to the template and matching `kitchen.lock`; the frozen test change justified.
1. SUGGESTION: every non-spike reaches the `Decides` line, so a future ticket type would get it silently. Noted, not applied (decision log, "How US-DLV-40 was delivered"): only a decision can reach it today, the epic being refused first.

Reviewed commit: 407c56b74ee6079464e70f53f59cf4fd7c860254
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (backlog check 0 errors, 0 warnings; self-tests; 355 passed).
- `gate red` before implementing: PASS, the AC1 to AC3 tests failed because `pr-body` still printed `None. Delivers …` and built a skeleton for an epic.
- By hand: `init.py update --yes` refreshed `scripts/deliver.py` (identical to the template); `backlog_check.py` exits 0 after the cross-outs in US-DLV-04.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
