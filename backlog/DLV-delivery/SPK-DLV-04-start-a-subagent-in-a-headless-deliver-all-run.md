---
id: SPK-DLV-04
type: spike
title: Start a subagent in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-01
---

## Goal

Find out whether `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools …`, the unattended command in `CONTRIBUTING.md`, can start the `ticket-deliverer` subagent, and what it needs added to work if it cannot. The spike ends when "Done when" is met.

## Context

- Found while delivering TASK-DLV-03 (not verified by a run): the command lists only `Bash(...)` tools under `--allowedTools`. If starting a subagent needs an explicit allow, every unattended `/deliver all` now stops at "a subagent cannot be started" with a report, instead of delivering. The plan review of TASK-DLV-03 raised this.
- What is documented (code.claude.com, sub-agents page, checked 2026-11-26): background subagents surface every permission prompt in the main session, and foreground ones pass prompts through; neither denies on its own. Resuming a subagent in a headless run is not documented, and a headless run prints what was returned and stops, so it does not need to.
- The playbook already tells a headless run to stop at the first returned stop (`RESULT: question`); this spike is only about whether the first subagent starts.
- Out of scope: whether the subagent's own `git`, `python3`, and host calls pass the parent's `--allowedTools`. A pass here does not mean unattended delivery works; if the subagent starts, that question becomes a follow-up spike (filed, see "Done when").
- The command in `CONTRIBUTING.md` is a template (`--model` is optional, and the tools list ends with "your test tools"), so the run pins one exact command.
- `ticket-deliverer` is in the repository's unreleased work and not in the 0.1.0 release, so a project installed from the release has no such agent; the run installs from the current `template/`.

## Done when

- The run is in a throwaway project installed from this repository's current `template/` with the Claude files (not from the 0.1.0 release), with `host: manual`, one ready ticket, and a local bare repository as its `origin`, so a delivery that does start can push nothing real. Before the run, Findings confirm that `.claude/agents/ticket-deliverer.md` and the guard hook are present.
- The command is `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools` followed by only `Bash(git *)` and `Bash(python3 scripts/*)`; the run ends once the first subagent tool call has returned its result or its error, enforced by a low turn limit (for example `--max-turns`), so no test tool entry is needed. Output flags (`--output-format stream-json --verbose`) are allowed. Findings record every extra flag and the limit with its value. Findings quote the exact command and record the Claude Code version and every settings source in effect (user, project, and managed permission rules), or say the run used project settings only.
- Findings show the evidence (the relevant lines of the stream-json output or the transcript, with the subagent tool call and its result, and no tokens, secrets, or local paths), name the tool the start went through, and say which happened, and what the main agent did right after a denied start (stopped with a report, or fell back to delivering in the same session). "Started" is claimed only once the tool's result, or the subagent's first message, is seen. The outcomes: the subagent started; the start was denied for permissions; `ticket-deliverer` was not found; the start was attempted and failed for another reason (the error quoted); or it was never attempted (and why).
- If the start was denied for permissions, Findings name the `--allowedTools` entry or setting that makes it start, tried the same way with the same evidence; if none did, Findings say so and a draft follow-up is filed. For any other outcome (not found, failed for another reason, never attempted), Findings record the cause, and a draft follow-up is filed where there is one to fix. Whenever the subagent ends up started, with or without a setting added, a draft follow-up spike is filed for the subagent's own `git`, `python3`, and host calls.
- Whatever the outcome, a draft task is filed to update the text saying this was not verified: the sentence in `template/CONTRIBUTING.md` (the root copy changes only through `init.py update`) and the migration note in the `CHANGELOG.md` entry of TASK-DLV-03.

## Findings

