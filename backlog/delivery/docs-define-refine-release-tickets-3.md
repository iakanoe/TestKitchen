# Delivery record: docs/define-refine-release-tickets-3

- Branch: `docs/define-refine-release-tickets-3`
- Ticket: None
- Change request: #105 https://github.com/iakanoe/TestKitchen/pull/105

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. A third refinement pass over the release tickets (US-INST-32, US-GRD-23, TASK-DLV-11, TASK-DLV-12) with four decisions of the owner, three requirements edited in place (all unreleased), and one new draft task; every ticket stays `draft` with no owner.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner answered at the third `/define refine` pass on 2026-12-24 (four questions, the recommended option of each):

- `docs/requirements/DLV-delivery.md`: DLV-R54 now covers the `/release` skill (reading list, the `ticket-reviewer` subagent, the question tool, plain pushes and merges); DLV-R79 now says that `/release` stops and asks when the `Releasing` bullet names no release steps, no changelog file and heading, or no install check, that no ticket in progress blocks a release, and that the tag is annotated with the message `Release X.Y.Z`.
- `docs/requirements/INST-install.md`: INST-R49 now says that `README.md` says `init.py` is not copied into the project.
- New draft TASK-INST-06: the scan of install commands in `tests/test_release.py` accepts `latest` (and still the version in `init.py`); US-INST-32 loses its AC6 to it and is now blocked by it.
- TASK-DLV-12: AC3 is split into AC3 to AC5; the proposal goes just before the closing `status`, so US-DLV-23/AC3 holds and nothing is replaced; `/release` takes no argument.
- TASK-DLV-11: the resume states re-check before an irreversible push, the changelog file is named, headless stops in a resume state, and each wait reads the commit's own result.
- US-GRD-23: the default branch follows CONF-R33 in AC4, "git fails" is defined, the test guidance moved to Notes, CONF-R30 is cited, and the Notes list the epic text and the changelog entry.
- US-INST-32: AC2 names what a test reads, AC4 defines an install command for `--branch=`, a bare clone and continued lines, and AC5 gives exact ranges and a sentence rule.
- One decision-log entry, "Release tickets are refined a third time".

Contradicting a done criterion: none new. US-GRD-23 still `replaces` US-GRD-20/AC1 and AC2, and US-INST-32 still `replaces` US-INST-23/AC1 and AC3.

Constrained by: INST-R49, DLV-R37, DLV-R38, DLV-R54, DLV-R78, DLV-R79, GRD-R48, CONF-R06, CONF-R30, CONF-R33, DEC-INST-05, DEC-GRD-09, DEC-DLV-07, DEC-DLV-08. No ADR applies.

## Gaps found

- TASK-INST-06: new draft that carries the test-file change of US-INST-32; it has no owner and must be delivered before US-INST-32.
- US-INST-32: the scopes of AC5 (which sections it reads) and keeping the `update` and `doctor` lines pinned are the agent's proposals, to confirm.
- US-GRD-23: the words and order of the denial messages are the agent's proposals, to confirm; the repoint from US-GRD-20/AC1 and AC2 is confirmed when the story is `ready`.
- TASK-DLV-11: the resume rules of AC6 (order, re-checks of state (2), resuming AC3 from the first undone step, closed-unmerged stop, several-branches question, manual-host claim, the headless stop) and the decision-log entry per release are the agent's proposals, to confirm.
- TASK-DLV-12: `/release` taking no argument and the headless wording of AC5 are the agent's proposals, to confirm.
- TASK-DLV-10: it waits on TASK-DLV-11, TASK-INST-05 and US-INST-32, and so on TASK-INST-06 through US-INST-32.

## Decisions

- The clauses no requirement stated go into DLV-R54 and DLV-R79; the test-file change leaves US-INST-32 for TASK-INST-06; the "not copied" sentence is added to INST-R49; `/deliver all` proposes `/release` just before its closing `status`. Log: Release tickets are refined a third time

## Platform changes

- None

## Test changes

None

## Review report

Fresh-context `ticket` reviews only; no code or test file changes, so no diff review. Round tallies (CRITICAL, WARNING, SUGGESTION): US-GRD-23 0, 4, 5; US-INST-32 2, 4, 3; TASK-DLV-12 1, 4, 3; TASK-DLV-11 1, 5, 3. Every critical and warning was fixed in the tickets, resolved by the owner's four answers, or left as a named agent proposal; the suggestions were applied where they fit and the rest dropped. The fixes were not reviewed again, and the earlier rounds (see the delivery records of the two earlier change requests) also found a new critical in every ticket each time. Every ticket stays `draft`.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
