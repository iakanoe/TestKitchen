---
id: US-INST-31
type: story
title: Doctor checks that the default branch is protected
epic: EP-INST
source_reqs: [INST-R45]
blocked_by: [SPK-INST-01]
owner: TBD
assignee_type: either
status: draft
---

As a maintainer of a project using Test Kitchen, I want `doctor` to tell me whether my default branch requires a change request and the `check` job, so that a merge made outside the workflow cannot skip the checks without my knowing.

## Acceptance criteria

- AC1: Given host `github` or `gitlab` and a default branch that requires a change request and the `check` job before merging, when `doctor` runs, then it prints a `PASS` line for the protection check.
- AC2: Given host `github` or `gitlab` and a default branch that does not require one of the two, when `doctor` runs, then it prints a `WARN` line saying which is missing and that protection depends on the host and plan.
- AC3: Given host `github` or `gitlab` and the host's CLI missing or not signed in, or the rules not readable with the person's access, or the default branch not found, when `doctor` runs, then it prints a `SKIP` line saying why, and no `WARN`.
- AC4: Given host `manual`, when `doctor` runs, then it skips the protection check.
- AC5: Given any outcome above, when `doctor` runs, then this check alone never makes `doctor` exit 1, and it writes nothing to the project or the host.

## Notes

- Decided 2026-12-14 by Ianick Noejovich: results are `PASS`, `WARN`, `SKIP` and never `FAIL` (a signed-out CLI is already only a warning, and protection depends on host and plan); "protected" means a change request and the `check` job (the two rules `guide/hosts.md` names). The job is named `check` by HOST-R18 and HOST-R21.
- What each host's read returns, and the access it needs, is not verified (candidate, not decided): SPK-INST-01.

## Open questions

- Which read answers "change request required" and "`check` required" on each host, and how an unreadable answer differs from an unprotected branch: SPK-INST-01 (blocks this story).
