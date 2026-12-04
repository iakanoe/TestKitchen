---
id: US-DEF-36
type: story
title: Check refine branches on the configured remote
epic: EP-DEF
source_reqs: [DEF-R55, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-DEF-16/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want `--refine` to look for an in-progress ticket's branch on the configured remote, so that it does not report every claimed ticket as unclaimed.

## Acceptance criteria

- AC1: Given an `in-progress` ticket whose branch (its file name without `.md`, lowercased) is not on the configured remote (CONF-R30), when `backlog_check.py --refine` runs, then it lists it, stops listing it once the branch is pushed, exits 0, and prints a warning instead of the check when that remote's branches cannot be listed.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the check behaves as before.
- Replaces US-DEF-16/AC6, which names `origin`. It is crossed out when this story is delivered.

## Open questions

- None. The check is fixed by DEF-R55.
