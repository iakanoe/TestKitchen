---
id: US-INST-30
type: story
title: Doctor reads the host only from kitchen.yml and accepts remote
epic: EP-INST
source_reqs: [INST-R42, INST-R43, INST-R23, INST-R13, CONF-R30, CONF-R31]
blocked_by: [US-CONF-19, TASK-DLV-08]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-INST-20/AC1]
---

As a project maintainer whose git remote is not named `origin`, I want `doctor` to compare the installed host with `kitchen.yml`'s `host` only and to accept the `remote` setting, so that it neither guesses a host from a remote nor rejects my configuration.

## Acceptance criteria

- AC1: Given `kitchen.yml`'s `host` is `github`, `gitlab`, or `manual` and differs from the lock's host, when `doctor` runs, then it warns `kitchen.yml says host <x>, but the CI files installed are for <y>` and suggests `update --host <x>`; the host CLI it checks is `<x>`'s.
- AC2: Given no readable `kitchen.yml` (missing, not valid YAML, not a mapping, or not UTF-8 text), or one whose `host` is absent, empty, not one of those three values, or not a single value (a list, say), and an `origin` URL that names another host than the lock's, when `doctor` runs, then it prints no host-mismatch warning, raises no exception, and checks the CLI of the host in the lock: it reads no remote. The failed configuration check it also reports is that of US-INST-18/AC2 and US-INST-29/AC3.
- AC3: Given a `kitchen.yml` whose `remote` is absent, left without a value, or text that CONF-R30 allows (surrounding whitespace trimmed), when `doctor` checks the configuration, then it does not report `remote` as an unknown key; given a `remote` that US-CONF-19/AC3 lists as invalid, then the check fails with an error naming `remote` and showing the value as parsed, in its Python `repr` (`' -x '` with its spaces, `True` for `yes`, and `'orígin'`).
- AC4: Given a new install, when it writes `kitchen.yml`, then `remote` is listed commented out with a one-line explanation (INST-R13), as the other optional keys are.

## Notes

- Implements DEC-CONF-04, option (b), with the person's choice of 2026-12-10 to drop the fallback (decision log, "Doctor reads the host only from kitchen.yml"). Today `doctor` reads the host from `kitchen.yml`, or else detects it from `origin`; since `host` is required (CONF-R29, INST-R39), the remote was read only for a configuration that already fails.
- Replaces the first criterion of US-INST-20 (listed in `replaces:`), which says "or else the host detected from `origin`". It is crossed out when this story is delivered. AC1's comparison already works today, so its new observable result is the warning's wording (the person chose the reword on 2026-12-10 over moving the clause to an adopted story); AC2 and AC3 fail first. The delivery also repoints the references to the crossed-out criterion in the done ticket US-INST-25 (its AC4 and a Note) to AC1 here, as TASK-DLV-08 allows, so this story waits for that task.
- The warning today reads "kitchen.yml or the origin remote says host …, but the CI files installed are for …". The frozen tests in `tests/test_init_host_switch.py` that assert that text are updated, and `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` (which deletes `host:` and expects the remote to drive the warning) is reworked to set `host: gitlab` against a GitHub lock, not removed, because US-INST-25/AC4 stays live.
- AC2 restates part of US-INST-18/AC2 and US-INST-29/AC3 (the failed configuration check for an invalid or absent `host`); the new part is that no remote is read. With no readable `kitchen.yml` there is no host to compare, so no warning.
- `doctor`'s unknown-key text stays as it is today (it names the key and does not list the known keys); CONF-R31 is cited here for the known set, which now includes `remote`, and its list in the error is for the library's loader, US-CONF-19/AC4. CONF-R32 still lists "`doctor`'s remote check", which INST-R42 contradicts ("never reads a git remote"); this story does not implement it (see Open questions).
- `init.py` keeps its own copy of the known keys (it must work when piped), so AC3 changes that copy and its validation of `remote`; the library's loader is US-CONF-19.
- The installer's detection of the host from `origin` at install is unchanged (INST-R38).
- AC4 is INST-R13's rule applied to the new key: US-INST-09/AC4 stays live for the keys that existed when it was written, and AC4 here is the part for `remote`; the delivery adds the line to `template/kitchen.yml.tmpl`, and its test reads the file an install writes.
- Which host's CLI `doctor` checks: `kitchen.yml`'s host when it is valid (AC1, as today), and the lock's host when it gives none (AC2) is the delivery's reading of INST-R42 ("the host's CLI"), which the person confirms with this story's criteria.
- A `kitchen.yml` that is not UTF-8 text makes `doctor` raise today; AC2 includes it, so the delivery fixes it for `doctor`. PyYAML missing is out of scope (`doctor` reports it already).
- After the rework, `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` keeps its name and tag, with `host: gitlab` set, so the history of the tag stays readable.
- If TASK-DLV-08 changes how a reference to a replaced criterion is repointed, this story's delivery follows the task's rule; if the repoint of US-INST-25's references is refused, the delivery stops and asks.
- INST-R23 lists what `doctor` fails on and omits `remote`; the change request proposes adding it, and until a person agrees AC3's second half rests on CONF-R30 and the decision of 2026-12-10.
- What a delivery updates: `guide/install.md`, `guide/configuration.md`, `CHANGELOG.md`, and the comment on `CONFIG_KEYS` in `init.py`.

## Open questions

- None for the story. `docs/` holds two gaps a person resolves, each proposed in the change request and not written: CONF-R32 lists "`doctor`'s remote check" while INST-R42 says `doctor` never reads a git remote, and INST-R23 does not list an invalid `remote`. Nothing here is decided by either.
