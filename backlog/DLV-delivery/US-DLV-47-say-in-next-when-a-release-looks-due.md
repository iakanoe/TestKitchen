---
id: US-DLV-47
type: story
title: Say in next when a release looks due
epic: EP-DLV
source_reqs: [DLV-R77]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a maintainer running `/deliver all`, I want `deliver.py next` to say when a release looks due, so that the agent can propose `/release` at the right moment.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. The wording of the line is a proposal.

- AC1: Given releases are off, nothing is ready, and at least one done story or task that is not `adopted` has a delivery record added since the last `vX.Y.Z` tag, when `deliver.py next` runs, then it prints its `NEXT none: …` line and a line `RELEASE due: <n> done ticket(s) since <tag>`.
- AC2: Given releases are on and a slice in which every story, task, and spike is done or deferred, with at least one done story or task that is not `adopted` whose delivery record was added since the last `vX.Y.Z` tag, when `deliver.py next` runs, then it prints a line `RELEASE due: slice <slice> is complete`, whether or not other tickets are ready.
- AC3: Given tickets are ready and releases are off, or no done story or task that is not `adopted` has a record added since the last tag, or the slice has an unfinished ticket, when `deliver.py next` runs, then it prints no `RELEASE` line.
- AC4: Given the project has no `vX.Y.Z` tag, when `deliver.py next` runs, then every done story and task that is not `adopted` counts as done since the last tag, as it does in `deliver.py release-notes`.

## Notes

- Decided by the owner on 2026-12-24 (DEC-DLV-07): a release looks due when a release slice is complete or, with no slices, when nothing is ready and done tickets exist since the last tag; the exact cases above are the agent's proposal.
- `deliver.py release-notes` already finds the done tickets whose delivery record was added since the last tag and leaves out adopted tickets (DLV-R49); this story reuses that choice so the two never disagree.
- `/deliver all` reads the line and proposes `/release` (TASK-DLV-11 AC5); it never starts it (DLV-R78).

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
