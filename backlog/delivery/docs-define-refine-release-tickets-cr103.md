# Delivery record: docs/define-refine-release-tickets

- Branch: `docs/define-refine-release-tickets`
- Ticket: None
- Change request: #103 https://github.com/iakanoe/TestKitchen/pull/103

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Refines the drafts of the latest tag and of the release flow (TASK-INST-05, US-INST-32, US-GRD-23, US-DLV-47, TASK-DLV-11) with eleven decisions of the owner, splits TASK-DLV-11, and leaves every ticket `draft`.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner confirmed at the checkpoint of `/define refine` on 2026-12-24 (two decision rounds of eight questions, then one of three; option (a) of each):

- `docs/requirements/INST-install.md`: INST-R47 is superseded by INST-R48 (`latest` moves only to the highest `vX.Y.Z` tag by number; other tags succeed and change nothing; a hand run naming a missing or malformed tag fails).
- `docs/requirements/DLV-delivery.md`: DLV-R76 is superseded by DLV-R79 (running `/release` is the request for the release's own steps; the project's rule and steps live in its `Releasing` bullet; the branch is `chore/release-x.y.z`; under `pr` or `supervised` a release stops at "ready to merge" and then at "ready to tag"; a run continues from the repository's state).
- `docs/requirements/GRD-guard.md`: GRD-R48 wording only (a word of the form `vX.Y.Z` with ASCII digits and no leading zeros is a tag push and never a branch push; "on `<remote>/<default>`" means reachable from the local ref, and a missing ref denies; no `-u`).
- Tickets rewritten, all still `draft` with no owner: TASK-INST-05, US-INST-32, US-GRD-23 (now also `replaces` US-GRD-20/AC1), US-DLV-47, TASK-DLV-11 (renamed "Add the release playbook"), TASK-DLV-10 (a proposed AC4, now blocked by TASK-DLV-11 and TASK-INST-05). New draft: TASK-DLV-12 (the `/release` command, the `deliver.md` edits, the framework-file names, the changelog, the root refresh), split from TASK-DLV-11, which had more criteria than `split_threshold`.
- One decision-log entry, "Release tickets are refined".

Contradicting a done criterion: US-GRD-20/AC1 allows a local branch named like a tag, which the tag-or-branch rule denies. The ticket lists it under `replaces:` together with AC2, and its delivery crosses both out and repoints references.

Constrained by: INST-R46, DLV-R37, DLV-R38, DLV-R49, DLV-R54, DLV-R78, GRD-R42, GRD-R44, GRD-R48, CONF-R06, CONF-R07, DEC-INST-05, DEC-GRD-09, DEC-DLV-07, DEC-DLV-08. No ADR applies.

## Gaps found

- TASK-INST-05: the first run settles whether `GITHUB_TOKEN` can force-move a tag and whether a moved tag starts no other workflow; a highest tag outside the default branch moves `latest` (accepted as INST-R48 words it).
- US-INST-32: the `update` and `doctor` lines stay pinned and the added sentence in AC2 (that `latest` may install a newer release) are the agent's proposals, to confirm.
- US-GRD-23: the words and order of the denial messages in AC2 and AC4 are the agent's proposal, to confirm.
- US-DLV-47: the wording of the `RELEASE` line, one line per complete slice, and the definition of a complete slice are the agent's proposals, to confirm.
- TASK-DLV-11: the tag message `Release X.Y.Z`, the decision-log entry per release, and the resume states of AC6 are the agent's proposals, to confirm; the guard may refuse `git tag`, `git switch -c`, or `git ls-remote` in a release run, which the plan checks.
- TASK-DLV-12: AC4 to AC6 (the repository's own documentation and installation rules) have no requirement of their own, for a person to confirm.

## Decisions

- `latest` moves only to the highest `vX.Y.Z` tag; the guard judges a word of the form `vX.Y.Z` as a tag push and reads "on the default branch" as reachable; the `RELEASE` line's last tag is whatever `release-notes` finds; running `/release` is the request for its own steps; a release in flight continues from the repository's state; the version rule is each project's; the release steps live in the `Releasing` bullet; under `pr` or `supervised` a release stops at "ready to tag"; the release branch is `chore/release-x.y.z`; TASK-DLV-11 is split. Log: Release tickets are refined

## Platform changes

- None

## Test changes

None

## Review report

Three rounds of fresh-context `ticket` reviews ran on the five tickets, and one on TASK-DLV-12; every ticket stays `draft`. Round 1 tallies: TASK-INST-05 CRITICAL 2, WARNING 5, SUGGESTION 3; US-INST-32 0, 6, 2; US-GRD-23 3, 4, 4; US-DLV-47 2, 4, 3; TASK-DLV-11 2, 6, 2. Round 2: TASK-INST-05 0, 5, 5; US-INST-32 1, 6, 4; US-GRD-23 1, 5, 3; US-DLV-47 1, 2, 2; TASK-DLV-11 3, 6, 4. Round 3: US-INST-32 2, 4, 3; US-GRD-23 3, 4, 3; US-DLV-47 0, 1, 4; TASK-DLV-11 3, 8, 5; TASK-DLV-12 (first review) 4, 3, 4. Every CRITICAL and most WARNINGs were fixed in the tickets after the review that found them; the rewrites after round 3 of US-INST-32, US-GRD-23, TASK-DLV-11, and TASK-DLV-12 were not reviewed again, so they stay `draft` and need another `/define refine` pass before a person gives an owner. The change touches no file matching `code` or `tests`, so no final diff review applies.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--refine` now also lists DEC-DLV-07 and DEC-DLV-08 as citing the superseded DLV-R76.
- `python3 scripts/deliver.py check`: PASS (632 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
