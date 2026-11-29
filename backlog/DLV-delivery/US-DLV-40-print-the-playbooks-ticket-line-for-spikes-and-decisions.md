---
id: US-DLV-40
type: story
title: Print the playbook's Ticket line for spikes and decisions
epic: EP-DLV
source_reqs: [DLV-R50]
blocked_by: [US-DEF-33]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-11-26
replaces: [US-DLV-04/AC2, US-DLV-04/AC3, US-DLV-04/AC4]
---

As an agent delivering a spike or a decision, I want the change-request skeleton to carry the Ticket line the playbook asks for, so that I do not have to rewrite it.

## Acceptance criteria

- AC1: Given a spike, when `deliver.py pr-body <ID>` runs, then the Ticket section starts `None. Spike <ID>: ` and the Plan section starts `None.`.
- AC2: Given a decision, when `deliver.py pr-body <ID>` runs, then the Ticket section starts `None. Decides <ID>` and the Plan section starts `None.`.
- AC3: Given an epic, when `deliver.py pr-body <ID>` runs, then it prints a `FAIL` line saying that an epic is not delivered, prints no skeleton, and exits 1.
- AC4: (removed 2026-11-29, moved to US-DLV-44: already true, so no test can fail first)
- AC5: (removed 2026-11-29, moved to US-DLV-44: already true, so no test can fail first)

## Notes

- Implements DEC-DLV-03, option (b), decided 2026-11-25 by Ianick Noejovich. The story and task skeleton (US-DLV-04/AC1) and the hotfix comment (US-DLV-04/AC5) stay as US-DLV-04 records them. US-DLV-29 records the playbook's spike and decision variants, which already ask for these lines.
- Replaces US-DLV-04's AC2, AC3, and AC4 (the `replaces:` field, added at delivery once US-DEF-33 was done). The part of AC2 and AC4 that stays true for stories, tasks, spikes, and decisions is recorded in US-DLV-44 (adopted), since a criterion that already holds cannot pass `gate red`.
- A `FAIL <message>` line and exit 1 is how `pr-body` already refuses an ID that names no ticket (US-DLV-22/AC3).

## Open questions

- None. The decision log records this decision.
