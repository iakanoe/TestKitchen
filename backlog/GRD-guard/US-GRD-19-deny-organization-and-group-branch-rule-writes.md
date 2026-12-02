---
id: US-GRD-19
type: story
title: Deny organization and group branch-rule writes
epic: EP-GRD
source_reqs: [GRD-R37]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-02
---

As a project owner, I want host API calls that change organization-level or group-level branch rules refused, so that sandbox mode cannot weaken protection that reaches many repositories at once.

## Acceptance criteria

- AC1: Given a `gh api` call that may write to `orgs/{org}/rulesets` or a path under it (such as `…/rulesets/42`), when the guard checks it, then it is denied.
- AC2: Given a `glab api` call that may write to `groups/:id/protected_branches` or a path under it (such as `…/protected_branches/main`), when the guard checks it, then it is denied.
- AC3: Given any call of AC1 or AC2 with `KITCHEN_GUARD_SANDBOX=1`, when the guard checks it, then it is still denied.
- AC4: Given any address of AC1 or AC2 written in another spelling, when the guard checks it, then it is denied: with a leading `/`; as a full URL on the API host (`https://api.github.com/…`, `https://gitlab.com/api/v4/…`, or a self-hosted `https://<host>/api/v4/…`); with a query string; with a trailing `/`; with a URL-encoded segment (the GitHub org name, or the GitLab group path or branch name); and on GitLab with a numeric group id, or a URL-encoded group path such as `a%2Fb`, in place of `:id`.
- AC5: Given a GET call to either address, in any spelling of AC4, when the guard checks it, then it is allowed.
- AC6: Given a `glab api graphql` branch-rule mutation, or a call that may write to an address under a GitLab relative URL root (`https://<host>/gitlab/api/v4/groups/12/protected_branches`), when the guard checks it, then it asks as before (DEC-GRD-08).

## Notes

- Implements DEC-GRD-07 option (a) and DEC-GRD-08 option (b), decided 2026-12-02 by Ianick Noejovich. It widens the deny list of US-GRD-15 (GRD-R35), which stays as the record of the earlier behavior.
- "May write" is US-GRD-06/AC4's reading: a method other than GET in any form, fields or a form, `--input`, or graphql.
- Endpoints, from SPK-GRD-01 (documentation read on 2026-12-02): https://docs.github.com/en/rest/orgs/rules (`POST /orgs/{org}/rulesets`, `PUT` and `DELETE …/{ruleset_id}`); https://docs.gitlab.com/ee/api/group_protected_branches.html (`POST /groups/:id/protected_branches`, `PATCH` and `DELETE …/:name`).
- The spellings in AC4 are carried over from US-GRD-15/AC6; they are not new scope.
- Building this must update the guard's module docstring and the comment near `PROTECTION_PATHS`, which say organization rulesets and GitLab groups are "not matched here".

## Open questions

- None.
