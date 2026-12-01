---
id: SPK-DLV-04
type: spike
title: Start a subagent in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out whether `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools …`, the unattended command in `CONTRIBUTING.md`, can start the `ticket-deliverer` subagent, and what it needs added to work if it cannot.

## Context

- Found while delivering TASK-DLV-03 (not verified by a run): the command lists only `Bash(...)` tools under `--allowedTools`. If starting a subagent needs an explicit allow, every unattended `/deliver all` now stops at "a subagent cannot be started" with a report, instead of delivering. The plan review of TASK-DLV-03 raised this.
- What is documented (code.claude.com, sub-agents page, checked 2026-11-26): background subagents surface every permission prompt in the main session, and foreground ones pass prompts through; neither denies on its own. Resuming a subagent in a headless run is not documented, and a headless run prints what was returned and stops, so it does not need to.
- The playbook already tells a headless run to stop at the first returned stop (`RESULT: question`); this spike is only about whether the first subagent starts.

## Done when

- Findings say, from a run in a throwaway project with the fake or real host, whether a headless `/deliver all` starts a subagent under the `CONTRIBUTING.md` command as it is, and, if not, which `--allowedTools` entry or setting makes it start.
- If `CONTRIBUTING.md`'s command or `guide/agents.md` must change, a draft task for it is filed.

## Findings

