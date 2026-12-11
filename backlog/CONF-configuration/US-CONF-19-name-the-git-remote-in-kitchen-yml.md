---
id: US-CONF-19
type: story
title: Name the git remote in kitchen.yml
epic: EP-CONF
source_reqs: [CONF-R30, CONF-R31, CONF-R23]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
---

As a project maintainer whose git remote is not named `origin`, I want to set `remote` in `kitchen.yml`, so that the workflow uses my remote without my renaming it.

## Acceptance criteria

- AC1: Given a `kitchen.yml` with no `remote` key, or `remote:` left without a value, when the configuration is loaded, then the remote is `origin`, both as the loaded configuration's `remote` setting and as the `remote: 'origin'` line of `python3 scripts/kitchen_lib.py --config`.
- AC2: Given `remote: upstream`, or the same with surrounding whitespace, when the configuration is loaded, then the remote is `upstream`, in the same two places (the line reads `remote: 'upstream'`).
- AC3: Given a `remote` that is an empty or blank string, starts with `-` or `.`, holds a character other than ASCII letters, digits, `.`, `_`, and `-` (`orígin` included), or is not text, when the configuration is loaded, then it fails with an error naming `remote` and showing the value as parsed (its Python `repr`, see the Notes).
- AC4: Given a `kitchen.yml` with `remote` set and a misspelled key, when the configuration is loaded, then only the misspelled key is reported, and the known keys the error lists include `remote`.

## Notes

- Implements DEC-CONF-04, option (b), decided 2026-12-04 by Ianick Noejovich (decision log, "The git remote name is a kitchen.yml setting"). The default `origin` leaves every existing project unchanged. The person chose ASCII letters over any Unicode letter on 2026-12-10 (decision log, "Doctor reads the host only from kitchen.yml").
- This story only loads and validates the setting. What each script, the guard, and `doctor` do with it belongs to the stories that cite CONF-R34: US-CONF-20, US-GRD-20, US-GRD-21, US-HOST-15, US-DLV-46, and US-DEF-36 (and US-INST-30 for the installer's copy of the known keys).
- The `--config` line follows CONF-R23 (and US-CONF-14/AC3): it prints each loaded setting as `key: value`, in the same quoted form as `host:`.
- "Left without a value" is a YAML null (`remote:`), as in US-CONF-03 and US-CONF-18; `remote: ""` and `remote: "  "` are blank, so AC3 applies. Surrounding whitespace is trimmed as for the sibling settings, and only the trimmed value is checked. The error shows the value as the loader parsed it, in its Python `repr` (for `" -x "`, `' -x '` with its spaces; for `remote: yes`, `True`), and the installer's `doctor` shows it the same way (US-INST-30/AC3).
- "Not text" in AC3 covers what a bare YAML value parses to: `remote: 123`, `remote: yes`, `remote: 1.5`, a date, and a list. The quoted `"123"` is text, and digits are allowed, so it is valid.
- AC4 extends US-CONF-01/AC5 (an unknown key is an error naming it and listing the known keys), which stays live: here the new part is that `remote` is accepted and appears in the list. A test of US-CONF-01/AC5 that hard-codes the known keys is updated in the same delivery.
- The installer's `doctor` keeps its own copy of the known keys in `init.py` (it must work when piped), so it rejects `remote` until US-INST-30/AC3 is delivered. This story does not touch `init.py`.
- What a delivery updates: the loader's known keys and its self-test, `guide/configuration.md` (the optional-keys table has no `remote` row), and `CHANGELOG.md`.
- `kitchen.yml` is a protected path, so an edit to `remote` asks a person (GRD-R19).

## Open questions

- None. The setting and its rules are fixed by CONF-R30 and CONF-R31.
