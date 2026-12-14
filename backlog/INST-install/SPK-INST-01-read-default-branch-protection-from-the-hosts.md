---
id: SPK-INST-01
type: spike
title: Read default-branch protection from the hosts
epic: EP-INST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out which read on GitHub and on GitLab tells `doctor` whether the default branch requires a change request and the `check` job before merging, and what access it needs, so US-INST-31 can report `PASS`, `WARN`, or `SKIP` truthfully. The spike ends when "Done when" is met.

## Context

- INST-R45 and US-INST-31 decide the outcomes. What the hosts answer is not verified (candidate, not decided).
- Proposal, not decided: documentation only, no live calls, as SPK-GRD-01 did.
- Candidates to read about, none verified: GitHub classic branch protection, repository rulesets, and the effective rules of a branch; GitLab protected branches and the project settings for merge requests and pipelines.

## Done when

- Findings have one line per host and per kind of rule (GitHub: classic protection, rulesets; GitLab: protected branches, project merge settings): the read (address or CLI command), whether it answers "a change request is required" and "the `check` job is required" (yes; no; not documented), the access it needs (read, write, admin, or not documented), the page URL, and the date checked. "Not documented" is a valid result and is not read as "does not exist".
- Findings say what a read returns when the rule exists but the person lacks access (an error, an empty answer, or "not found"), so `doctor` can tell an unprotected branch from one it cannot read.
- Findings say how `doctor` finds the default branch with `gh` and `glab`.
- For a host with no read that answers one of the two rules, a draft DEC is filed on what `doctor` reports there, with options in the form `backlog/README.md` sets.

## Findings

(Empty until the spike runs.)
