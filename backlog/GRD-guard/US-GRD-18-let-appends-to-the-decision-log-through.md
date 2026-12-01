---
id: US-GRD-18
type: story
title: Let appends to the decision log through
epic: EP-GRD
source_reqs: [GRD-R34]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
adopted: true
---

As a project owner, I want appends to the decision log to go through without a prompt, so that every delivery can record its decisions unattended.

## Acceptance criteria

- AC1: Given a shell append to `docs/decision-log.md` (`echo … >> docs/decision-log.md`, a `cat >> docs/decision-log.md` heredoc, `… | tee -a docs/decision-log.md`, or `echo … >> decision-log.md` run from inside `docs/`), when the guard checks it, then it lets it through.
- AC2: Given an Edit or MultiEdit call on `docs/decision-log.md` (also written `Docs/Decision-Log.md`), when the guard checks it, then it lets it through.

## Notes

- Adopted 2026-12-01: the behavior predates this ticket (US-GRD-08's AC3 lets every edit of the decision log through, and US-GRD-09's AC6 lets a shell write to it through). These were US-GRD-16's AC1 and AC2, the part of those two criteria that stays true once US-GRD-16 makes a Write call and a replacing or removing shell command ask; moved here because a criterion that already holds cannot pass `gate red`. Confirmed by Ianick Noejovich (decision log, "Criteria that already hold move to an adopted story", applied to US-GRD-16 on 2026-12-01).
- Implements GRD-R34's first clause (appending is free), as made exact on 2026-11-26. US-GRD-16 holds the other clause (replacing or removing asks).
- Tagged tests: `tests/test_guard_decision_log.py`.

## Open questions

- None. Adopted behavior, confirmed by the owner.
