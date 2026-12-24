---
id: TASK-DLV-11
type: task
title: Add the release playbook and the release command
epic: EP-DLV
source_reqs: [DLV-R76, DLV-R78]
blocked_by: [US-GRD-23, TASK-INST-05, US-DLV-47]
owner: TBD
assignee_type: either
status: draft
---

Add `playbooks/release.md` and the `/release` command, so that a release runs in the same automated flow as define and deliver, and have `/deliver all` propose it when a release looks due. Decided by the owner on 2026-12-24 (DEC-DLV-07, DEC-DLV-08; decision-log entry "Releases run in the same flow as define and deliver").

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `template/playbooks/release.md` gives the steps of a release: check the preconditions (the default branch is up to date and clean, no ticket is in progress, and the checks on the default branch pass); propose the version number (AC2); prepare the release on `release-x.y.z` by the steps of the project's "Releasing" bullet in `AGENTS.md` (`## This project`); merge through the change request as `playbooks/deliver.md` describes; tag and push (AC3); and stop and ask where `playbooks/deliver.md` lists "Stop and ask". When the project has no "Releasing" bullet, it stops and asks the person to write one.
- AC2: `playbooks/release.md` has the agent propose the version number from the changelog and its migration notes, show the reason, and ask the person once, before it prepares anything, to confirm or change it; it never applies an unconfirmed number.
- AC3: `playbooks/release.md` has the agent, after the merge and green checks on the default branch, tag the merge commit with an annotated `vX.Y.Z` and push it only when `autonomy` is `merge` (GRD-R48); under `pr` or `supervised` it stops at "ready to tag" and gives the commands. It then runs the project's install check from the "Releasing" bullet and reports.
- AC4: `template/claude/skills/release/SKILL.md` makes `/release` follow `playbooks/release.md` in Claude Code, reading it in full first, one file per call, and the `AGENTS.md` and `CONTRIBUTING.md` templates name `/release` where they name `/define` and `/deliver`; `guide/install.md` lists the new files among the installed files.
- AC5: `template/playbooks/deliver.md` ("Under `/deliver all`" and the hand-off to define) says that when `deliver.py next` prints `NEXT none` with a `RELEASE` line, `/deliver all` ends by proposing `/release` to the person and never starts it.
- AC6: After delivery the root copies of the changed framework files equal `template/` (through `init.py update --source .`, which also refreshes `kitchen.lock`), and `init.py doctor` passes.

## Notes

- The version rule of AC2 (a migration note that can stop an existing project, or a removed or renamed behavior, means a minor bump while the major is 0 and a major bump from 1.0; otherwise a patch) is the agent's proposal, to settle at refinement; the decision (DEC-DLV-08) is only that the agent proposes and the person confirms.
- The release steps differ by project (the version file, the pinned links, the install check), so AC1 keeps them in the project's own "Releasing" bullet and the playbook holds the frame; this is the agent's proposal. Test Kitchen's own bullet is the first one and is rewritten by TASK-DLV-10 once this exists.
- TASK-DLV-10's AC3 (check the changelog against the commits that touched shipped files since the last tag) belongs in the steps this task adds; refine the two together.
- `/release` is shaped to map onto a future `kitchen release` (DEC-INST-06, draft).
- This is documentation and a skill file: no test can show it, so the final review verifies each criterion by reading the files.

## Open questions

- Where does a project name the version file and the pinned links to change? Proposed: in its "Releasing" bullet; a person settles it at refinement; not yet settled.
