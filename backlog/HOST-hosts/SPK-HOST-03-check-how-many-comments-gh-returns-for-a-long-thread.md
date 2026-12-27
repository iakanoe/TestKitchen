---
id: SPK-HOST-03
type: spike
title: Check how many comments gh returns for a long thread
epic: EP-HOST
source_reqs: [HOST-R31]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find how many comments `gh pr list --json comments` returns for a pull request with a long thread, and whether the newest comment, the one a park adds last, can be missing. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"), from a ticket review of US-HOST-16: if `gh` returns only part of a long thread, a ticket parked after a long review thread would not appear in `deliver.py status`, with no NOTE.
- One real pull request on this repository was checked on 2026-12-27 and holds a single comment, so the cap and the order are not verified.
- The GitHub account and the throwaway repository are steps for a person.

## Done when

- On a throwaway repository, one pull request holds more than 100 comments (150, say). `gh pr list --state open --json number,comments` and `gh pr view <n> --json comments` are run on it.
- Findings record, for each command, how many comments came back, which ones (the first or the last) and in what order, and, if one is capped, a way to read the whole thread, with the `gh` version. Nothing that identifies the account or repository is recorded.
- A draft follow-up changes the adapter when the newest comment can be missing, or Findings say there is none.

## Findings
