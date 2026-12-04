---
id: US-DLV-46
type: story
title: Use the configured remote in the gates and status
epic: EP-DLV
source_reqs: [DLV-R72, DLV-R73, DLV-R74, CONF-R32]
blocked_by: [US-CONF-19, US-CONF-20]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-DLV-15/AC3, US-DLV-17/AC2, US-DLV-17/AC6, US-DLV-20/AC3]
---

As a project maintainer whose git remote is not named `origin`, I want the gates and `status` to measure against the configured remote, so that the delivery workflow runs without a rename.

## Acceptance criteria

- AC1: Given no `--base`, when `deliver.py gate pr` runs, then it measures from `<remote>/<default>`, or from the local default branch with `NOTE <remote>/<default> does not exist: measuring from the local <default> branch`, or fails asking for `--base=<rev>` when neither exists. `<remote>` is the configured remote (CONF-R30).
- AC2: Given a branch that does not contain `<remote>/<default>`, when `deliver.py gate merge` runs, then it fails saying the branch is behind and must merge it in, push, and wait for the check.
- AC3: Given `<remote>/<default>` cannot be fetched, when `deliver.py gate merge` runs, then it fails saying it cannot tell whether the branch is up to date.
- AC4: Given in-progress tickets, when `deliver.py status` runs, then IN PROGRESS shows each in-progress ticket's branch and whether it is on the configured remote.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and the messages read as they did.
- Replaces US-DLV-15/AC3, US-DLV-17/AC2 and AC6, and US-DLV-20/AC3, which name `origin`. They are crossed out when this story is delivered; the rest of those stories do not name a remote and stay live.
- The default branch comes from US-CONF-20, so this story waits for it.

## Open questions

- None. The gates and `status` are fixed by DLV-R72 to R74.
