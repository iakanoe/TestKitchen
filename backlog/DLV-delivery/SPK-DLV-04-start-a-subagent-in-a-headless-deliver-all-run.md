---
id: SPK-DLV-04
type: spike
title: Start a subagent in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: draft
---

## Goal

Find out whether `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools …`, the unattended command in `CONTRIBUTING.md`, can start the `ticket-deliverer` subagent, and what it needs added to work if it cannot. The spike ends when "Done when" is met.

## Context

- Found while delivering TASK-DLV-03 (not verified by a run): the command lists only `Bash(...)` tools under `--allowedTools`. If starting a subagent needs an explicit allow, every unattended `/deliver all` now stops at "a subagent cannot be started" with a report, instead of delivering. The plan review of TASK-DLV-03 raised this.
- What is documented (code.claude.com, sub-agents page, checked 2026-11-26): background subagents surface every permission prompt in the main session, and foreground ones pass prompts through; neither denies on its own. Resuming a subagent in a headless run is not documented, and a headless run prints what was returned and stops, so it does not need to.
- The playbook already tells a headless run to stop at the first returned stop (`RESULT: question`); this spike is only about whether the first subagent starts.
- Out of scope: whether the subagent's own `git`, `python3`, and host calls pass the parent's `--allowedTools`. A pass here does not mean unattended delivery works; if the subagent starts, that question becomes a follow-up spike.
- The command in `CONTRIBUTING.md` is a template (`--model` is optional, and the tools list ends with "your test tools"), so the run pins one exact command.

## Done when

- The run is in a throwaway project with Test Kitchen installed, `host: manual`, and one ready ticket, with the command `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools` followed by only `Bash(git *)`, `Bash(python3 scripts/*)`, and the project's test tool. Findings quote the exact command and record the Claude Code version.
- Findings show the evidence (the stream-json output, or the transcript, with the subagent tool call and its result), name the tool the start went through, and say which happened: the subagent started, the start was denied for permissions, `ticket-deliverer` was not found, or it was never attempted.
- If it did not start, Findings name the `--allowedTools` entry or setting that makes it start, tried the same way, with the same evidence.
- Whatever the outcome, a draft task is filed to update the text saying this was not verified: the sentence in `template/CONTRIBUTING.md` (the root copy changes only through `init.py update`) and the migration note in the `CHANGELOG.md` entry of TASK-DLV-03.

## Findings

