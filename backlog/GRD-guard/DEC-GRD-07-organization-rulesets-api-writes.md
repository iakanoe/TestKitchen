---
id: DEC-GRD-07
type: decision
title: Organization rulesets API writes
epic: EP-GRD
source_reqs: [GRD-R35]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

GRD-R35 denies a `gh api` write to `repos/{owner}/{repo}/rulesets` and to branch protection. GitHub also documents organization rulesets, which can set branch rules for many repositories at once. Should the guard deny a `gh api` write to `orgs/{org}/rulesets` (or a path under it) too, instead of asking?

## Context

- Found by SPK-GRD-01 (documentation read on 2026-12-02): GitHub documents `POST /orgs/{org}/rulesets`, `PUT /orgs/{org}/rulesets/{ruleset_id}`, and `DELETE /orgs/{org}/rulesets/{ruleset_id}` (https://docs.github.com/en/rest/orgs/rules).
- Today (read in `template/claude/hooks/guard.py`, not run): the guard's deny pattern for rulesets is `repos/{owner}/{repo}/rulesets`, so a write to `orgs/{org}/rulesets` reaches the generic ask: a person approves it, or sandbox mode (`KITCHEN_GUARD_SANDBOX=1`) lets it through unasked.
- GRD-R35 denies the writes it lists, sandbox mode included, instead of asking. EP-GRD's boundaries say the guard is not a sandbox and host branch protection is what holds.
- GitHub's GraphQL mutations for organization-level rulesets were not found in the lists (SPK-GRD-01 Findings), so only the REST address is in question.

## Options

None recorded. Proposals:

- (a) Deny a `gh api` write to `orgs/{org}/rulesets` and any path under it, sandbox mode included, as GRD-R35 does for repository rulesets.
  - For: the same resource family; an organization ruleset reaches more repositories than a repository one.
  - Against: one more pattern in the guard, and a new requirement and story; an organization owner who changes rulesets through an agent can no longer do it in sandbox mode.
- (b) Keep asking.
  - For: nothing changes; a person still approves the call.
  - Against: in sandbox mode (unattended runs) the write goes through unasked.
- (c) Defer.
  - For: nothing waits on it.
  - Against: the gap stays open, and the DEC stays on the gaps list.

## Recommendation

Proposal: (a). It closes the one documented write address next to the two GRD-R35 already denies, as GRD-R35 does for the two it lists. A person decides.

## Decides

A change to the guard would be a new requirement (GRD-R35 widened) and a new story in this epic; nothing on (b).

## Outcome

- Date: 2026-12-02.
- Answer: Option (a): Deny a `gh api` write to `orgs/{org}/rulesets` and any path under it, sandbox mode included.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R37; US-GRD-19; decision log, "2026-12-02 — DEC-GRD-07 and DEC-GRD-08 are decided".
