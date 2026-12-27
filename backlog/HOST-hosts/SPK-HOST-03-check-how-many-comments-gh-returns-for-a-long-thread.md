---
id: SPK-HOST-03
type: spike
title: Check how many comments gh returns for a long thread
epic: EP-HOST
source_reqs: [HOST-R32]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-27
---

## Goal

Find how many comments `gh pr list --json comments` returns for a pull request with a long thread, and whether the newest comment, the one a park adds last, can be missing. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"; reviewed again in "The hands-free drafts are reviewed a third time"), from a ticket review of US-HOST-16: if `gh` returns only part of a long thread, a ticket parked after a long review thread would not appear in `deliver.py status`, with no NOTE.
- One real pull request on this repository was checked on 2026-12-27 and holds a single comment, so the cap and the order are not verified.
- The GitHub account and the throwaway repository are steps for a person. The throwaway repository is removed afterwards.

## Done when

- On a throwaway repository, one pull request (A) holds 150 comments, added one by one with `gh pr comment`, their bodies numbered 001 to 150, and comment 150 has several lines and begins `PARKED:`; a second (B) holds 50 and a third (C) 120, so that Findings can tell a cap per pull request (A and C) from a count below it (B) and from an effect of the other pull requests in the same listing. A run that GitHub throttles is recorded as throttled and is not read as a cap. HOST-R32's exact command, `gh pr list --state open --json number,headRefName,comments --limit 1000`, and `gh pr view <n> --json comments` are run.
- Findings record, for each command, the exit status and the first line of stderr, how many comments came back, which (by number) and in what order, whether `createdAt` ties occurred (if none, "not produced") and whether `gh`'s order matches creation order, a one-line yes or no to "can the newest comment be missing?", the cap's direction (the oldest or the newest comments kept), any total or truncation signal in the output, whether the number is documented, and whether comment 150's bytes match the bytes sent, with the `gh` version. If nothing is capped, Findings say that 150 is the largest count tried. If a command is capped, Findings give a way to read the whole thread, run on A and showing all 150, with the number of calls it takes. Nothing that identifies the account or repository is recorded.
- A draft follow-up proposes whatever change the findings require (a change of HOST-R32 needs a person's approval, since a cap changes the command under `docs/`; a NOTE when the count reaches the cap in US-DLV-51/AC5 is one case), or Findings say there is none. Findings close US-HOST-16's open question and update the line in US-DLV-51's Notes.

## Findings
