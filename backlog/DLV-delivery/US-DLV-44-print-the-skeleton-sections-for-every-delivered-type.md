---
id: US-DLV-44
type: story
title: Print the skeleton's sections for every delivered type
epic: EP-DLV
source_reqs: [DLV-R50]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
adopted: true
---

As an agent delivering a ticket, I want the change-request skeleton to hold every section the playbook asks for, so that I fill the description in instead of building it.

## Acceptance criteria

- AC1: Given a story, task, spike, or decision, when `deliver.py pr-body <ID>` runs, then it prints the sections Ticket, Plan, Gaps found (`- None`), Decisions (`- None`), Platform changes (`- None`), Test changes (`None`), Review report, and Checks, in that order.
- AC2: Given autonomy `supervised` and a story, task, spike, or decision, when `deliver.py pr-body <ID>` runs, then the Plan section ends with empty `Plan approved by:` and `Tests approved by:` lines.

## Notes

- Adopted 2026-11-29: the behavior predates the backlog (US-DLV-04, adopted 2026-11-25). These were US-DLV-40's AC4 and AC5, the part of US-DLV-04's AC2 and AC4 that stays true once US-DLV-40 refuses epics; moved here because a criterion that already holds cannot pass `gate red`. Confirmed by Ianick Noejovich (decision log, "Criteria that already hold move to an adopted story").
- Tagged tests: `tests/test_dlv_pr_body_sections.py`.

## Open questions

- None. Adopted behavior, confirmed by the owner.
