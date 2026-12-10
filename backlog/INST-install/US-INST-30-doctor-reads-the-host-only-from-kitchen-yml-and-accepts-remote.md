---
id: US-INST-30
type: story
title: Doctor reads the host only from kitchen.yml and accepts remote
epic: EP-INST
source_reqs: [INST-R42, INST-R43, INST-R23, CONF-R30, CONF-R31, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-INST-20/AC1]
---

As a project maintainer whose git remote is not named `origin`, I want `doctor` to compare the installed host with `kitchen.yml`'s `host` only and to accept the `remote` setting, so that it neither guesses a host from a remote nor rejects my configuration.

## Acceptance criteria

- AC1: Given `kitchen.yml`'s `host` differs from the lock's host, when `doctor` runs, then it warns and suggests `update --host <that host>`.
- AC2: Given a `kitchen.yml` with no `host` and an `origin` URL that names another host than the lock's, when `doctor` runs, then it reports the missing `host` as a failed configuration check and prints no host-mismatch warning from the remote.
- AC3: Given a `kitchen.yml` with a valid `remote`, when `doctor` checks the configuration, then it does not report `remote` as an unknown key; given an invalid `remote` (as US-CONF-19/AC3 lists), then it fails with an error naming `remote`.

## Notes

- Implements DEC-CONF-04, option (b), with the person's choice of 2026-12-10 to drop the fallback (decision log, "Doctor reads the host only from kitchen.yml"). Today `doctor` reads the host from `kitchen.yml`, or else detects it from `origin`; since `host` is required (CONF-R29, INST-R39), the remote was read only for a configuration that already fails.
- Replaces US-INST-20/AC1, which says "or else the host detected from `origin`". It is crossed out when this story is delivered. AC1 here carries its first clause; AC2 is the part that fails first.
- US-INST-25/AC4 stays live: the fix offers both directions, now when AC1's warning shows (INST-R43). It names US-INST-20/AC1 in its Given; this story's AC1 is the criterion that Given now points to.
- `init.py` keeps its own copy of the known keys (it must work when piped), so AC3 changes that copy and its validation of `remote`; the library's loader is US-CONF-19.
- The installer's detection of the host from `origin` at install is unchanged (INST-R38).

## Open questions

- None. `doctor`'s check is fixed by INST-R42 and INST-R43.
