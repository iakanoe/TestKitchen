---
id: DEC-DLV-04
type: decision
title: Whether deliver.py context lists the tickets named in replaces
epic: EP-DLV
source_reqs: [DLV-R51]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

Should `deliver.py context <ID>` list the tickets a ticket names under `replaces:` among its related tickets, as it already does for `fixes:`?

## Context

- Found while planning US-DEF-33 (2026-11-26): `cmd_context` adds the tickets named in `fixes:` to the related tickets, but not those named in `replaces:`. US-DLV-41's Notes said that ticket is where the gap closes.
- US-DLV-41 was delivered on 2026-11-30 without it: none of its criteria asks for it, so building it there would have been scope creep (both final reviews of US-DLV-41 flagged the gap as still open).
- An agent delivering a ticket with `replaces:` must cross out the replaced criteria at step 10 of `playbooks/deliver.md`; `context` is what it reads at step 1, so today it reads the frontmatter to find them.

## Options

None recorded. Proposals:

- (a) Add a story: `context` lists each ticket named in `replaces:` among the related tickets, with the replaced criterion.
  - For: the agent sees, at the start, which done tickets it will edit, the same way it sees `fixes:` targets.
  - Against: one more story in the backlog for information the frontmatter already shows.
- (b) Leave `context` as it is.
  - For: nothing to build; `gate pr` and `backlog_check.py` already refuse a replaced criterion left live.
  - Against: `fixes:` and `replaces:` stay treated differently by `context`, for no recorded reason.

## Decides

- Whether a new story is written for `deliver.py context` and `replaces:`.

## Outcome

- Date: 2026-12-01.
- Answer: (a) `deliver.py context` lists each ticket named in `replaces:` among the related tickets, with the replaced criterion, through a new story.
- Decided by: Ianick Noejovich.
- Recorded in: requirement DLV-R71; US-DLV-45; decision log, "How the five open decisions were decided".
