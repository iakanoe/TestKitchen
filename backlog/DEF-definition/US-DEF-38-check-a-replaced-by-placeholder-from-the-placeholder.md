---
id: US-DEF-38
type: story
title: Check a replaced-by placeholder from the placeholder's side
epic: EP-DEF
source_reqs: []
blocked_by: [US-DEF-37]
owner: TBD
assignee_type: either
status: draft
---

As a person or agent reading a done story whose criterion is crossed out as replaced, I want `backlog_check.py` to confirm that the ticket the placeholder names exists, is done, and lists that criterion, so that a hand-written `replaced by <ID>` cannot hide a criterion that nothing replaced.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define change` before this story is `ready`.

- AC1: Given a criterion crossed out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ticket ID>)`, when the named ticket does not exist, is not `done`, or does not list that criterion under `replaces:`, then `backlog_check.py` reports an error naming the criterion and the ticket.
- AC2: Given the same placeholder and a named ticket that is `done` and lists that criterion under `replaces:`, when `backlog_check.py` runs, then it reports no error for it.

## Notes

- Gap found by the first review of US-DEF-37 (2026-12-14): US-DEF-33 checks from the replacing ticket's side only (its `replaces:` entries), and US-DEF-37's rule that lets a fully replaced done story pass readiness matches the placeholder's text alone, so a made-up `replaced by US-NOPE-99` passes it.
- It has no requirement yet: DEF-R08 (the placeholder form) and DEF-R56 (the exception) do not say the placeholder is checked. A person decides whether a requirement is added, and what the check should do about placeholders written before `replaces:` existed (some name a ticket and no `replaces:` entry).
- It waits for US-DEF-37 because both change the same check.
- Found by the diff review of TASK-DLV-08 (2026-12-22): the docstring of `_replaces` in `template/scripts/backlog_check.py` (the lines that say crossing out is "the one allowed edit of a done ticket") is stale now that a done ticket allows two edits (crossing out and repointing a reference, DLV-R75). TASK-DLV-08 changes no code file, so this story, which changes the same function, should reword it to name both edits. Not a criterion; a person settles the story's criteria in `/define change`.

## Open questions

- Does the check apply to every `replaced by` placeholder in the repository, or only to those on a done story with no live criterion? A person decides; not yet settled.
