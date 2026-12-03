---
id: US-CONF-18
type: story
title: Take the host only from kitchen.yml
epic: EP-CONF
source_reqs: [CONF-R29]
blocked_by: [US-INST-29]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-CONF-05/AC1, US-CONF-05/AC3, US-CONF-05/AC4, US-CONF-05/AC5]
---

As a project maintainer, I want the host to be only what `kitchen.yml` says, so that nothing is guessed from the `origin` URL and a project with no `host` is told to set one instead of getting a wrong or silent host.

## Acceptance criteria

- AC1: Given `host` is `github`, `gitlab`, or `manual`, when the configuration is loaded, then that host is used, whatever the `origin` URL is.
- AC2: Given `host` is absent or left without a value, when the configuration is loaded, then it is a configuration error that says `host` is required and lists `github`, `gitlab`, and `manual`, whether the `origin` URL contains `github.com`, contains `gitlab`, or there is no `origin` remote.
- AC3: Given a loaded configuration, then it holds no setting that says whether the host was detected.

## Notes

- Decided 2026-12-03 by Ianick Noejovich (DEC-CONF-03, option (d)); recorded in CONF-R29, which supersedes CONF-R09.
- Replaces US-CONF-05's AC1, AC3, AC4, and AC5; US-CONF-05's AC2 (a `host` value other than the three is an error that lists them) stays live and is not repeated here.
- Accepted cost: a `kitchen.yml` with no `host` (hand-written, or an older one) no longer loads: every script that reads the configuration stops with the error until `host:` is added. The person chose the error over falling back to the manual host (where the scripts cannot see change requests and a person opens and merges them, `playbooks/deliver.md`, "Manual host") so a missing host is never silent. How many projects in use lack `host` was not checked, and neither was which tests and fixtures write a `kitchen.yml` without one; the delivery of this ticket must find them.
- The installer wrote `host:` into `kitchen.yml` only with `--host` (a default install got a commented `# host:` line), so US-CONF-18 is blocked by US-INST-29, which makes every install write the line (INST-R38). The doctor's fallback to detection (INST-R20) belongs to the installer epic and is not changed here.
- `guide/configuration.md` (the `host` row) still describes detection and is updated when this ticket is delivered.

## Open questions

- None.
