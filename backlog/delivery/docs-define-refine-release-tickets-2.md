# Delivery record: docs/define-refine-release-tickets-2

- Branch: `docs/define-refine-release-tickets-2`
- Ticket: None
- Change request: #104 https://github.com/iakanoe/TestKitchen/pull/104

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. A second refinement pass over the release tickets (US-INST-32, US-GRD-23, TASK-DLV-11, TASK-DLV-12, TASK-DLV-10) with three decisions of the owner, one requirement superseded and one edited in place; every ticket stays `draft` with no owner.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner answered at the second `/define refine` pass on 2026-12-24:

- `docs/requirements/DLV-delivery.md`: DLV-R79 (unreleased, so edited in place) now holds the release playbook's safeguards: it stops with "nothing to release" when no commit landed since the highest `vX.Y.Z` tag; it accepts only a number of the form `X.Y.Z` above that tag with no tag of that name locally or on the remote; it waits for green checks on the merge commit before tagging; it never moves or deletes a tag; it ignores a release branch for a number not above the highest tag; the install check is no longer a resumable step.
- `docs/requirements/INST-install.md`: INST-R46 is superseded by INST-R49, which says that the prompt and the sentences about the install commands name no release number (the `doctor` sentence excepted) and that the installed-file list names its release and says `latest` may install a newer one. INST-R28 now points at INST-R49.
- Tickets: US-INST-32 (repointed to INST-R49, six criteria), US-GRD-23 (CONF-R33 cited; `vX.Y.Z` under `pr` or `supervised` always denied and naming `autonomy`; the reasons of AC4 in message order; a plain branch push allowed), TASK-DLV-11 (six criteria: the version rules, the tag commit as the first commit on the default branch's first-parent line with the heading, the resume states in order), TASK-DLV-12 (renamed "Add the release command and have deliver propose it"; three criteria, the documentation, changelog and root-refresh work moved to a Note), TASK-DLV-10 (now also blocked by US-INST-32).
- One decision-log entry, "Release tickets are refined again".

Contradicting a done criterion: US-GRD-23 still `replaces` US-GRD-20/AC1 and AC2 (see the earlier entry); US-INST-32 `replaces` US-INST-23/AC1 and AC3, restated in full by its AC1 and AC2.

Constrained by: INST-R49, DLV-R37, DLV-R38, DLV-R54, DLV-R78, DLV-R79, GRD-R48, CONF-R06, CONF-R30, CONF-R33, DEC-INST-05, DEC-GRD-09, DEC-DLV-07, DEC-DLV-08. No ADR applies.

## Gaps found

- US-INST-32: the scopes of AC5 (which sections it reads) and the empty-file case of AC6, and keeping the `update` and `doctor` lines pinned, are the agent's proposals, to confirm.
- US-GRD-23: the words and order of the denial messages are the agent's proposals, to confirm.
- TASK-DLV-11: the tag message `Release X.Y.Z`, the decision-log entry per release, the stop when the bullet names no install check, and the resume rules of AC6 (their order, the closed-unmerged stop, the several-branches question, the manual-host claim, the guard on a heading with no tag yet) are the agent's proposals, to confirm; a headless run cannot complete a release because the number is confirmed in a round.
- TASK-DLV-12: AC1's reading list, the `ticket-reviewer` instruction and the guard lines follow the skills of `/define` and `/deliver` and are the agent's proposals, to confirm; the `/deliver all` proposal's place (last item of the final message) and headless wording are the agent's proposals, to confirm.
- TASK-DLV-10: its AC4 and its blockers wait on TASK-DLV-11, TASK-INST-05 and US-INST-32 being delivered.

## Decisions

- DLV-R79 holds the playbook's safeguards; TASK-DLV-12 keeps three criteria and the documentation work stays with the plan; the two additions to the install documentation stay; INST-R46 is superseded by INST-R49. A number given on the command line was not adopted as a confirmation. Log: Release tickets are refined again

## Platform changes

- None

## Test changes

None

## Review report

Fresh-context `ticket` reviews only; no code or test file changes, so no diff review. Second pass, first round: TASK-DLV-12 CRITICAL 2, WARNING 4, SUGGESTION 3; TASK-DLV-11 6, 5, 4; US-GRD-23 0, 1, 8; US-INST-32 2, 5, 3. Re-review after the fixes: US-INST-32 2, 4, 2; TASK-DLV-11 2, 4, 8; TASK-DLV-12 1, 4, 3. Re-review again: TASK-DLV-11 1, 7, 4; TASK-DLV-12 1, 5, 3; US-INST-32 1, 4, 2. Every finding was fixed in the tickets or moved to a Note as an agent proposal. Not reviewed again: the last fixes to TASK-DLV-11, TASK-DLV-12 and US-INST-32 (the resume states of TASK-DLV-11, the removal of a version given on the command line, US-INST-32's six criteria) and the fixes to US-GRD-23. Every ticket stays `draft`.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--refine` also lists DEC-INST-05 and US-INST-23 as citing superseded requirements (INST-R46, INST-R28), which is expected.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
