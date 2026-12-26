---
id: TASK-DLV-10
type: task
title: Correct the releasing steps after their first run
epic: EP-DLV
source_reqs: []
blocked_by: [TASK-DLV-11, TASK-INST-05, US-INST-32]
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Release 0.2.0 was the first run of the "Releasing" bullet in `AGENTS.md` (`## This project`). It found three things the bullet and `tests/test_release.py` do not cover: version mentions outside the pinned links, a merge that needs a checkout of the branch, and a changelog section that can be incomplete although every entry in it is true. A person settles them in `/define refine` before this task is `ready`; edits to `AGENTS.md` need a person's yes.

## Acceptance criteria

Proposals by the agent, not confirmed.

- AC1: Step 3 of the "Releasing" bullet also says to search for the bare version number without the `v` (`grep -rn "<old>" .`), because `guide/install.md` holds `"version": "<old>"` and "For v<old>:" in its lock example and the comment on line 2 of the root `kitchen.yml` pins a link; and step 4 says the merge command runs from a checkout of the release branch (the merge gate refuses any other).
- AC2: `tests/test_release.py` fails while `kitchen.yml` line 2, `"version"` in `guide/install.md`, or "For v<x.y.z>:" in `guide/install.md` names a version other than `VERSION` in `init.py`.
- AC3: Step 1 of the "Releasing" bullet also has the preparer list every `feat` and `fix` commit that touches `template/` or `init.py` since the last tag (`git log <tag>..HEAD -- template init.py`) and check that the `## Unreleased` section names each user-visible change, with a migration note for any that can stop or alter an existing project, because reading the section for stale statements found only part of what 0.2.0 had left out.
- AC4: The "Releasing" bullet states Test Kitchen's own version rule (semantic versioning: a migration note that can stop an existing project, or a removed or renamed behavior, means a minor bump while the major is 0 and a major bump from 1.0; a new capability means a minor bump; only fixes means a patch), the steps `/release` follows to prepare the release on a branch `chore/release-x.y.z` (the changelog and commit check of AC3, the version file, the pinned links of AC1, and the root refresh), and an install check that runs the `latest` install line in a throwaway repository after the tag; the steps that have a person tag and push are replaced by what `/release` does (TASK-DLV-11), and "Not yet run end to end" is removed only after a person has confirmed a full run.

## Notes

- Refined together with TASK-DLV-11 on 2026-12-24 (decision-log entry "Release tickets are refined"): the version rule is each project's own, so AC4 gives Test Kitchen's. This task is blocked by TASK-DLV-11 because the bullet's steps follow the playbook's frame, and by TASK-INST-05 because its install check runs the `latest` line, which that task creates.

- Found while preparing release 0.2.0 (decision-log entry "Release 0.2.0 is prepared"); the same release filed DEC-INST-05 for the requirement and two done criteria that name `v0.1.0`.
- AC1 is a documentation edit that no test can show; the final review verifies it by reading the bullet. AC2 changes a test file and needs a failing test first: run it against the pre-release state (a version bump that forgets the three places) to see it fail.
- Step 5 of the bullet (a person tags and checks the install in a throwaway repository) was not run by the release's preparer, so the bullet's "Not yet run end to end" stays true until a person has run it; whoever does records the outcome and then removes that sentence.
- Step 5 and the steps around it change again once the release decisions of 2026-12-24 are made (the agent pushing a version tag, a `/release` command that `/deliver all` may propose, and who chooses the version number; decision-log entry "Install lines follow a moving latest tag"), and once TASK-INST-05 has a workflow move `latest` after each tag, so the install check in step 5 uses the `latest` line. Refine this task after those decisions.
- Decided on 2026-12-24 (DEC-DLV-07, DEC-DLV-08, DEC-GRD-09; decision-log entry "Releases run in the same flow as define and deliver"): a release runs from `playbooks/release.md` and `/release` (TASK-DLV-11), the agent proposes the number and a person confirms it, and the agent may push the tag under `autonomy: merge` (US-GRD-23). This task's corrections (the bare-version grep, the merge from the branch's checkout, and the commit-list check of AC3) become steps of the "Releasing" bullet that `/release` follows; refine it together with TASK-DLV-11.
- The release number is chosen by a person (step 2 of the bullet). Release 0.2.0's number was the agent's choice on the owner's instruction and awaits the owner's confirmation before the tag; the log entry says so.
- Wording left in shipped text on purpose, not touched by the release: `guide/hosts.md` ("v0.1 reads the head pipeline…") and `template/gitlab/gitlab-ci.yml` ("not supported in v0.1") name the first version's behavior; a person decides whether they become "this release" once SPK-HOST-01 settles what the GitLab adapter supports.
- TASK-DLV-11 (AC1, AC4, AC6) needs the rewritten "Releasing" bullet of AC4 to name the changelog file and the heading format of a release heading, with the version number in it (today's bullet has `## x.y.z — YYYY-MM-DD`); AC4 does not say so yet, and without them `/release` stops at its first step. Found at the refinement of TASK-DLV-11 on 2026-12-26; the owner decides whether AC4 itself changes.

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
