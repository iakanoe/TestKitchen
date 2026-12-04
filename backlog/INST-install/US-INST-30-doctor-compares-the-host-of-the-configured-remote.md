---
id: US-INST-30
type: story
title: Doctor compares the host of the configured remote
epic: EP-INST
source_reqs: [INST-R40, INST-R41, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-INST-20/AC1]
---

As a project maintainer whose git remote is not named `origin`, I want `doctor` to compare the installed host with the host of the configured remote, so that it neither misses a host switch nor warns about a remote I do not use.

## Acceptance criteria

- AC1: Given `kitchen.yml`'s `host`, or else the host detected from the configured remote (CONF-R30), differs from the lock's host, when `doctor` runs, then it warns and suggests `update --host <that host>`.
- AC2: Given `remote: upstream` and an `origin` URL that names another host than `upstream`'s, when `doctor` runs, then it reads only `upstream`'s URL.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and `doctor` behaves as before.
- Replaces US-INST-20/AC1, which names `origin`. It is crossed out when this story is delivered. US-INST-25/AC4 (the fix offers both directions) does not name a remote and stays live; INST-R41 states it for the configured remote.
- The installer keeps detecting the host from `origin` at install (INST-R38, unchanged); only `doctor` reads the configured remote.

## Open questions

- None. `doctor`'s check is fixed by INST-R40 and INST-R41.
