---
id: SPK-GRD-01
type: spike
title: Other addresses of branch-protection writes
epic: EP-GRD
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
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

Read on 2026-12-02 by the delivering agent, in the hosts' official documentation only (no API call was made). The documentation fetch tool cut several long pages short, so each line below says what was read in the page's own text; a route counts as read only when its line appeared there, and anything seen only in the tool's summary is marked. Pages: GitHub REST [branch protection](https://docs.github.com/en/rest/branches/branch-protection), [repository rules](https://docs.github.com/en/rest/repos/rules), [organization rules](https://docs.github.com/en/rest/orgs/rules), [Actions secrets](https://docs.github.com/en/rest/actions/secrets); GitHub GraphQL [branches](https://docs.github.com/en/graphql/reference/branches), [repos](https://docs.github.com/en/graphql/reference/repos), [orgs](https://docs.github.com/en/graphql/reference/orgs); GitHub Enterprise Server [REST getting started](https://docs.github.com/en/enterprise-server@latest/rest/overview/resources-in-the-rest-api); GitLab [protected branches API](https://docs.gitlab.com/ee/api/protected_branches.html), [group-level protected branches API](https://docs.gitlab.com/ee/api/group_protected_branches.html), [API resources](https://docs.gitlab.com/ee/api/api_resources.html), [protected branches (user docs)](https://docs.gitlab.com/ee/user/project/repository/branches/protected.html), [GraphQL mutations](https://docs.gitlab.com/ee/api/graphql/reference/mutations/), [relative URL (Omnibus)](https://docs.gitlab.com/omnibus/settings/configuration.html), [relative URL (source install)](https://docs.gitlab.com/install/relative_url/), [REST root](https://docs.gitlab.com/ee/api/rest/).

| Host | Address | Documents a write? | Page | Checked |
| --- | --- | --- | --- | --- |
| GitHub | `/repositories/{repository_id}/…` for branch protection or rulesets | not documented | branch protection, repository rules, organization rules (every route is `/repos/{owner}/{repo}/…` or `/orgs/{org}/…`; `repository_id` appears only in request bodies and as the last segment of `/orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}`) | 2026-12-02 |
| GitHub | organization rulesets: `POST /orgs/{org}/rulesets`, `PUT /orgs/{org}/rulesets/{ruleset_id}`, `DELETE /orgs/{org}/rulesets/{ruleset_id}` | yes (all three routes read in the page's text) | [organization rules](https://docs.github.com/en/rest/orgs/rules) | 2026-12-02 |
| GitHub | GraphQL mutations: `createBranchProtectionRule`, `updateBranchProtectionRule`, `deleteBranchProtectionRule`, `createRepositoryRuleset`, `deleteRepositoryRuleset` (read in the page text), `updateRepositoryRuleset` (seen only in the tool's summary of the page's later part) | yes, and the guard already denies all six (GRD-R35); no organization-level ruleset mutation is in the lists (the end of the orgs page was seen only in a summary) | GraphQL branches, repos, orgs | 2026-12-02 |
| GitHub | path-prefix install (Enterprise Server) | not documented: the base is `http(s)://HOSTNAME/api/v3`, with no sub-path | Enterprise Server REST getting started | 2026-12-02 |
| GitLab | group protected branches: `POST /groups/:id/protected_branches`, `PATCH /groups/:id/protected_branches/:name`, `DELETE /groups/:id/protected_branches/:name` | yes (read in the page's text; Premium and Ultimate, top-level groups) | [group-level protected branches API](https://docs.gitlab.com/ee/api/group_protected_branches.html) | 2026-12-02 |
| GitLab | GraphQL mutations `branchRuleCreate`, `branchRuleUpdate` (its argument `branchProtection` holds "Branch protections configured for the branch rule"), `branchRuleDelete`, and related `branchRuleApprovalProjectRuleCreate`, `branchRuleExternalStatusCheck{Create,Update,Destroy}`, `branchRuleSquashOption{Create,Update,Delete}` | yes (names read in the page's text); no mutation named `protectedBranch…` was found, but the page text was cut at `processUserBillablePromotionRequest`, so names sorting after it were not read | GraphQL mutations | 2026-12-02 |
| GitLab | project protected branches: `POST /projects/:id/protected_branches`, `PATCH` and `DELETE …/:name` | yes, and the guard already denies them (GRD-R35); not a new address | [protected branches API](https://docs.gitlab.com/ee/api/protected_branches.html) | 2026-12-02 |
| GitLab | path-prefix install (relative URL root) | install documented (beta: "GitLab can also be installed under a relative URL, for example `https://example.com/gitlab`"); how the API base changes under a prefix is not documented (the REST page says the path must start with `/api/v4` and does not mention a relative URL, so `https://host/gitlab/api/v4/…` is an inference) | relative URL pages, REST root | 2026-12-02 |

- **Beyond the five:** GitLab's `branchRuleApprovalProjectRuleCreate`, `branchRuleExternalStatusCheck*`, and `branchRuleSquashOption*` mutations (rows above) manage approval rules, status checks, and squash settings of a branch rule; they are listed so a person can decide whether they count. The GitHub branch-protection page's users-restriction routes (`…/protection/restrictions/users`, three write routes) were seen only in a tool summary; they sit under the `branches/{branch}/protection` path the guard already denies.
- **What the guard does today (read in `template/claude/hooks/guard.py`, not run):** it denies `repos/{owner}/{repo}/branches/{branch}/protection…`, `repos/{owner}/{repo}/rulesets…`, `projects/…/protected_branches…`, and the six GitHub GraphQL mutations; every address in a row marked "yes" above that is not in that list reaches the generic ask (a person approves it, or sandbox mode lets it through).
- **DECs filed:** DEC-GRD-07 (GitHub: organization rulesets) and DEC-GRD-08 (GitLab: group protected branches, branch-rule mutations, and the relative URL root). No DEC for `/repositories/{repository_id}/…` or a GitHub Enterprise Server path prefix, which are not documented.

