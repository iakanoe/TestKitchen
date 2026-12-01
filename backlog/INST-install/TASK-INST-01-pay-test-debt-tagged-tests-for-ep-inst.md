---
id: TASK-INST-01
type: task
title: "Pay test debt: tagged tests for EP-INST"
epic: EP-INST
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: deferred
---

The adopted criteria of EP-INST are proven today only by untagged tests in files that carry the no-trace marker, or only by review, so `--test-debt` lists them all. This task adds tagged tests in new test files that hold no example tickets, so each criterion a test can check is proven by a test the backlog check counts.

## Acceptance criteria

- AC1: Every adopted criterion of EP-INST that a test can check has a tagged test in a test file without the no-trace marker.
- AC2: python3 scripts/backlog_check.py --test-debt lists only criteria that only a review can check.

## Notes

The adopt notes for EP-INST map each criterion to the untagged tests that prove it today, or say that none does or that only a review can.
- Deferred 2026-12-01 by Ianick Noejovich (decision log, "The six test-debt tasks are deferred"): nothing that is ready or being built depends on this debt, and `python3 scripts/backlog_check.py --test-debt` keeps listing it (about 108 story criteria for this epic). Until resumed, the criteria stay untested by tagged tests and the list stays as it is.
- What a ticket-mode review of the first of the six (the EP-CONF task, whose wording the six share) found, to start the next refinement from: (1) this task's AC2 cannot be met as written, because `--test-debt` lists the whole backlog's debt, not one epic's, and does not list adopted tasks; (2) the "adopt notes" that map each criterion to the untagged tests that prove it do not exist, so "a test can check" has no source, and a criterion only a review can check needs a `(review)` marker, which edits a done story and needs a person's yes; (3) AC1 counts the epic's adopted tasks and AC2 does not, so they measure different sets; (4) two criteria stand for the whole epic's criteria, which is too much for a plan or a review to check one by one, so a split by story group is needed; (5) the task does not say it is untestable, so `gate red` would find no failing test; new tests should carry the stories' tags, assert each criterion's result, and carry no `test-kitchen: no-trace` marker.
- To resume: run `/define refine` on this task, starting from those five points, and set it back to `draft` first.

## Open questions

- None.
