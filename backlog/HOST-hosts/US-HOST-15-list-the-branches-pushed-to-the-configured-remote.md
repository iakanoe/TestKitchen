---
id: US-HOST-15
type: story
title: List the branches pushed to the configured remote
epic: EP-HOST
source_reqs: [HOST-R28, HOST-R29, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-HOST-02/AC1, US-HOST-02/AC4, US-HOST-02/AC5, US-HOST-02/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want the branches pushed to my configured remote to claim their tickets, so that `deliver next` does not hand the same ticket to two agents.

## Acceptance criteria

- AC1: Given the GitHub host, when the open branches are listed, then the result is the head branches that `gh pr list --state open --json headRefName --limit 1000` returns, plus every branch pushed to the configured remote (CONF-R30).
- AC2: Given the manual host, when the open branches are listed, then the result is the branches pushed to the configured remote, and no host CLI is called.
- AC3: Given a repository with no remote of the configured name, when the pushed branches are listed, then the result is empty.
- AC4: Given a configured remote that cannot be listed, when the pushed branches are listed, then a HostError is raised instead of returning a guess.
- AC5: Given `remote: upstream` and branches on both `origin` and `upstream`, when the pushed branches are listed, then only the branches of `upstream` are returned.

## Notes

- Implements DEC-CONF-04, option (b). The pushed branches come from `git ls-remote --heads <remote>` (HOST-R29).
- Replaces US-HOST-02/AC1, AC4, AC5, and AC6, which name `origin`. They are crossed out when this story is delivered. US-HOST-02/AC2 and AC3 (the GitLab and the other list rules) do not name a remote and stay live.
- With no `remote` key the remote is `origin` and AC1 to AC4 behave as the replaced criteria did.

## Open questions

- None. The listing is fixed by HOST-R28 and HOST-R29.
