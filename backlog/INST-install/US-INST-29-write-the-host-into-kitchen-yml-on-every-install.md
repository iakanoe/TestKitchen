---
id: US-INST-29
type: story
title: Write the host into kitchen.yml on every install
epic: EP-INST
source_reqs: [INST-R38, INST-R39, CONF-R29]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
refined: 2026-12-04
replaces: [US-INST-06/AC2]
---

As a developer installing Test Kitchen, I want the installed `kitchen.yml` to name its host, so that the configuration loads and nothing reads the host from the remote after the install.

## Acceptance criteria

- AC1: Given no `--host`, when an install runs, then an `origin` URL containing `github.com` gives github, one containing `gitlab` in any case gives gitlab, and any other URL or no `origin` gives manual, and the `kitchen.yml` the install writes (the `kitchen.yml.kitchen-new` copy when a `kitchen.yml` already exists, US-INST-08/AC2) gets an uncommented `host: <host>` line, with a comment on the same line that contains `detected from the origin remote` and the same reason the plan shows (INST-R11).
- AC2: (removed 2026-12-04, replaced by AC5: the check could not fail before the change)
- AC3: Given a `kitchen.yml` with no `host` key, when `doctor` runs, then its configuration check fails and says `host` is required and lists `github`, `gitlab`, and `manual`.
- AC4: Given `--host github`, `--host gitlab`, or `--host manual`, when an install runs, then the `host:` line (US-INST-06/AC1) in the `kitchen.yml` the install writes (the `kitchen.yml.kitchen-new` copy when one exists) has a comment on the same line that contains `given with --host`.
- AC5: Given an install that has finished, when the `origin` URL is changed to another host's and `python3 scripts/kitchen_lib.py --config` runs in the project, then it prints `host: '<host>'` with the host the install wrote.

## Notes

- Decided 2026-12-03 by Ianick Noejovich (decision log, "The installer always writes host:"); recorded in INST-R38, which supersedes INST-R08.
- Replaces US-INST-06's AC2 only; US-INST-06's AC1, AC3, and AC4 stay live.
- The detection rule is unchanged from the installer's, and the host is shown in the install plan and confirmed (INST-R11).
- Existing installs without a `host:` line are not fixed by this ticket.
- INST-R39 adds the `doctor` check for a missing `host` (decided 2026-12-03). `doctor` already fails on a `host` left without a value (no blank value is one of the three hosts).
- The detection rule has two edges that stay as they are: a URL containing both `github.com` and `gitlab` gives github (`github.com` is checked first), and `GitHub.com` in upper case gives manual (only the `gitlab` check ignores case).
- AC5 is the hand-off between the install and the loader; US-CONF-18/AC4 covers the loader alone. `kitchen_lib.py --config` prints each setting as `name: <repr>`, so the host line is `host: 'github'`, with quotes.
- `tests/test_init_host_switch.py::test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` relies on a default install leaving `host` commented, so the `origin` remote decides. The delivery reworks it (for example, deletes the `host:` line first) and updates the stale `set_host` docstring there. US-INST-25/AC4 itself still holds.
- Still describing the host as optional or detected, for the delivery to find: the `{{host_line}}` comment in `template/kitchen.yml.tmpl` (it says "optional"), the host line text in `config_values` in `init.py`, the `--host` help text in `init.py` ("default: detected from the origin remote"), and `guide/install.md` (host detection). `docs/spec-v0.1.md` shows the commented `# host:` line; it is the approved spec, so the delivery lists it in its decision-log entry and does not edit it.
- AC3 sits next to US-INST-18/AC2 (a `host` other than the three fails `doctor`'s configuration check) and does not repeat it. A `host:` left without a value fails as an invalid host under INST-R23, so no criterion here covers it.
- The delivery reworks the installer tests that assert the commented `# host:` line (the behavior of US-INST-06's AC2, now replaced) and the `doctor` tests whose `kitchen.yml` has no `host`. Those tests are not frozen, because the ticket changes what they assert.
- CONF-R29 is cited for AC5 only: that a `host` written in `kitchen.yml` is used whatever the `origin` URL is (the loader's rule, which US-CONF-18/AC4 states alone).
- The comment sits on the same line as `host:` (AC1, AC4). INST-R38 says only "followed by a comment"; same-line placement was chosen 2026-12-04 by Ianick Noejovich. For `--host`, the flag is the reason: the file says `given with --host`, and the install plan keeps its own wording (`chosen with --host`).
- `doctor`'s host-and-CI check still falls back to detection when `host` is absent (INST-R20); this ticket does not change it, as US-CONF-18's Notes also say.
- A `host:` left without a value is "invalid host" in `doctor` (INST-R23) but "`host` is required" in the loader (US-CONF-18/AC2). The difference is deliberate; the messages are not unified.
- US-CONF-18 (the configuration requires `host`, CONF-R29) cannot finish before this ticket: a default install would write a `kitchen.yml` that does not load.

## Open questions

- None.
