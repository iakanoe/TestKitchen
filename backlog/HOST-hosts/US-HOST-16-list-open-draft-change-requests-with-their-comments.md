---
id: US-HOST-16
type: story
title: List open draft change requests with their comments
epic: EP-HOST
source_reqs: [HOST-R30]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a maintainer reading `deliver.py status` after a hands-free run, I want each host adapter to list its open draft change requests with their comments, so that the delivery scripts can show why a ticket waits.

## Acceptance criteria

- AC1: Given the GitHub host, when the open drafts are listed, then each one is its number, its head branch and its comments' texts in order, read from `gh pr list --state open --draft --json number,headRefName,comments --limit 1000`.
- AC2: Given the GitLab host, when the open drafts are listed, then each one is its number, its source branch and its notes' texts in order, read through `glab` with the commands settled at refinement.
- AC3: Given the manual host, when the open drafts are listed, then NotSupported is raised and no host CLI runs.
- AC4: Given a host CLI that fails or prints output that is not JSON, when the open drafts are listed, then a HostError names the command.
- AC5: Given `python3 scripts/hosts.py --self-test`, when it runs, then it covers recorded output of both hosts without a CLI or network.

## Notes

- Defined 2026-12-27 (decision log, "The hands-free drafts are restructured"). The consumer is US-DLV-51.
- The GitHub flag `--draft` and the JSON fields `number`, `headRefName` and `comments` were checked against the installed `gh pr list --help` on 2026-12-27; `glab` is not installed here, so the GitLab calls are unchecked.
- A delivery updates `guide/hosts.md` (the adapter interface), the `hosts.py` docstring and `CHANGELOG.md`.

## Open questions

- Which `glab` calls list the draft merge requests of a project and their notes? SPK-HOST-01 holds what is not yet verified about the GitLab calls. Until decided, AC2 is written against recorded output only.
