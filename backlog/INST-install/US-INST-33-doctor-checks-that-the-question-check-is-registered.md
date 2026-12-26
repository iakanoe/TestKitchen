---
id: US-INST-33
type: story
title: Doctor checks that the question check is registered
epic: EP-INST
source_reqs: [INST-R50]
blocked_by: [US-DEF-39]
owner: TBD
assignee_type: either
status: draft
---

As a person installing Test Kitchen, I want `doctor` to tell me when the question check is missing or not registered, so that the format check does not stay silently off.

## Acceptance criteria

- AC1: Given `.claude/hooks/question_check.py` exists and a PreToolUse entry of `.claude/settings.json` has a matcher with `AskUserQuestion` among its `|`-separated names and a hook command that runs it, when `doctor` runs, then it prints `PASS` for the question check.
- AC2: Given the file is missing, when `doctor` runs, then it prints `WARN` naming the file and what to do.
- AC3: Given the file exists but `.claude/settings.json` is missing, is not valid JSON, or has no such entry (an entry that runs only `guard.py` does not count), when `doctor` runs, then it prints `WARN` saying so and what to do.
- AC4: Given an install made with `--no-claude`, when `doctor` runs, then it prints `SKIP` with the reminder that the question check is off.
- AC5: Given any of the above, `doctor` never prints `FAIL` for this check and writes no file.

## Notes

- The guard's check passes any hook whose command names `guard.py` and never reads the matcher (`init.py`, `guard_status`); this check reads it.
- `WARN` and not `FAIL`: a missing format check puts no repository at risk, as a missing guard does (INST-R24).
- A project that already has its own `.claude/settings.json` gets the new entry by hand at install (INST-R12) and through `update` only when it never edited the file (INST-R17).

## Open questions

- None. Level and scope are fixed by INST-R50.
