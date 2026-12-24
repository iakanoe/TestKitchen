---
id: TASK-DLV-11
type: task
title: Add the release playbook
epic: EP-DLV
source_reqs: [DLV-R79, DLV-R38, DLV-R37, GRD-R48]
blocked_by: [US-GRD-23]
owner: TBD
assignee_type: either
status: draft
---

Add `template/playbooks/release.md`, the steps an agent follows to release a project, so that a release runs in the same automated flow as define and deliver. The command that runs it and the edits to the other framework files are TASK-DLV-12. Decided by the owner on 2026-12-24 (DEC-DLV-07, DEC-DLV-08; decision-log entries "Releases run in the same flow as define and deliver" and "Release tickets are refined"). DLV-R79 supersedes DLV-R76.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`. Each criterion is a statement the playbook makes to the agent; the final review reads the playbook against it. "Stops and asks" follows `playbooks/deliver.md` "How to stop" (one round, a recommendation; headless, print and stop).

- AC1: `playbooks/release.md` says that running `/release` is the person's request for the release's own steps (the branch, the commit, the push of the branch, the merge and the push of the tag), as `playbooks/deliver.md` says of running it for a ticket, and has the agent begin by looking for the project's `Releasing` bullet (the bullet that starts `**Releasing:**` under `## This project` in `AGENTS.md`, with its indented steps): with none, it stops and asks the owner to write one. It then fetches and requires a clean working tree on the default branch or on the release branch of a run in flight (AC6), and stops otherwise. For a new release it also requires the default branch to equal `<remote>/<default>` and the host's checks on its head commit to pass: it waits while a check is pending, stops and says which check failed, and, when there are no checks (the `manual` host, or no CI), asks the person to confirm. It does not require that no ticket is in progress, and when no commit has landed since the highest `vX.Y.Z` tag it says there is nothing to release and stops.
- AC2: `playbooks/release.md` has the agent propose the version number by the rule in the `Releasing` bullet, show the reason, and ask the person once, before it prepares anything, to confirm or change it; it asks for the number itself when the bullet gives no rule. It accepts only a number of the form `X.Y.Z` (three numbers in ASCII digits, none with a leading zero), higher by number than the highest `vX.Y.Z` tag, with no tag `vX.Y.Z` locally or on the remote, and asks again otherwise. It never applies an unconfirmed number. Headless, it prints the proposal and the question and stops.
- AC3: `playbooks/release.md` has the agent prepare the release on a branch `chore/release-x.y.z` by the steps of the `Releasing` bullet, deliver it as the "Other changes" variant of `playbooks/deliver.md` (the description's `## Ticket` starts `None. …`, a delivery record is committed, and a final diff review runs when a code or test file changed), write a decision-log entry with the confirmed number and the reason, and file every gap found as a ticket. Under `autonomy: merge` on `github` or `gitlab` it merges with the command `deliver.py merge-command` prints, run alone from a checkout of the release branch, and stops and asks when a gate refuses; under `pr` or `supervised`, and on the `manual` host, it stops at "ready to merge" for a person.
- AC4: `playbooks/release.md` has the agent, once the release is merged (by itself, or by a person under AC3's other cases and a later run, AC6) and under `autonomy: merge`, fast-forward the default branch to `<remote>/<default>`, create the annotated tag `vX.Y.Z` with the message `Release X.Y.Z` on the commit the release's change request merged, in one call, and push it in a separate call (GRD-R48), then run the install check of the `Releasing` bullet and report. It stops and asks when the guard refuses the push, when a tag of that name exists on another commit (looked up locally and with `git ls-remote --tags <remote>`), or when the install check fails (the bullet owns any wait for the raw-file cache); it never deletes or moves a tag.
- AC5: `playbooks/release.md` has the agent, under `pr` or `supervised`, stop at "ready to merge" like any change request and, in the run after a person has merged, stop at "ready to tag" and print the commands for a person: `git tag -a vX.Y.Z <commit> -m "Release X.Y.Z"`, `git push <remote> vX.Y.Z`, and the install check of the `Releasing` bullet, because the guard allows an agent no tag push at those levels.
- AC6: `playbooks/release.md` has a run continue a release in flight without asking for the number again, judged by the repository only (the branches, the default branch's `CHANGELOG.md`, the tags locally and with `git ls-remote --tags <remote>`), in this order: (1) a branch `chore/release-X.Y.Z` exists, locally or on the remote, and the default branch has no `## X.Y.Z` heading: continue AC3 from the step the branch shows, and with several such branches stop and ask which; (2) the newest `## X.Y.Z` heading of the default branch has no tag `vX.Y.Z` anywhere: the tag step (AC4 or AC5); (3) that tag exists locally but not on the remote: only the push call of AC4 or AC5; (4) none of these: a new release, from AC1.

## Notes

- The version rule is each project's own, written in its `Releasing` bullet (owner's answer at refinement); the playbook holds no default. Test Kitchen's own bullet gets its rule from TASK-DLV-10 AC4. The install check is not recorded anywhere and is not a resumable step: it runs in the run that pushes the tag, or from the commands printed under AC5; a later `/release` after a finished release finds none of AC6's states and starts a new release, or says there is nothing to release (AC1).
- The release steps differ by project (the version file, the pinned links, the install check), so they live in the `Releasing` bullet and the playbook holds the frame. A project installed from the template has only a placeholder under `## This project`, so its first `/release` stops and asks the owner to write the bullet (AC1).
- The branch is `chore/release-x.y.z` (owner's answer at refinement), so `deliver.md`'s "Other changes" variant and DLV-R37 (`fix/`, `chore/` or `docs/`) apply unchanged. The 0.2.0 release used `release-0.2.0`; the "Releasing" bullet changes in TASK-DLV-10.
- The tag message `Release X.Y.Z` and the decision-log entry of AC3 are the agent's proposals, for a person to confirm.
- TASK-DLV-10 AC3 (check the changelog against the commits that touched shipped files since the last tag) is a step of Test Kitchen's own bullet, not of the playbook. Until TASK-DLV-10 and TASK-DLV-12 are delivered, the playbook disagrees with the current bullet and with `deliver.md`'s stop list, so the three ship in one release.
- `/release` is shaped to map onto a future `kitchen release` (DEC-INST-06, draft).
- The guard has to let `git tag -a`, `git switch -c chore/release-x.y.z`, `git push <remote> chore/release-x.y.z`, and `git ls-remote --tags <remote>` through a `/release` run. GRD-R48 covers only the tag push; the plan checks the guard for the others and files a gap when it refuses one.
- A playbook is prose, so no test can fail on it: no test is tagged for AC1 to AC6, and the final review verifies each criterion by reading `playbooks/release.md` (as for TASK-DLV-09). The plan says so, and step 6 is skipped as `deliver.md` allows for a task with nothing a test can show.

## Open questions

- None.
