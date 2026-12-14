---
id: US-DEF-37
type: story
title: Let a fully replaced done story pass readiness
epic: EP-DEF
source_reqs: [DEF-R56]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-14
replaces: [US-DEF-06/AC2]
---

As a person or agent whose new story replaces every criterion of a done story, I want `backlog_check.py` to accept the done story once all its criteria are crossed out as replaced, so that delivering the replacing story does not leave the backlog failing its own check.

## Acceptance criteria

- AC1: Given a `done` story or task with no live criterion, when it has at least one criterion and every one is crossed out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ticket ID>)`, with a single ticket ID and nothing else after it, then `backlog_check.py` reports no error that it needs at least one live acceptance criterion.
- AC2: Given a `done` story or task with no live criterion, when it has no criterion at all, or any criterion is crossed out in another form (a reason such as `(removed 2026-12-14, no longer needed)`, or `replaced by` with no ticket ID or with more than one), then `backlog_check.py` reports an error that it needs at least one live acceptance criterion.
- AC3: Given a `ready` or `in-progress` story or task with no live criterion, whatever its crossed-out criteria say (all replaced, mixed, other, or none), when `backlog_check.py` runs, then it reports an error that it needs at least one live acceptance criterion.

## Notes

- Replaces US-DEF-06's second criterion (it names `done` among the statuses where no live criterion is an error, which AC1 contradicts). US-DEF-06 keeps AC1, AC3, AC4, and AC5; once this story is delivered, AC2 is crossed out there as `- AC2: (removed YYYY-MM-DD, replaced by US-DEF-37)`, as `backlog/README.md` says. The rest of that criterion's rule lives on here: AC2 and AC3 keep the error for every case AC1 does not allow.
- Found while delivering US-CONF-20, which replaces all four criteria of the done story US-CONF-06: crossing them out left a done story with no live criterion, and the check rejected it. US-CONF-20 waits for this story (`blocked_by`).
- "Replaced" is matched by the placeholder's text alone: this story does not look the named ticket up. US-DEF-33 checks from the other side (the replacing ticket's `replaces:` entries must exist, be crossed out once it is done, and so on), but nothing checks from a placeholder that the ticket it names exists, is done, and lists that criterion. That is a gap, filed as the draft story US-DEF-38 and recorded in the decision log; until it is delivered, a hand-written `replaced by <ID>` placeholder passes this story's rule.
- DEF-R56 repeats DEF-R09's owner, release, and `source_reqs` clauses unchanged. US-DEF-06 and DEC-DEF-02 still cite the superseded DEF-R09 (a done ticket is not rewritten), so those clauses stay proven by US-DEF-06's other criteria; this story proves only the live-criterion clause.
- What a delivery updates: the readiness check and the module docstring of `template/scripts/backlog_check.py` (its list of what it checks says "a live criterion"), the "Readiness" lines of `template/backlog/README.md` and the "Readiness" paragraph of `guide/concepts.md` (each states the rule that stories and tasks have at least one live criterion), and `CHANGELOG.md`; the root copies change only through `init.py update`.
- The rule is DEF-R56, which replaced DEF-R09 on 2026-12-14 with the person's yes (decision log).

## Open questions

- None. The rule is fixed by DEF-R56.
