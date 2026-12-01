---
id: SPK-GRD-01
type: spike
title: Other addresses of branch-protection writes
epic: EP-GRD
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

## Goal

Find out which other addresses of the writes GRD-R35 denies (branch protection and repository rulesets on GitHub, protected branches on GitLab) exist in the hosts' APIs, so a person can decide whether the guard should deny them too. The spike ends when "Done when" is met.

## Context

- GRD-R35 and US-GRD-15 deny the addresses they list, in the spellings US-GRD-15/AC6 lists. Organization rulesets (`orgs/{org}/rulesets`) and GitLab group protected branches are recorded there as not decided; this spike covers them (decided 2026-12-01 by Ianick Noejovich: in scope, since they are the same family of addresses and no other ticket asks about them).
- Found while delivering US-GRD-15, not verified against the hosts' documentation (candidate, not decided):
  - GitHub documents some `/repositories/{repository_id}/…` routes for the same resources as `/repos/{owner}/{repo}/…`; whether branch protection and rulesets answer on them is not known. The guard asks, not denies, a written call there (a person approves it, or sandbox mode lets it through).
  - GitLab GraphQL may have protected-branch mutations; GRD-R35 lists GraphQL mutations for GitHub only.
  - A host installed under a path prefix (a GitLab relative URL root, a GitHub Enterprise sub-path) gives addresses such as `https://example.com/gitlab/api/v4/projects/1/protected_branches`; the guard strips only a leading `api/v3/` or `api/v4/`, so a written call to one asks.
- The proof is documentation only (decided 2026-12-01 by Ianick Noejovich), with no live calls: probing branch-protection routes on a real repository is risky.

## Done when

- Findings say, for each of the five candidates (the three above, organization rulesets, and GitLab group protected branches), whether the host's documentation lists a write at that address, with the documentation page and the date checked. "Not documented" is a valid result and is not read as "does not exist".
- For the path-prefix candidate, Findings say only whether the hosts document an install under a path prefix and which addresses that gives; how the guard matches them is known from the code.
- An address found beyond the five is recorded in Findings and handled like the rest.
- For each address that exists, a draft DEC on whether the guard denies it is filed, one per host (GitHub, GitLab), each able to hold several addresses, with its options only from what `docs/` records.

## Findings

