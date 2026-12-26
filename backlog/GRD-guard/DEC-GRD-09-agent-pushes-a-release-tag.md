---
id: DEC-GRD-09
type: decision
title: May the agent push a release tag
epic: EP-GRD
source_reqs: [GRD-R48]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

May the agent push a release tag, so that a release runs in the same automated flow as define and deliver?

## Context

- The guard allows a push only as `git push [-u] <remote> <branch>` for a local branch other than the default branch (GRD-R46, now superseded by GRD-R48); a tag push was refused on 2026-12-24 when the person asked the agent to push `v0.2.0`.
- `git tag` already goes through the guard. A pushed `vX.Y.Z` tag moves `latest` once TASK-INST-05 exists (INST-R47), so it changes what every install line fetches.
- `autonomy` (`merge`, `pr`, `supervised`) says whether the agent may merge; it defaults to `merge` (CONF-R06).
- Requested by the owner on 2026-12-24: "I want the tag to be able to be pushed by the agent on a release moment".

## Options

- (a) Allow it only under `autonomy: merge`: `git push <remote> vX.Y.Z`, never forced, for an annotated local tag whose commit is on `<remote>/<default>`.
  - For: no new config key, since the agent already merges on green at that level, and `pr` and `supervised` stay person-only.
  - Against: it ties publishing to merge autonomy, and because `autonomy` defaults to `merge` the rule is on by default for every project; it loosens GRD-R46's branch-only push and contradicts US-GRD-20's second criterion (a branch that does not exist locally is denied).
- (b) Allow it always, on the same conditions.
  - For: the simplest rule.
  - Against: a project under `pr` or `supervised` would let the agent publish, which contradicts what those levels mean.
- (c) Keep tags person-only; the release stops and hands over the command.
  - For: nothing is loosened.
  - Against: it breaks the hands-free release the owner asked for.

## Recommendation

(a). It beats (b) because it respects `pr` and `supervised`, and beats (c) because (c) fails the owner's goal. Strongest reason against: the coupling to merge autonomy, and that the rule is on by default.

## Decides

- Whether, and under what condition, the guard lets the agent push a release tag.

## Outcome

Decided on 2026-12-24 by Ianick Noejovich: option (a), after being told the rule is on by default because `autonomy` defaults to `merge`. Recorded in GRD-R48 (which supersedes GRD-R46), US-GRD-23 (draft; replaces US-GRD-20's first two criteria), and the decision-log entry "Releases run in the same flow as define and deliver".
