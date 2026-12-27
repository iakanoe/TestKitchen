---
id: US-HOST-16
type: story
title: List open change requests with their comments
epic: EP-HOST
source_reqs: [HOST-R32]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-27
---

As a maintainer reading `deliver.py status` after a hands-free run, I want each host adapter to list its open change requests with their comments, so that the delivery scripts can show why a ticket waits.

## Acceptance criteria

- AC1: Given the GitHub host, when the open change requests are listed through `Host.open_change_requests()`, then each one is an `OpenChangeRequest(number: int, branch: str, comments: list[str])`, in the order `gh` returned the requests, read from `gh pr list --state open --json number,headRefName,comments --limit 1000`, its comments being each comment's `body` kept verbatim (nothing trimmed), sorted by `createdAt` ascending, compared as the strings `gh` printed, with ties kept in the order `gh` returned them.
- AC2: Given GitHub output that is empty, `null` or `[]`, when the open change requests are listed, then the list is empty.
- AC3: Given GitHub output that is not exactly one JSON document holding a list of requests in the shape of AC1, when the open change requests are listed, then a HostError names the command `gh pr list --state open --json number,headRefName,comments --limit 1000`, the field that was wrong and the entry's position in the list. Wrong means: output of more than one JSON document; output that is not a list; an entry that is not an object; a `number` that is not a positive integer (a float such as `2.0`, a boolean, zero, a negative number and a string are not); a `headRefName` that is not a string or is empty; `comments` that is missing, `null` or not a list; a comment that is not an object; or a comment whose `body` or `createdAt` is not a string (missing included).
- AC4: Given the GitLab host, when the open change requests are listed, then NotSupported is raised saying "listing merge requests with their notes is not supported yet", and no `glab` command runs.
- AC5: Given the manual host, when the open change requests are listed, then NotSupported is raised saying "the manual host has no CLI to list change requests", and no host CLI runs.
- AC6: Given a GitHub CLI that is not installed, when the open change requests are listed, then a HostError carries the existing message that names `gh` (HOST-R06); given one that fails or prints output that is not JSON, then a HostError names the command in AC3.

## Notes

- Defined 2026-12-27 and refined by ticket reviews the same day (decision log, "The hands-free drafts are restructured", "The hands-free drafts are reviewed again" and "The hands-free drafts are reviewed a third time"). The consumer is US-DLV-51. The GitHub half and the manual half are built here; GitLab's listing waits for SPK-HOST-02.
- Checked on 2026-12-27: the installed `gh pr list --help` has `--state`, `--draft`, `--limit` and the JSON fields `number`, `headRefName` and `comments`; one real comment on this repository carries the keys `body` and `createdAt`. Not verified: the order `gh` returns several comments in (hence the sort in AC1), and how many comments it returns for a long thread (SPK-HOST-03).
- By the owner's decision of 2026-12-27 (third review), a shape other than HOST-R32's raises a HostError and is not skipped, so `deliver.py status` shows a NOTE and a parked ticket never drops out silently. The cost is that one malformed entry on an unrelated request turns the whole parked list into a NOTE. DEC-HOST-03 (deferred) concerns reading one change request and is not decided here.
- A delivery updates `guide/hosts.md` (the adapter interface), the `hosts.py` docstring, the epic's description in `backlog/HOST-hosts/epic.md`, and `CHANGELOG.md`. Whether `hosts.py --self-test` gains a recorded `pr list` sample with comments is the delivery's call, stated in its change request.

## Open questions

- How many comments does `gh pr list --json comments` return for a long thread? SPK-HOST-03 holds it. Until decided: AC1 defines it: the adapter reads what `gh` returns, and a park comment beyond it is not seen.
