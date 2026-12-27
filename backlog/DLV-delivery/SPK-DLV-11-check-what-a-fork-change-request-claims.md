---
id: SPK-DLV-11
type: spike
title: Check what a change request from a fork claims and marks
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find whether an open pull request from a fork, whose branch has a ticket's branch name, is taken for that ticket's own by `deliver.py next` (as a claim) and by `deliver.py status` (as a park), and what should change.

## Context

From a review of US-DLV-51 (2026-12-27): both read the head branch of each open change request by its name only, and the listing (HOST-R32) carries no field that tells a fork apart. So a fork's `PARKED:` comment could list a ticket under `PARKED`. Read from the code; what `gh pr list --json headRefName` prints for a fork's pull request was not tried.

## Done when

- The findings say what `gh` prints for the head branch of a pull request from a fork, with how it was tried, or why it could not be tried.
- A follow-up ticket is filed, or the findings say why none is needed.

## Findings

## Open questions

- None. The goal is the question.
