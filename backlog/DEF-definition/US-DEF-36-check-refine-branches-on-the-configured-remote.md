---
id: US-DEF-36
type: story
title: Check refine branches on the configured remote
epic: EP-DEF
source_reqs: [DEF-R55, CONF-R32]
blocked_by: [US-CONF-19, US-HOST-15]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-DEF-16/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want `--refine` to look for an in-progress ticket's branch on the configured remote, so that it does not report every claimed ticket as unclaimed.

## Acceptance criteria

- AC1: Given `remote: upstream` and an `in-progress` ticket whose branch (its file name without `.md`, lowercased) is on `origin` but not on `upstream`, when `backlog_check.py --refine` runs, then it lists the ticket as not on `upstream`, and exits 0.
- AC2: Given the same ticket after its branch is pushed to `upstream`, when `--refine` runs, then it no longer lists it.
- AC3: Given the configured remote's branches cannot be listed, when `--refine` runs, then it prints a warning naming that remote instead of the check, and exits 0.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the check behaves as before; the tests also run with it unset.
- Replaces US-DEF-16/AC6, which names `origin` and holds three results in one criterion. AC1 to AC3 split it; the criterion is crossed out when this story is delivered.
- The pushed branches come from US-HOST-15 (HOST-R29), so this story waits for it. With no remote of the configured name the set is empty, so every in-progress ticket is listed (HOST-R29); only a remote that exists but cannot be listed gives the warning.
- An invalid `remote` makes the configuration fail to load, so `--refine` ends with the loader's error and exit 1, as for any configuration error today (US-CONF-19/AC3); AC1's "exits 0" is for a loaded configuration.

## Open questions

- None. The check is fixed by DEF-R55.
