---
id: DEC-DLV-10
type: decision
title: Do the Releasing steps name the changelog file and the release heading format
epic: EP-DLV
source_reqs: [DLV-R79]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Question

Should TASK-DLV-10 AC4 require the rewritten "Releasing" bullet to name the changelog file and the heading format of a release heading, with the version number in it?

## Context

- `/release` stops and asks the owner to write them when the bullet names no changelog file or no heading format that marks a release heading (DLV-R79, TASK-DLV-11 AC1), and TASK-DLV-11 AC4 and TASK-DLV-13 AC1 find the release by that heading.
- Today's bullet in `AGENTS.md` (step 3) names the heading: `## x.y.z — YYYY-MM-DD`, in `CHANGELOG.md`.
- TASK-DLV-10 AC4 lists a version rule, the steps `/release` follows, and an install check for the rewritten bullet. It does not say that the bullet names the changelog file or the heading format.
- Found at the refinement of TASK-DLV-11 on 2026-12-26.

## Options

None recorded. Proposals:

- (a) Extend TASK-DLV-10 AC4 so that the rewritten bullet names the changelog file and the heading format.
  - For: Test Kitchen's own `/release` runs past its first step.
  - Against: it changes a ticket's criteria, which the owner decides, and TASK-DLV-10 would need its own review again.
- (b) Leave it to whoever rewrites the bullet, with no criterion.
  - For: no change to TASK-DLV-10.
  - Against: nothing stops the rewritten bullet from losing the heading format, and `/release` would stop at its first step.

## Recommendation

None yet: a recommendation waits for the round. A person decides.

## Decides

- Whether TASK-DLV-10 AC4 names the changelog file and the release heading format of the rewritten bullet, and so whether TASK-DLV-11 AC1's stop can fire on Test Kitchen's own bullet.
