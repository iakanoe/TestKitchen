---
id: TASK-DLV-13
type: task
title: Let /release resume a release in flight
epic: EP-DLV
source_reqs: [DLV-R79, GRD-R48, CONF-R30]
blocked_by: [TASK-DLV-11]
owner: TBD
assignee_type: either
status: draft
---

Make `playbooks/release.md` continue a release that a run left half done, instead of stopping (AC7 of TASK-DLV-11). The terms of TASK-DLV-11's preamble apply (release heading, default branch, `<remote>`, `<default>`, the wait rule, "stops and asks"). Moved from TASK-DLV-11 AC6 on 2026-12-26.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `playbooks/release.md` has a run continue a release in flight without asking for the number again, judged by the repository and the host only (the branches and the default branch's changelog after a fetch, the tags locally and with `git ls-remote --tags <remote>`, the host's change requests), in this order: (1) the newest release heading of the default branch (the topmost release heading, as the preamble of TASK-DLV-11 defines it) has a number above the highest tag (AC2 of TASK-DLV-11) (when no tag exists at all, only if a branch `chore/release-X.Y.Z` exists for it, otherwise the run stops and asks, since the heading may be history, and when the person answers that it is history the run goes to state (4)): the tag step (AC4 or AC5 of TASK-DLV-11), before any newer release; (2) a tag for the newest heading's number exists locally but not on the remote: the run first checks, as AC4 of TASK-DLV-11 does, that it is annotated, that it points at the release's commit and that the checks on that commit are green (asking the person to confirm when there are none), stops and asks when any fails, and then does only the push call of AC4 or AC5 of TASK-DLV-11; (3) a branch `chore/release-X.Y.Z` exists, locally or on the remote, for a number above the highest tag, and the default branch has no release heading for it: the run switches to it (fetching it when it exists only on the remote) and continues AC3 of TASK-DLV-11 from the first step the branch does not show as done (the release steps committed, shown by the branch's changelog having the release heading for the number; the check of `deliver.md` step 8; the final review of step 9 on the branch's head commit, when a code or test file changed; the decision-log entry; the delivery record; the change request; when it must write the entry, it gives the reason the project's rule gives for the commits since the highest tag) as AC3 of TASK-DLV-11 says for the autonomy and the host (under `autonomy: merge` on `github` or `gitlab` it merges on green, otherwise it stops at "ready to merge"), opening the change request when the branch has none, stopping and asking when the change request was closed unmerged, and on the `manual` host treating the pushed branch as the claim; with several such branches it asks which, and a branch for a number not above the highest tag is ignored; (4) none of these: a new release, from AC1 of TASK-DLV-11. In any other state, or when something is not as expected, it stops and asks. Headless, a run in state (1) to (3) prints the state and the step it would take, and stops; a person runs `/release` in a session.

## Notes

- Found by the reviews of TASK-DLV-11 on 2026-12-26, for this ticket's own refinement: what "shown as done" means for the check and the final review, which leave nothing in the repository; what the run does when the default branch moved after the release branch was cut; the headless stop in state (1), which needs no version question; and the unconfirmed agent proposals (the resume order, the re-checks of state (2), resuming from the sub-steps, the closed-unmerged stop, the several-branches question, the manual-host claim, the first-parent rule).
- Until this task is delivered, a run that finds a release in flight stops and asks (AC7 of TASK-DLV-11).
- A playbook is prose, so no test can fail on it: the final review verifies the criterion by reading `template/playbooks/release.md`, as for TASK-DLV-11.

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
