---
id: DEC-GRD-08
type: decision
title: GitLab group protected branches and branch rules
epic: EP-GRD
source_reqs: [GRD-R35]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

GRD-R35 denies a `glab api` write to `projects/:id/protected_branches`. GitLab also documents group-level protected branches and GraphQL branch rules. Should the guard deny those writes too, instead of asking?

## Context

- Found by SPK-GRD-01 (documentation read on 2026-12-02):
  - `POST /groups/:id/protected_branches`, `PATCH /groups/:id/protected_branches/:name`, and `DELETE /groups/:id/protected_branches/:name` are documented (https://docs.gitlab.com/ee/api/group_protected_branches.html; Premium and Ultimate, top-level groups). The settings apply to all projects in the group.
  - GraphQL mutations `branchRuleCreate`, `branchRuleUpdate` (its argument `branchProtection` holds the branch protections), and `branchRuleDelete` are documented (https://docs.gitlab.com/ee/api/graphql/reference/mutations/), with related `branchRuleApprovalProjectRuleCreate`, `branchRuleExternalStatusCheck*`, and `branchRuleSquashOption*` mutations. The page text was cut before the end of the alphabetical list, so a `protectedBranch…` mutation after `processUserBillablePromotionRequest` was not ruled out.
  - GitLab can be installed under a relative URL root (documented as beta, for example `https://example.com/gitlab`); how the API base then looks is not documented (an inference is `https://host/gitlab/api/v4/…`).
- Today (read in `template/claude/hooks/guard.py`, not run): the deny pattern for GitLab is `projects/.+/protected_branches`; a `glab api` write to `groups/:id/protected_branches`, a `glab api graphql` branch-rule mutation, or an address under a relative URL root reaches the generic ask: a person approves it, or sandbox mode lets it through unasked. GRD-R35 lists GraphQL mutations for GitHub only.
- GRD-R35 denies the writes it lists, sandbox mode included, instead of asking. EP-GRD's boundaries say the guard is not a sandbox and host branch protection is what holds.

## Options

None recorded. Proposals:

- (a) Deny the documented writes: `glab api` to `groups/:id/protected_branches` or a path under it, and `glab api graphql` with `branchRuleCreate`, `branchRuleUpdate`, or `branchRuleDelete`; the relative URL root addresses stay an ask.
  - For: closes every write the documentation lists next to the one GRD-R35 already denies, as GRD-R35 does.
  - Against: two more patterns and a mutation list to maintain (the list can change with GitLab); a new requirement and story; the three mutations stand for a wider set (approval rules, status checks, squash options).
- (b) Deny only the group-level REST route.
  - For: a plain address like the ones GRD-R35 already denies, with no mutation list.
  - Against: the GraphQL branch-rule mutations stay an ask, so GitLab is denied for REST and asked for GraphQL while GitHub is denied for both.
- (c) Keep asking.
  - For: nothing changes; a person still approves the call.
  - Against: in sandbox mode (unattended runs) these writes go through unasked.
- (d) Defer.
  - For: nothing waits on it.
  - Against: the gap stays open, and the DEC stays on the gaps list.

## Recommendation

Proposal: (b). The group route is a plain address documented in full, like the ones GRD-R35 denies; the GraphQL mutations are a list that grows and whose reach is wider than protection, so asking is the safer default there. A person decides.

## Decides

A change to the guard would be a new requirement (GRD-R35 widened) and a new story in this epic; nothing on (c).

## Outcome

- Date: 2026-12-02.
- Answer: Option (b): Deny only the group-level REST route (`glab api` to `groups/:id/protected_branches` or a path under it); GraphQL branch-rule mutations and relative-URL-root addresses stay an ask.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R37; US-GRD-19; decision log, "2026-12-02 — DEC-GRD-07 and DEC-GRD-08 are decided".
