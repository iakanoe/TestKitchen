---
id: SPK-HOST-04
type: spike
title: Check how the scripts decode command output on a non-UTF-8 locale
epic: EP-HOST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find which host CLI and git outputs the scripts read go wrong under a locale whose encoding is not UTF-8, and what should change.

## Context

While US-HOST-16 was delivered (2026-12-27): `kitchen_lib.run` decodes a command's output with the locale's encoding unless the caller names one. Only the listing of open change requests with their comments names UTF-8. The other reads, for example the description `view()` returns, which `gate merge` compares with the delivery record, still use the locale's encoding. Read from the code; no failure has been observed on such a locale.

## Done when

- The findings list each read that goes wrong under a non-UTF-8 locale, or say none does, with how it was tried.
- A follow-up ticket is filed, or the findings say why none is needed.

## Findings

## Open questions

- None. The goal is the question.
