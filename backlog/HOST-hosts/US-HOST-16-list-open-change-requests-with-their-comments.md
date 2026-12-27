---
id: US-HOST-16
type: story
title: List open change requests with their comments
epic: EP-HOST
source_reqs: [HOST-R31]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a maintainer reading `deliver.py status` after a hands-free run, I want each host adapter to list its open change requests with their comments, so that the delivery scripts can show why a ticket waits.

## Acceptance criteria

- AC1: Given the GitHub host, when the open change requests are listed through `Host.open_change_requests()`, then each one is an `OpenChangeRequest(number: int, branch: str, comments: list[str])`, in the order `gh` returned the requests, read from `gh pr list --state open --json number,headRefName,comments --limit 1000`, its comments being each comment's `body` kept verbatim (nothing trimmed), sorted by `createdAt` ascending with ties kept in the order `gh` returned them.
- AC2: Given GitHub output that is empty or holds no object (`null`, `[]`, a string), or a request whose `headRefName` is missing, empty or not a string or whose `number` is not a positive integer (a boolean, zero, a string), when the open change requests are listed, then empty or object-free output gives an empty list and such a request is skipped.
- AC3: Given GitHub and a request whose `comments` is missing, `null` or not a list, when the open change requests are listed, then it has an empty comment list.
- AC4: Given a comment that is not an object, or whose `body` is not a string, when the open change requests are listed, then it is skipped; a comment whose `createdAt` is missing or not a string is kept and sorts first, in the order `gh` returned it.
- AC5: Given the GitLab host, when the open change requests are listed, then NotSupported is raised saying "listing merge requests with their notes is not supported yet", and no `glab` command runs; given the manual host, then NotSupported is raised saying "the manual host has no CLI to list change requests", and no host CLI runs.
- AC6: Given a GitHub CLI that is not installed, that fails, or that prints output that is not JSON, when the open change requests are listed, then a HostError names the command.

## Notes

- Defined 2026-12-27 and refined by ticket reviews the same day (decision log, "The hands-free drafts are restructured" and "The hands-free drafts are reviewed again"). The consumer is US-DLV-51. The GitHub half and the manual half are built here; GitLab's listing waits for SPK-HOST-02.
- Checked on 2026-12-27: the installed `gh pr list --help` has `--state`, `--draft`, `--limit` and the JSON fields `number`, `headRefName` and `comments`; one real comment on this repository carries the keys `body` and `createdAt`. Not verified: the order `gh` returns several comments in (hence the sort in AC1), and how many comments it returns for a long thread (SPK-HOST-03).
- An entry that is valid JSON but not an object is skipped, as the list call `open_branches` does today; DEC-HOST-03 (deferred) concerns reading one change request and is not decided here. A comment with a missing `createdAt` is kept, since it could be the park comment.
- A delivery updates `guide/hosts.md` (the adapter interface), the `hosts.py` docstring, the epic's description in `backlog/HOST-hosts/epic.md`, and `CHANGELOG.md`. Whether `hosts.py --self-test` gains a recorded `pr list` sample with comments is the delivery's call, stated in its change request.

## Open questions

- How many comments does `gh pr list --json comments` return for a long thread? SPK-HOST-03 holds it. Until decided: the adapter reads what `gh` returns, and a park comment beyond it is not seen.
