---
id: US-DLV-46
type: story
title: Use the configured remote in the gates and status
epic: EP-DLV
source_reqs: [DLV-R72, DLV-R73, DLV-R74, CONF-R34]
blocked_by: [US-CONF-19, US-CONF-20, US-HOST-15, TASK-DLV-08]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
replaces: [US-DLV-15/AC3, US-DLV-17/AC2, US-DLV-17/AC6, US-DLV-20/AC2, US-DLV-20/AC3]
---

As a project maintainer whose git remote is not named `origin`, I want the gates and `status` to measure against the configured remote, so that the delivery workflow runs without a rename.

## Acceptance criteria

- AC1: Given no `--base`, when `deliver.py gate pr` runs, or `deliver.py gate merge` runs it on the live description, then it measures from `<remote>/<default>`, or from the local default branch with `NOTE <remote>/<default> does not exist: measuring from the local <default> branch`, or fails with a message naming `<remote>/<default>` and asking for `--base=<rev>` when neither exists. `<remote>` is the configured remote (CONF-R30). With `remote: upstream`, an `origin/<default>` branch, and no `upstream/<default>`, it uses the local default branch with the NOTE naming `upstream/<default>`, never `origin/<default>`.
- AC2: Given a branch that does not contain `<remote>/<default>`, when `deliver.py gate merge` runs, then it fails saying the branch is behind `<remote>/<default>` and must merge it in, push, and wait for the check.
- AC3: Given `<remote>/<default>` cannot be fetched, when `deliver.py gate merge` runs, then it fails saying it cannot tell whether the branch is up to date with `<remote>/<default>`.
- AC4: Given the host reports that the change request cannot be merged, when `deliver.py gate merge` runs, then the failure says to merge `<remote>/<default>` into the branch, push, and wait for the check.
- AC5: Given in-progress, blocked, and open decision or spike tickets, when `deliver.py status` runs, then IN PROGRESS shows each in-progress ticket's branch and `on <remote>` or `not on <remote>` as of the last fetch (`on upstream` with `remote: upstream`), BLOCKED shows each unfinished ticket's open blockers, and OPEN DECISIONS AND SPIKES lists decisions and spikes that are not done or deferred with their status.
- AC6: Given tickets claimed by an open change request or by a branch pushed to the configured remote, when `deliver.py status` runs, then the READY section lists the ready tickets in `next` order without the claimed ones; when the host cannot be read (a configured remote that cannot be listed included), it uses the branches seen at the last fetch of the configured remote and prints a line that starts `NOTE claimed branches read from the last fetch`.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the messages read as they did. Each test runs with `remote: upstream` and a different `origin` present, so that a hard-coded `origin` fails it; the default case runs once besides.
- Replaces five criteria of US-DLV-15, US-DLV-17, and US-DLV-20 (listed in `replaces:`), which name `origin` or hold a clause that does; the second criterion of US-DLV-20 is replaced because AC6 adds the configured-remote fallback to its READY list. They are crossed out when this story is delivered. AC5 restates the whole third criterion of US-DLV-20, and AC6 the whole second, so no clause of either is left without a live criterion.
- `gate merge` runs `gate pr` against `<remote>/<default>` as the base (DLV-R73), so AC1's base applies to it, and AC4's message extends the "cannot be merged" failure that US-DLV-16/AC4 requires (authorized by CONF-R34, which names the configured remote wherever the workflow names one).
- `status` reads the remote-tracking branches from the last fetch, with no network call, so "on the remote" means as of that fetch.
- The default branch comes from US-CONF-20, and the claimed branches from US-HOST-15, so this story waits for both. It also waits for TASK-DLV-08: US-HOST-13 cites the second criterion of US-DLV-20, and the delivery repoints that reference.
- What a delivery updates: the usage text and docstrings in `deliver.py` that name `origin`, `status`'s output text, `guide/hosts.md` line 42 (the gate's "behind `origin/<default>`"; line 38 belongs to US-HOST-15), and `CHANGELOG.md`.
- Not covered here: the playbooks' command text and US-DLV-01/AC4, US-DLV-23/AC2, and US-DLV-26/AC2, which also name `origin`. SPK-DLV-07 holds them.

## Open questions

- None. The gates and `status` are fixed by DLV-R72 to R74.
