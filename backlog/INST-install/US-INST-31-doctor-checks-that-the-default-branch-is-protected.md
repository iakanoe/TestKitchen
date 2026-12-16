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

- AC1: Given `kitchen.yml`'s `host` is `github` or `gitlab` and the default branch requires a change request and the `check` job before merging, when `doctor` runs, then it prints exactly one `PASS` line for the protection check.
- AC2: Given `kitchen.yml`'s `host` is `github` or `gitlab` and the default branch lacks the change-request rule, the `check` rule, or both, when `doctor` runs, then it prints exactly one `WARN` line for the protection check, naming each missing rule as "change request" or "`check`" and saying that protection depends on the host and plan.
- AC3: Given `kitchen.yml`'s `host` is `github` or `gitlab` and the host's CLI is missing or not signed in, or the rules are not readable with the person's access, or the default branch is not found, or the host's answer is an error or not understood (a call that hangs or times out, with the bound chosen at delivery and recorded in the decision log, or a CLI that cannot choose a repository, included), when `doctor` runs, then it prints exactly one `SKIP` line for the protection check saying why, and no `WARN` for this check (the CLI warnings of US-INST-20/AC4 stay).
- AC4: Given host `manual`, or a `host` in `kitchen.yml` that is missing, empty, or not one of `github`, `gitlab`, and `manual`, or no readable `kitchen.yml`, when `doctor` runs, then it prints exactly one `SKIP` line for the protection check saying the host is manual or unusable.
- AC5: (removed 2026-12-15, split into AC6 and AC7)
- AC6: Given any outcome above, when `doctor` runs, then this check prints no `FAIL` line (the exit code follows US-INST-17/AC2).
- AC7: Given any outcome above, when `doctor` runs, then every call this check makes to the host is a read: a `gh api` or `glab api` call that is not a write (GET, no field or input flag), or a CLI subcommand that only reads (SPK-INST-01 names the ones it needs); the `auth status` call stays US-INST-20/AC4's, and that `doctor` writes no file is US-INST-17/AC1.

## Notes

- Decided 2026-12-14 by Ianick Noejovich: results are `PASS`, `WARN`, `SKIP` and never `FAIL` (a signed-out CLI is already only a warning, and protection depends on host and plan); "protected" means a change request and the `check` job (INST-R45; `guide/hosts.md` says "require the `check` job, forbid direct pushes to the default branch"). The job is named `check` by HOST-R18 and HOST-R21.
- What each host's read returns, and the access it needs, is not verified (candidate, not decided): SPK-INST-01.
- The host is `kitchen.yml`'s `host`, as in US-INST-30/AC1. A `host` that is missing or invalid already fails `doctor` (INST-R39, INST-R44); this check then prints its `SKIP` line as well (AC4), decided 2026-12-15 by Ianick Noejovich. A `kitchen.yml` that cannot be read counts as an unusable host (AC4, decided 2026-12-16 by Ianick Noejovich): `doctor` already fails it (INST-R44), and delivery makes sure this check still prints its line and does not raise. Delivery changes only the protection check, not how `doctor` chooses the host (US-INST-30).
- When SPK-INST-01 is delivered, the DECs it files go into this story's open questions, its findings may change AC1 to AC3, and the story is refined again.
- The protection line carries a fixed label, chosen at delivery and recorded in the decision log, so a test can tell it from the CLI lines of US-INST-20/AC4.

## Open questions

- Which read answers "change request required" and "`check` required" on each host, and how an unreadable answer differs from an unprotected branch, and what AC2 or AC3 reports when the plan offers no protection: SPK-INST-01 (blocks this story).
- What AC1 and AC2 report on a host whose read cannot tell that the job named `check` is required (GitLab's "pipelines must succeed" names no job): SPK-INST-01 (blocks this story; it files a DEC if no read answers).
- Whether "default branch" means the default branch of the configured `remote` (CONF-R30), and which repository `gh` and `glab` read when it is not `origin`: SPK-INST-01 (blocks this story). CONF-R34 says `doctor` reads no git remote (INST-R42 says so only for choosing the host); if the answer is that they must, a requirement conflicts and a DEC decides.
- Whether a rule that administrators or bypass actors can skip still counts as "required" for `PASS`: SPK-INST-01 (blocks this story; it reports whether a read shows a bypass), then a DEC.
- How AC2 and AC3 treat an answer built from several reads of which only some succeed (candidate, not decided: `WARN` only when every read needed to rule a rule out succeeded, otherwise `SKIP`): SPK-INST-01 (blocks this story; it reports which reads combine).
