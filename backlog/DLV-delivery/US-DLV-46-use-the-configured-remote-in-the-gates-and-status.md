---
id: US-DLV-46
type: story
title: Use the configured remote in the gates and status
epic: EP-DLV
source_reqs: [DLV-R72, DLV-R73, DLV-R74, CONF-R32]
blocked_by: [US-CONF-19, US-CONF-20, US-HOST-15]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-DLV-15/AC3, US-DLV-17/AC2, US-DLV-17/AC6, US-DLV-20/AC2, US-DLV-20/AC3]
---

As a project maintainer whose git remote is not named `origin`, I want the gates and `status` to measure against the configured remote, so that the delivery workflow runs without a rename.

## Acceptance criteria

- AC1: Given no `--base`, when `deliver.py gate pr` runs, then it measures from `<remote>/<default>`, or from the local default branch with `NOTE <remote>/<default> does not exist: measuring from the local <default> branch`, or fails asking for `--base=<rev>` when neither exists. `<remote>` is the configured remote (CONF-R30). With `remote: upstream`, an `origin/<default>` branch, and no `upstream/<default>`, it uses the local default branch with the NOTE naming `upstream/<default>`, never `origin/<default>`.
- AC2: Given a branch that does not contain `<remote>/<default>`, when `deliver.py gate merge` runs, then it fails saying the branch is behind `<remote>/<default>` and must merge it in, push, and wait for the check.
- AC3: Given `<remote>/<default>` cannot be fetched, when `deliver.py gate merge` runs, then it fails saying it cannot tell whether the branch is up to date with `<remote>/<default>`.
- AC4: Given `deliver.py gate merge` runs `gate pr` on the live description, when the remote is `upstream`, then it measures from `upstream/<default>`; and given the host reports the change request cannot be merged, then the failure says to merge `<remote>/<default>` into the branch, push, and wait for the check.
- AC5: Given in-progress, blocked, and open decision or spike tickets, when `deliver.py status` runs, then IN PROGRESS shows each in-progress ticket's branch and `on <remote>` or `not on <remote>` as of the last fetch, BLOCKED shows each unfinished ticket's open blockers, and OPEN DECISIONS AND SPIKES lists decisions and spikes that are not done or deferred with their status.
- AC6: Given tickets claimed by an open change request or a pushed branch, when `deliver.py status` runs, then the READY section lists the ready tickets in `next` order without the claimed ones; when the host cannot be read (a configured remote that cannot be listed included), it uses the branches seen at the last fetch of the configured remote and prints a NOTE.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the messages read as they did.
- Replaces US-DLV-15/AC3, US-DLV-17/AC2 and AC6, and US-DLV-20/AC2 and AC3, which name `origin` or hold a clause that does. They are crossed out when this story is delivered. AC5 restates all of US-DLV-20/AC3, and AC6 all of US-DLV-20/AC2, so no clause of either is left without a live criterion.
- `gate merge` runs `gate pr` against `<remote>/<default>` as the base (US-DLV-17/AC5), so AC1's base applies there too; AC4 is the test of that path.
- `status` reads the remote-tracking branches from the last fetch, with no network call, so "on the remote" means as of that fetch.
- The default branch comes from US-CONF-20, and the claimed branches from US-HOST-15, so this story waits for both.
- What a delivery updates: the usage text and docstrings in `deliver.py` that name `origin`, `status`'s output text, `CHANGELOG.md`, and any guide page that describes the gates and `status`.
- Not covered here: the playbooks' command text and US-DLV-01/AC4, US-DLV-23/AC2, and US-DLV-26/AC2, which also name `origin`. SPK-DLV-07 holds them.

## Open questions

- None. The gates and `status` are fixed by DLV-R72 to R74.
