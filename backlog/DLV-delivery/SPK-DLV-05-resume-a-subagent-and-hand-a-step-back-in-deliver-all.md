---
id: SPK-DLV-05
type: spike
title: Resume a subagent and hand a step back in deliver all
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find out whether, in an interactive `/deliver all` run, the main session can resume a returned `ticket-deliverer` subagent by its ID with the person's answers, and whether a step the guard refuses in the subagent makes the full round trip: the subagent ends with `RESULT: question` quoting the step, the main session runs it where the person is asked, and the subagent continues from the outcome without repeating it.

## Context

- Found while delivering TASK-DLV-03 (decision log, "TASK-DLV-03 is delivered"): neither the resume by ID nor the hand-back round trip was verified by a run. The skill and the agent file describe them from the documentation and from the guard's tests.
- Documented on code.claude.com (sub-agents and hooks pages, checked 2026-11-26): a returned subagent can be resumed by its ID through `SendMessage`, keeping its full history; `PreToolUse` hooks from project settings run on a subagent's tool calls; `AskUserQuestion` is not available to subagents.
- The guard's deny-in-a-subagent behavior is tested with a recorded hook input (`agent_id` present), not with a real subagent.
- The headless start is SPK-DLV-04; this spike is interactive.

## Done when

- To be written at refinement: the throwaway project, the ticket that makes the subagent stop with a question, a step the guard refuses in it, and what Findings must record (the Claude Code version, the evidence, and each outcome).

## Findings
