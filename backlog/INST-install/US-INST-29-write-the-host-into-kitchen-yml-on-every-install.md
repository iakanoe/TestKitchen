---
id: US-INST-29
type: story
title: Write the host into kitchen.yml on every install
epic: EP-INST
source_reqs: [INST-R38, INST-R39]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-INST-06/AC2]
---

As a developer installing Test Kitchen, I want the installed `kitchen.yml` to name its host, so that the configuration loads and nothing reads the host from the remote after the install.

## Acceptance criteria

- AC1: Given no `--host`, when an install runs, then an `origin` URL containing `github.com` gives github, one containing `gitlab` in any case gives gitlab, and any other URL or no `origin` gives manual, and `kitchen.yml` gets an uncommented `host: <host>` line followed by a comment that says the host was detected from the origin remote and why.
- AC2: Given an install without `--host` that has finished, when `python3 scripts/kitchen_lib.py --config` runs in the project, then it prints the host and exits 0.
- AC3: Given a `kitchen.yml` with no `host` key, when `doctor` runs, then its configuration check fails and says `host` is required and lists `github`, `gitlab`, and `manual`.

## Notes

- Decided 2026-12-03 by Ianick Noejovich (decision log, "The installer always writes host:"); recorded in INST-R38, which supersedes INST-R08.
- Replaces US-INST-06's AC2 only; US-INST-06's AC1, AC3, and AC4 stay live.
- The detection rule is unchanged from the installer's, and the host is shown in the install plan and confirmed (INST-R11).
- Existing installs without a `host:` line are not fixed by this ticket.
- INST-R39 adds the `doctor` check for a missing `host` (decided 2026-12-03). `doctor` already fails on a `host` left without a value (`init.py:1317`: no blank value is one of the three hosts).
- US-CONF-18 (the configuration requires `host`, CONF-R29) cannot finish before this ticket: a default install would write a `kitchen.yml` that does not load.

## Open questions

- None.
