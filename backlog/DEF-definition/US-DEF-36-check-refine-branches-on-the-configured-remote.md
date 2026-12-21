---
id: US-DEF-36
type: story
title: Check refine branches on the configured remote
epic: EP-DEF
source_reqs: [DEF-R55, CONF-R34]
blocked_by: [US-CONF-19, US-HOST-15]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
replaces: [US-DEF-16/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want `--refine` to look for an in-progress ticket's branch on the configured remote, so that it does not report every claimed ticket as unclaimed.

## Acceptance criteria

- AC1: Given `remote: upstream` and an `in-progress` ticket whose branch (its file name without `.md`, lowercased) is on `origin` but not on `upstream`, when `backlog_check.py --refine` runs, then it lists the ticket with a line saying its branch is not on `upstream` (the line reads ``in-progress, but branch `x` is not on upstream``), and exits 0.
- AC2: Given the same ticket after its branch is pushed to `upstream`, when `--refine` runs, then it no longer lists it, and exits 0.
- AC3: Given the configured remote exists but its branches cannot be listed, with or without a `remote` key, when `--refine` runs, then it prints a warning naming that remote instead of the check, still lists the other findings, and exits 0.
- AC4: Given no `remote` key and an `in-progress` ticket whose branch is not on `origin`, when `--refine` runs, then it lists the ticket with the same line naming `origin`, and stops listing it once the branch is pushed.
- AC5: Given `remote: upstream` and no remote named `upstream`, when `--refine` runs, then it lists every `in-progress` ticket as not on `upstream`, prints no warning, and exits 0.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the check behaves as before (AC4).
- Replaces the sixth criterion of US-DEF-16 (listed in `replaces:`), which names `origin` and holds three results in one criterion. AC1 to AC5 split and extend it; it is crossed out when this story is delivered.
- The pushed branches come from US-HOST-15 (HOST-R29), so this story waits for it. A missing remote gives the empty set (AC5); only a remote that exists but cannot be listed gives the warning (AC3). A test makes the remote unlistable with an unreachable URL or a fake `git`.
- An invalid `remote` makes the configuration fail to load, so `--refine` ends with the loader's error and exit 1, as for any configuration error today (US-CONF-19/AC3); "exits 0" above is for a loaded configuration.
- What a delivery updates: `refine` and `origin_branches` in `backlog_check.py` (the host must be built with the loaded configuration, since `hosts.Host(root)` without one reads `origin`), the `("origin", …)` warning label, the script's self-test, the existing `--refine` test that asserts today's line, and `CHANGELOG.md`.

## Open questions

- None. The check is fixed by DEF-R55.
