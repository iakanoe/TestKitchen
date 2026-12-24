---
id: TASK-DLV-10
type: task
title: Correct the releasing steps after their first run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

Release 0.2.0 was the first run of the "Releasing" bullet in `AGENTS.md` (`## This project`). It found two things the bullet and `tests/test_release.py` do not cover. A person settles them in `/define refine` before this task is `ready`; edits to `AGENTS.md` need a person's yes.

## Acceptance criteria

Proposals by the agent, not confirmed.

- AC1: Step 3 of the "Releasing" bullet also says to search for the bare version number without the `v` (`grep -rn "<old>" .`), because `guide/install.md` holds `"version": "<old>"` and "For v<old>:" in its lock example and the comment on line 2 of the root `kitchen.yml` pins a link; and step 4 says the merge command runs from a checkout of the release branch (the merge gate refuses any other).
- AC2: `tests/test_release.py` fails while `kitchen.yml` line 2, `"version"` in `guide/install.md`, or "For v<x.y.z>:" in `guide/install.md` names a version other than `VERSION` in `init.py`.

## Notes

- Found while preparing release 0.2.0 (decision-log entry "Release 0.2.0 is prepared"); the same release filed DEC-INST-05 for the requirement and two done criteria that name `v0.1.0`.
- AC1 is a documentation edit that no test can show; the final review verifies it by reading the bullet. AC2 changes a test file and needs a failing test first: run it against the pre-release state (a version bump that forgets the three places) to see it fail.
- The release number is chosen by a person (step 2 of the bullet). Release 0.2.0's number was the agent's choice on the owner's instruction and awaits the owner's confirmation before the tag; the log entry says so.
- Wording left in shipped text on purpose, not touched by the release: `guide/hosts.md` ("v0.1 reads the head pipeline…") and `template/gitlab/gitlab-ci.yml` ("not supported in v0.1") name the first version's behavior; a person decides whether they become "this release" once SPK-HOST-01 settles what the GitLab adapter supports.

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
