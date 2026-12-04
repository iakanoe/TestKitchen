---
id: DEC-CONF-04
type: decision
title: Name of the git remote
epic: EP-CONF
source_reqs: [CONF-R04]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

Should the name of the git remote be a `kitchen.yml` setting? Today every script, the merge guard, the installer, and the host adapters use a remote named `origin`, and a project whose remote has another name cannot use the workflow without renaming it.

## Context

- Raised 2026-12-04 by the person during the HOST sweep (HOST-R03: pushed branches come from `git ls-remote --heads origin`), as a hypothetical ("in the case that it isn't origin for some reason"); no project that needs it was named.
- Where `origin` is assumed (lines that mention it, counted 2026-12-04): `guard.py` 23, `deliver.py` 22, `init.py` 9, `kitchen_lib.py` 9, `backlog_check.py` 8, `hosts.py` 7; the CI templates none. Requirements that name it include GRD-R05, GRD-R06, GRD-R07, HOST-R03, CONF-R10, INST-R25, and INST-R31; DLV was not searched.
- The guard allows a push only as `git push [-u] origin <branch>` and `git fetch` and `git pull` only from `origin` by branch name (GRD-R05, GRD-R06).
- `kitchen.yml` is a protected path: the guard asks a person before an edit to it (GRD-R19).
- No existing DEC or decision-log entry covers it (searched 2026-12-04).

## Options

None recorded. Proposals:

- (a) Keep `origin` fixed.
  - For: one rule everywhere; the guard's allowlist stays as it is; renaming a remote is one git command (`git remote rename <name> origin`).
  - Against: a project that cannot or will not rename its remote cannot use the workflow; conflicts with nothing recorded.
- (b) Add an optional `remote` key to `kitchen.yml`, default `origin`, read by every script, the guard, the installer, and the host adapters.
  - For: any remote name works, and the default leaves every existing project unchanged.
  - Against: it touches about 78 lines in six files and at least the requirements named above; the guard's push, fetch, and pull rule becomes "the configured remote", so GRD-R05 to R07 are superseded and their done, adopted stories replaced; CONF-R04's list of known keys, CONF-R06's defaults, and CONF-R07's validation change; new stories and tests for each script.
- (c) Defer.
  - For: nothing is blocked, and no project that needs it is known.
  - Against: the question stays open; until decided, `origin` is the only remote name (as in (a)).

## Recommendation

Proposal, not decided: (a), unless a real project needs another name. The idea was raised as a possibility, (b) is a change across the guard, the delivery scripts, the installer, and the adapters, and (a) has a one-command workaround. If a project does need it, (b) is the right design: its default keeps every other project unchanged. (c) is (a) with the question left open.

## Decides

- Whether a `/define change` is opened to add a `remote` setting; no ticket is blocked either way.

## Outcome

- Date: 2026-12-04.
- Answer: Option (b): an optional `remote` key in `kitchen.yml`, default `origin`, read by the scripts, the guard, and `doctor`. The person chose it over the recommended (a) and accepted its cost: the guard's push, fetch, and pull rules, the delivery scripts, and the host adapters change, and the done, adopted stories behind the superseded requirements are replaced by new stories. The installer keeps detecting the host from `origin` at install (INST-R38 is unchanged); `--host` covers a project whose remote has another name.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R30 to R33 (CONF-R31 supersedes CONF-R04, CONF-R33 supersedes CONF-R10); GRD-R38 to R42 (GRD-R40 to R42 supersede GRD-R05 to R07); HOST-R28 and R29 (supersede HOST-R02 and R03); DEF-R55 (supersedes DEF-R22); DLV-R72 to R74 (supersede DLV-R21, R23, R26); INST-R40 and R41 (supersede INST-R25 and R31); decision log, "The git remote name is a kitchen.yml setting".
- Stories that build it, written 2026-12-04 as `draft` after the person's yes (each lists the criteria it replaces under `replaces:`): US-CONF-19, US-CONF-20, US-GRD-20, US-HOST-15, US-DLV-46, US-DEF-36, US-INST-30. No code or test is written yet.
