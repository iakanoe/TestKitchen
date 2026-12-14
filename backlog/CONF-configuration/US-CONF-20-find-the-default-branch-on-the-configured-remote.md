---
id: US-CONF-20
type: story
title: Find the default branch on the configured remote
epic: EP-CONF
source_reqs: [CONF-R33, CONF-R34]
blocked_by: [US-CONF-19, US-DEF-37]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
replaces: [US-CONF-06/AC1, US-CONF-06/AC2, US-CONF-06/AC3, US-CONF-06/AC4]
---

As a project maintainer whose git remote is not named `origin`, I want the default branch looked up on the configured remote, so that the gates and the guard measure against the right branch.

## Acceptance criteria

- AC1: Given `<remote>/HEAD` points to a branch, when the default branch is looked up, then it is that branch. `<remote>` is the configured remote (CONF-R30).
- AC2: Given no `<remote>/HEAD` and a `main` branch that exists as a remote-tracking branch of the configured remote or as a local branch, when the default branch is looked up, then it is `main`.
- AC3: Given no `<remote>/HEAD`, no `main`, and a `master` branch that exists as a remote-tracking branch of the configured remote or as a local branch, when the default branch is looked up, then it is `master`.
- AC4: Given no `<remote>/HEAD`, no `main`, and no `master`, when the default branch is looked up, then it is `main`.
- AC5: Given `remote: upstream`, `origin/HEAD` pointing to `trunk`, no `upstream/HEAD`, and no `main` or `master` branch, when the default branch is looked up, then it is `main`.
- AC6: Given `remote: upstream`, a `master` branch that exists only on `origin` (no `upstream/master`, no local `master`), and no `main`, when the default branch is looked up, then it is `main`.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and AC1 to AC4 behave as US-CONF-06's did. The tests for AC1 to AC4 run both with `remote` unset and with `remote: upstream`, which proves the default (US-CONF-19/AC1) and the setting.
- The lookup reads the local remote-tracking branches (`refs/remotes/<remote>/…`) and local branches, with no network call. A `main` that exists only on `origin` cannot be told from the fallback (`main`), so AC6 uses `master`.
- The lookup runs with a loaded configuration. A repository with no `kitchen.yml` uses `origin`, the default of CONF-R30.
- Replaces the first four criteria of US-CONF-06 (listed in `replaces:`), which name `origin` as the fixed remote. They are crossed out when this story is delivered, as `backlog/README.md` says.
- CONF-R10 (superseded by CONF-R33) said `origin/HEAD`.
- What a delivery updates: `guide/configuration.md` (it states the order as `origin/HEAD`, else `main`, else `master`), `CHANGELOG.md`, and the lookup's docstring in the loader.

## Open questions

- None. The lookup is fixed by CONF-R33.
