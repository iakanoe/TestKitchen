---
id: SPK-GRD-01
type: spike
title: Other addresses of branch-protection writes
epic: EP-GRD
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out which other addresses of the writes GRD-R35 denies (branch protection and repository rulesets on GitHub, protected branches on GitLab) exist in the hosts' APIs, so a person can decide whether the guard should deny them too.

## Context

- GRD-R35 and US-GRD-15 deny the addresses they list, in the spellings US-GRD-15/AC6 lists. Organization rulesets (`orgs/{org}/rulesets`) and GitLab group protected branches are recorded there as not decided.
- Found while delivering US-GRD-15, not verified against the hosts' documentation (candidate, not decided):
  - GitHub documents some `/repositories/{repository_id}/…` routes for the same resources as `/repos/{owner}/{repo}/…`; whether branch protection and rulesets answer on them is not known. The guard asks, not denies, a written call there (a person approves it, or sandbox mode lets it through).
  - GitLab GraphQL may have protected-branch mutations; GRD-R35 lists GraphQL mutations for GitHub only.
  - A host installed under a path prefix (a GitLab relative URL root, a GitHub Enterprise sub-path) gives addresses such as `https://example.com/gitlab/api/v4/projects/1/protected_branches`; the guard strips only a leading `api/v3/` or `api/v4/`, so a written call to one asks.

## Done when

- Findings say, for each candidate above, whether the host answers there (with the documentation page and the date checked).
- For each that exists, a DEC (draft) on whether the guard denies it is filed, with its options only from what `docs/` records.

## Findings

