---
id: US-CONF-19
type: story
title: Name the git remote in kitchen.yml
epic: EP-CONF
source_reqs: [CONF-R30, CONF-R31, CONF-R32]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

As a project maintainer whose git remote is not named `origin`, I want to set `remote` in `kitchen.yml`, so that the workflow uses my remote without my renaming it.

## Acceptance criteria

- AC1: Given a `kitchen.yml` with no `remote` key, or `remote:` left without a value, when the configuration is loaded, then the remote is `origin`.
- AC2: Given `remote: upstream`, or the same with surrounding whitespace, when the configuration is loaded, then the remote is `upstream`.
- AC3: Given a `remote` that is blank, starts with `-` or `.`, holds a character other than letters, digits, `.`, `_`, and `-`, or is not text, when the configuration is loaded, then it fails with an error naming `remote` and showing the value received.
- AC4: Given a `kitchen.yml` with `remote` set and a misspelled key, when the configuration is loaded, then only the misspelled key is reported, and the known keys the error lists include `remote`.

## Notes

- Implements DEC-CONF-04, option (b), decided 2026-12-04 by Ianick Noejovich (decision log, "The git remote name is a kitchen.yml setting"). The default `origin` leaves every existing project unchanged.
- This story only loads and validates the setting. What each script, the guard, and `doctor` do with it belongs to the stories that cite CONF-R32: US-CONF-20, US-GRD-20, US-HOST-15, US-DLV-46, US-DEF-36, and US-INST-30.
- The installer does not write or detect `remote` (INST-R38 is unchanged): a project whose remote has another name installs with `--host` and then sets `remote` by hand.
- `kitchen.yml` is a protected path, so an edit to `remote` asks a person (GRD-R19).

## Open questions

- None. The setting and its rules are fixed by CONF-R30 and CONF-R31.
