---
id: SPK-GRD-01
type: spike
title: Other addresses of branch-protection writes
epic: EP-GRD
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-01
---

## Goal

Find out which other addresses of the writes GRD-R35 denies (branch protection and repository rulesets on GitHub, protected branches on GitLab) the hosts' documentation lists, so a person can decide whether the guard should deny them too. The spike ends when "Done when" is met.

## Context

- GRD-R35 and US-GRD-15 deny the addresses they list, in the spellings US-GRD-15/AC6 lists. Organization rulesets (`orgs/{org}/rulesets`) and GitLab group protected branches are recorded there as not decided; this spike covers them (decided 2026-12-01 by Ianick Noejovich: in scope, since they are the same family of addresses and no other ticket asks about them).
- Found while delivering US-GRD-15, not verified against the hosts' documentation (candidate, not decided):
  - GitHub documents some `/repositories/{repository_id}/…` routes for the same resources as `/repos/{owner}/{repo}/…`; whether branch protection and rulesets answer on them is not known. The guard asks, not denies, a written call there (a person approves it, or sandbox mode lets it through).
  - GitLab GraphQL may have protected-branch mutations; GRD-R35 lists GraphQL mutations for GitHub only.
  - A host installed under a path prefix (a GitLab relative URL root, a GitHub Enterprise sub-path) gives addresses such as `https://example.com/gitlab/api/v4/projects/1/protected_branches`; the guard strips only a leading `api/v3/` or `api/v4/`, so a written call to one asks.
- The proof is documentation only (decided 2026-12-01 by Ianick Noejovich), with no live calls: probing branch-protection routes on a real repository is risky.
- `docs/` records GRD-R35's denial and the guard's current ask for the addresses it does not list; a DEC's options come from those, and the agent's own proposals follow "None recorded. Proposals:" as `playbooks/deliver.md` ("Spikes") says.

## Done when

- Findings have one line per host and address: the host, the address, whether the host's documentation lists a write there (yes; no, meaning the page lists it as read-only; or not documented), the documentation page's URL, and the date checked. The candidates are the five: the `/repositories/{repository_id}/…` routes, GitLab GraphQL mutations, organization rulesets, GitLab group protected branches, and the path-prefix install. "Not documented" is a valid result and is not read as "does not exist".
- A write in the family GRD-R35 denies is a REST route or GraphQL mutation that creates, changes, or removes a protected branch, a branch protection, or a ruleset, or their access levels or rules; a mutation that does only reading, or that is about something else, is not recorded.
- The documentation scanned is the GitHub REST pages for branch protection, repository rules, and organization rules, the GitHub GraphQL mutation list, the GitLab pages for protected branches (project and group), and the GitLab GraphQL mutation list; other sections are not required, except for the path-prefix candidate (next bullet).
- For the path-prefix candidate, the pages that document the base path are also read (the GitLab relative URL root, and the GitHub Enterprise Server API base path), and Findings say whether the hosts document an install under a path prefix and which addresses that gives; if documented, those addresses count as one more address of their host (how the guard matches them is known from the code).
- An address found beyond the five is recorded in Findings, and handled like the rest if its documentation lists a write.
- For each address whose documentation lists a write, a draft DEC on whether the guard denies it is filed, one per host (GitHub, GitLab), each able to hold several addresses, with its options in the form `backlog/README.md` sets (`- (x)` with `For:` and `Against:`). An address that is not documented gets no DEC.

## Findings

