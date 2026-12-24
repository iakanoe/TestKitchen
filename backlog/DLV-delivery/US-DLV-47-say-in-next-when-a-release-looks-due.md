---
id: US-DLV-47
type: story
title: Say in next when a release looks due
epic: EP-DLV
source_reqs: [DLV-R77, DLV-R49]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

As a maintainer running `/deliver all`, I want `deliver.py next` to say when a release looks due, so that the agent can propose `/release` at the right moment.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. The wording of the line is a proposal. "Done since the tag" means a done story or task that is not `adopted` and whose delivery record was added since the last tag, counted as `deliver.py release-notes` counts it (DLV-R49): the last tag is the nearest tag of any name that `release-notes` finds, and a ticket with several records counts once. "Nothing is ready" means the ready list is empty, so `deliver.py next` prints `NEXT none`; tickets in progress or waiting are not ready. A slice is "complete" when every story, task, and spike in it is done or deferred and at least one is done, so an empty slice, or one holding only deferred tickets, is never complete; done `adopted` tickets count toward completeness but not as "done since the tag".

- AC1: Given releases are off, nothing is ready, and at least one ticket is done since the tag, when `deliver.py next` runs, then it prints its `NEXT none: …` line and, as its last line, `RELEASE due: <n> done ticket(s) since <tag>`, where `<n>` is the number of distinct tickets done since the tag and `<tag>` is that tag's name.
- AC2: Given releases are on, a complete slice with at least one of its own tickets done since the tag, when `deliver.py next` runs, then it prints, as its last lines, one line `RELEASE due: slice <slice> is complete` for each complete slice, in the order of `releases:`, whether or not other tickets are ready.
- AC3: Given releases are off and at least one ticket is ready, when `deliver.py next` runs, then it prints no `RELEASE` line.
- AC4: Given no ticket is done since the tag, or releases are on and a complete slice has none of its own tickets done since the tag, when `deliver.py next` runs, then it prints no `RELEASE` line for that case (for the slice, none for that slice).
- AC5: Given releases are on and every slice has an unfinished story, task, or spike, and tickets are done since the tag, when `deliver.py next` runs, then it prints no `RELEASE` line, even when nothing is ready.
- AC6: Given the project has no tag, when `deliver.py next` runs, then every done story and task that is not `adopted` counts as done since the tag, and the line of AC1 reads `RELEASE due: <n> done ticket(s) since the start`.

## Notes

- Decided by the owner on 2026-12-24 (DEC-DLV-07): a release looks due when a release slice is complete or, with no slices, when nothing is ready and done tickets exist since the last tag. The exact cases above are the agent's proposal, refined on 2026-12-24 with the owner's answer that "the last tag" is whatever `release-notes` finds (decision-log entry "Release tickets are refined").
- `deliver.py release-notes` already finds the done tickets added since the last tag (`git describe --tags --abbrev=0`, the nearest tag of any name) and leaves out adopted ones (DLV-R49); this story reuses that choice so the two never disagree. A non-version tag therefore counts as a release; a person who wants version tags only files a change to DLV-R49 and `release-notes` together. The project's own moving tag `latest` (INST-R48) is such a tag: it sits on the same commit as the newest version tag, and `git describe` prefers the annotated version tag there, but a test pins the name `<tag>` in AC1 with a lightweight tag on the same commit.
- With releases on and some slice complete, AC2 prints a line even when an earlier slice is unfinished: each slice is judged alone. A complete slice none of whose own tickets is done since the tag prints no line (AC4), so a slice that was released and tagged does not print again while a later slice is delivered.
- "Nothing is ready" ignores tickets that are in progress or waiting, so `RELEASE due` can print while a change request waits for a person's merge. `/release` itself works from the default branch and does not mind them (TASK-DLV-11 AC1).
- When git cannot name a tag (no tag, a shallow clone without tags, or no repository), `release-notes` treats it as "no tag", and so does `next` (AC6).
- `/deliver all` reads the line and proposes `/release` (TASK-DLV-12 AC3); it never starts it (DLV-R78). It proposes only when `next` names no ticket, so a complete slice stays unproposed while another ticket is ready.

## Open questions

- None.
