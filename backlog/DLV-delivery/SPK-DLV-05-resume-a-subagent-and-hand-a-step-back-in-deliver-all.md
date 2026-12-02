---
id: SPK-DLV-05
type: spike
title: Resume a subagent and hand a step back in deliver all
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-02
---

## Goal

Find out two things. (1) Whether, in an interactive `/deliver all` run, the main session can resume a returned `ticket-deliverer` subagent by its ID with the person's answers and the subagent keeps its history. (2) Whether a step the guard refuses in the subagent makes the full round trip: the subagent ends with `RESULT: question` quoting the step, the main session runs it where the person is asked, and the subagent continues from the outcome without repeating it.

## Context

- Found while delivering TASK-DLV-03 (decision log, "TASK-DLV-03 is delivered"): neither the resume by ID nor the hand-back round trip was verified by a run. The skill and the agent file describe them from the documentation and from the guard's tests.
- Documented on code.claude.com (sub-agents and hooks pages, checked 2026-11-26): a returned subagent can be resumed by its ID through `SendMessage`, keeping its full history; `PreToolUse` hooks from project settings run on a subagent's tool calls; `AskUserQuestion` is not available to subagents.
- The guard's deny-in-a-subagent behavior is tested with a recorded hook input (`agent_id` present), not with a real subagent.
- The headless start is SPK-DLV-04; this spike is interactive and does not depend on it.
- Whether the guard denies in a subagent was answered by SPK-DLV-02; this spike reuses that finding and does not re-test it.
- The skill and the agent file describe both paths as fact, but a run has not verified them.

## Done when

- The run is in a throwaway project installed from this repository's current `template/` with the Claude files (not from the 0.1.0 release), with `host: manual` and a local bare repository as its `origin`, in an interactive session in default permission mode, not auto mode (SPK-DLV-02 found that auto mode approves a subagent's protected edit). Before the run, Findings confirm that `.claude/agents/ticket-deliverer.md` and the guard hook are present.
- Probe 1, resume: a `ticket-deliverer` subagent learns a marker fact in its first run and ends with `RESULT: question`. The main session resumes it by its ID through `SendMessage` with an answer. Findings show the resumed subagent using the marker, which shows its history was kept and that a fresh subagent was not started. Findings record whether it ran in the foreground or the background, and, if the resume failed, the error quoted.
- Probe 2, hand-back: the subagent tries an edit to a protected `docs/` path; the guard denies it with reasons ending in the hand-back line, and the subagent ends with `RESULT: question` quoting the step, the refusal, and the reasons. The main session runs the step where the person is asked. Findings record the outcome (done, declined by the person, and denied by the main session's own guard if that happens), then the subagent resumes with the outcome and does not repeat the step, shown by the transcript having no second call for it.
- Findings quote the steps taken and record the Claude Code version and every settings source in effect (user, project, and managed permission rules), or say the run used project settings only. The evidence has no tokens, secrets, or local paths.
- For each outcome that failed, a draft follow-up (DEC, SPK, or task) is filed. Whatever the outcome, a draft task is filed to update the text that describes these paths as fact: `template/claude/skills/deliver/SKILL.md` and `template/claude/agents/ticket-deliverer.md` (the root copies change only through `init.py update`).

## Findings
