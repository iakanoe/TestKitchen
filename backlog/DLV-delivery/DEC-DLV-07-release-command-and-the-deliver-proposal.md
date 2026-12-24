---
id: DEC-DLV-07
type: decision
title: A separate release command that deliver all proposes
epic: EP-DLV
source_reqs: [DLV-R76, DLV-R77, DLV-R78]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

What is `/release`, and does `/deliver all` propose it?

## Context

- A release is a bullet in `AGENTS.md` ("Releasing") today, outside `/define` and `/deliver`; release 0.2.0 was its first run and showed gaps (TASK-DLV-10).
- Requested by the owner on 2026-12-24: "I think I want /release to exist as a separate command.. but also I want /deliver (all?) to propose running /release if it deems fit (maybe when all things in a slice are done? idk)". The trigger is the owner's open suggestion, confirmed in this round with the two cases below.
- `releases:` slices exist in `kitchen.yml` (CONF-R08), and `deliver.py release-notes` lists done tickets by slice or since the last tag (DLV-R49).
- A later major version may put every script behind one command (DEC-INST-06, draft); `/release` is shaped to map onto a future `kitchen release`.

## Options

- (a) A separate `/release` command (a playbook and a skill) that `/deliver all` proposes when a release looks due.
  - For: it is the owner's shape: release stays a deliberate step and delivery stays unattended.
  - Against: a new playbook, skill, and `next` output, and a heuristic ("looks due") that needs tests and can nag.
- (b) `/release` only; `/deliver` never proposes it.
  - For: smaller.
  - Against: the person must remember to run it.
- (c) Defer to the single-command decision (DEC-INST-06).
  - For: nothing built twice.
  - Against: the release stays an `AGENTS.md` bullet for a major version.

## Recommendation

(a). It beats (b) on the owner's wish, and beats (c) because `/release` can map onto a future command. Strongest reason against: the "looks due" heuristic can nag.

## Decides

- Whether `/release` exists, and whether `/deliver all` proposes it and when.

## Outcome

Decided on 2026-12-24 by Ianick Noejovich: option (a). A release looks due when a release slice is complete or, with no slices, when nothing is ready and done tickets exist since the last tag. Recorded in DLV-R76, DLV-R77, DLV-R78, TASK-DLV-11 (draft), US-DLV-47 (draft), and the decision-log entry "Releases run in the same flow as define and deliver".
