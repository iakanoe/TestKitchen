---
id: US-HOST-15
type: story
title: List the branches pushed to the configured remote
epic: EP-HOST
source_reqs: [HOST-R28, HOST-R29, HOST-R04, HOST-R05, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-HOST-02/AC1, US-HOST-02/AC2, US-HOST-02/AC4, US-HOST-02/AC5, US-HOST-02/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want the branches pushed to my configured remote to claim their tickets, so that `deliver next` does not hand the same ticket to two agents.

## Acceptance criteria

- AC1: Given the GitHub host, when the open branches are listed, then the result is the head branches that `gh pr list --state open --json headRefName --limit 1000` returns, plus every branch pushed to the configured remote (CONF-R30).
- AC2: Given the GitLab host, when the open branches are listed, then `glab mr list --output json --per-page 100 --page <n>` is read from page 1 until a page holds fewer than 100 entries (subject to the page limit of US-HOST-02/AC3), and the result is every source branch on those pages plus every branch pushed to the configured remote.
- AC3: Given the manual host, when the open branches are listed, then the result is the branches pushed to the configured remote, and no host CLI is called.
- AC4: Given a repository with no remote of the configured name (`origin` present or not), when the pushed branches are listed, then the result is empty.
- AC5: Given a configured remote that cannot be listed, when the pushed branches are listed, then a HostError is raised instead of returning a guess.
- AC6: Given branches on both `origin` and `upstream`, when the pushed branches are listed, then with `remote: upstream` only the branches of `upstream` are returned, and with no `remote` key only the branches of `origin` are returned.

## Notes

- Implements DEC-CONF-04, option (b). The pushed branches come from `git ls-remote --heads <remote>` (HOST-R29). HOST-R04 and HOST-R05 are cited because AC1 and AC2 restate their lists, the `gh` and `glab` commands, and the rule that the pushed branches are added; HOST-R05 is still `(observed in code)`, held for SPK-HOST-01.
- Replaces US-HOST-02/AC1, AC2, AC4, AC5, and AC6, which name `origin`. They are crossed out when this story is delivered. AC2 here restates the GitLab paging that US-HOST-02/AC2 defined, since that criterion is a compound one. US-HOST-02/AC3 (the page limit) does not name a remote and stays live.
- With no `remote` key the remote is `origin` and AC1 to AC5 behave as the replaced criteria did; AC6 proves the default and the setting in one case.
- A host built with no loaded configuration (`cfg=None` in `hosts.py`) uses `origin`, the default of CONF-R30.
- What a delivery updates: `guide/hosts.md` (it says the open branches are the branches pushed to `origin`), the `hosts.py` docstrings and error text that name `origin`, and `CHANGELOG.md`.

## Open questions

- None. The listing is fixed by HOST-R28 and HOST-R29.
