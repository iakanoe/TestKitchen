---
id: SPK-INST-02
type: spike
title: Find how to check that installed skill and agent frontmatter parses
epic: EP-INST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Decide where a check belongs that the YAML frontmatter of every file under `template/claude/` parses: the tests, `init.py doctor`, or both, and which requirement would cover it.

## Context

While TASK-DLV-16 was delivered (2026-12-27), a description holding `: ` left the frontmatter of the `/deliver` skill and the `ticket-deliverer` agent unparseable as YAML. `deliver.py check` and `init.py doctor` both passed; only the final review caught it. Whether Claude Code itself rejects such a file is not verified.

## Done when

- The findings say what Claude Code does with such a file, or say it was not verified.
- A follow-up ticket is filed for the check, or the findings say why none is needed.

## Findings

## Open questions

- None. The goal is the question.
