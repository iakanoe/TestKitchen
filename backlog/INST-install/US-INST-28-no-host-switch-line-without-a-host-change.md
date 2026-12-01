---
id: US-INST-28
type: story
title: No host-switch line without a host change
epic: EP-INST
source_reqs: [INST-R37]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
adopted: true
---

As a maintainer updating without switching hosts, I want `update` to say nothing about setting `host:` in `kitchen.yml`, so that the reminder only appears when there is a setting left to change.

## Acceptance criteria

- AC1: Given an install for one host, when `update --host <the same host>` or `update` without `--host` runs, then neither its plan nor the end of the run holds the line saying that `host:` in `kitchen.yml` must be set to the new host (US-INST-25/AC1).

## Notes

- Adopted 2026-12-01: the behavior predates this ticket (`update` has never printed such a line). This was US-INST-25's AC3, which states what stays true once US-INST-25/AC1 makes a host switch print the line; moved here because a criterion that already holds cannot pass `gate red`. Confirmed by Ianick Noejovich (decision log, "Criteria that already hold move to an adopted story", applied to US-INST-25 on 2026-12-01, as for US-GRD-16).
- Implements the second sentence's limit in INST-R37 ("An `update --host <host>` that changes the installed host ..."): the line belongs to a change of the installed host only.
- Tagged tests: `tests/test_init_host_switch.py`.

## Open questions

- None. Adopted behavior, confirmed by the owner.
