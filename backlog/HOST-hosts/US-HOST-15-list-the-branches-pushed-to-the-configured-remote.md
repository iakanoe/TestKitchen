---
id: US-HOST-15
type: story
title: List the branches pushed to the configured remote
epic: EP-HOST
source_reqs: [HOST-R28, HOST-R29, HOST-R04, HOST-R05, CONF-R34]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
replaces: [US-HOST-02/AC1, US-HOST-02/AC2, US-HOST-02/AC4, US-HOST-02/AC5, US-HOST-02/AC6]
---

As a project maintainer whose git remote is not named `origin`, I want the branches pushed to my configured remote to claim their tickets, so that `deliver next` does not hand the same ticket to two agents.

## Acceptance criteria

- AC1: Given the GitHub host, when the open branches are listed, then the result is the head branches that `gh pr list --state open --json headRefName --limit 1000` returns, plus every branch pushed to the configured remote (CONF-R30).
- AC2: Given the GitLab host, when the open branches are listed, then `glab mr list --output json --per-page 100 --page <n>` is read from page 1 until a page holds fewer than 100 entries (subject to the page limit of US-HOST-02/AC3), and the result is every source branch on those pages plus every branch pushed to the configured remote.
- AC3: Given the manual host, when the open branches are listed, then the result is the branches pushed to the configured remote, and no host CLI is called.
- AC4: Given a repository with no remote of the configured name (`origin` present or not), when the pushed branches are listed, then the result is empty.
- AC5: Given a configured remote that cannot be listed, when the open branches are listed on any host, or the pushed branches alone, then a HostError is raised instead of returning a guess.
- AC6: Given branches on both `origin` and `upstream`, when the pushed branches are listed, then with `remote: upstream` only the branches of `upstream` are returned, and with no `remote` key only the branches of `origin` are returned. A host built with no loaded configuration lists `origin`, as with no `remote` key.

## Notes

- Implements DEC-CONF-04, option (b). The pushed branches come from `git ls-remote --heads <remote>` (HOST-R29). HOST-R04 and HOST-R05 are cited because AC1 and AC2 restate their lists, the `gh` and `glab` commands, and the rule that the pushed branches are added; HOST-R05 is still `(observed in code)`, held for SPK-HOST-01.
- Replaces five criteria of US-HOST-02 (listed in `replaces:`: its first, second, fourth, fifth, and sixth), which name `origin`. They are crossed out when this story is delivered. AC2 here restates the GitLab paging of US-HOST-02's second criterion, which was a compound one. US-HOST-02/AC3 (the page limit) names no remote and stays live. Beyond the page limit, the extra requests and merge requests are dropped silently as before, and their branches still count when they live on the configured remote.
- With no `remote` key the remote is `origin` and AC1 to AC5 behave as the replaced criteria did. AC6 holds two cases, the setting and the default, and its test covers both.
- A host built with no loaded configuration (`cfg=None` in `hosts.py`) reads the same default as a configuration with no `remote` key, so AC6's second sentence covers it; it must not raise on the missing configuration.
- A `git remote` call that fails (for example, outside a git repository) gives the empty set, as before; HOST-R29 does not require an error for it.
- What a delivery updates: `guide/hosts.md` line 38 (it says the open branches are the branches pushed to `origin`), the `hosts.py` docstrings and error text that name `origin`, and `CHANGELOG.md`. Line 42 of that page (the gate's "behind `origin/<default>`") belongs to US-DLV-46.

## Open questions

- None. The listing is fixed by HOST-R28 and HOST-R29.
