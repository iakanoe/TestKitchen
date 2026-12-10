---
id: US-INST-30
type: story
title: Doctor reads the host only from kitchen.yml and accepts remote
epic: EP-INST
source_reqs: [INST-R42, INST-R43, INST-R23, CONF-R30, CONF-R31]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-INST-20/AC1]
---

As a project maintainer whose git remote is not named `origin`, I want `doctor` to compare the installed host with `kitchen.yml`'s `host` only and to accept the `remote` setting, so that it neither guesses a host from a remote nor rejects my configuration.

## Acceptance criteria

- AC1: Given `kitchen.yml`'s `host` is `github`, `gitlab`, or `manual` and differs from the lock's host, when `doctor` runs, then it warns `kitchen.yml says host <x>, but the CI files installed are for <y>` and suggests `update --host <x>`.
- AC2: Given a `kitchen.yml` whose `host` is absent, empty, or not one of those three values, and an `origin` URL that names another host than the lock's, when `doctor` runs, then it reports the failed configuration check for `host` and prints no host-mismatch warning: it reads no remote.
- AC3: Given a `kitchen.yml` whose `remote` is absent, left without a value, or text that CONF-R30 allows (surrounding whitespace trimmed), when `doctor` checks the configuration, then it does not report `remote` as an unknown key; given a `remote` that US-CONF-19/AC3 lists as invalid, then the check fails with an error naming `remote` and showing the value as received.

## Notes

- Implements DEC-CONF-04, option (b), with the person's choice of 2026-12-10 to drop the fallback (decision log, "Doctor reads the host only from kitchen.yml"). Today `doctor` reads the host from `kitchen.yml`, or else detects it from `origin`; since `host` is required (CONF-R29, INST-R39), the remote was read only for a configuration that already fails.
- Replaces US-INST-20/AC1, which says "or else the host detected from `origin`". It is crossed out when this story is delivered. AC1's comparison already works today, so its new observable result is the warning's wording (the person chose the reword on 2026-12-10 over moving the clause to an adopted story); AC2 and AC3 fail first.
- The warning today reads "kitchen.yml or the origin remote says host …, but the CI files installed are for …". The frozen tests in `tests/test_init_host_switch.py` that assert that text, and `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` (which deletes `host:` and expects the remote to drive the warning), are updated or removed in the same delivery.
- US-INST-25/AC4 stays live: the fix offers both directions, now when AC1's warning shows (INST-R43). It names US-INST-20/AC1 in its Given; this story's AC1 is the criterion that Given now points to.
- `init.py` keeps its own copy of the known keys (it must work when piped), so AC3 changes that copy and its validation of `remote`; the library's loader is US-CONF-19.
- The installer's detection of the host from `origin` at install is unchanged (INST-R38).
- What a delivery updates: `guide/install.md`, `guide/configuration.md`, `CHANGELOG.md`, and the comment on `CONFIG_KEYS` in `init.py`.

## Open questions

- None. `doctor`'s check is fixed by INST-R42 and INST-R43.
