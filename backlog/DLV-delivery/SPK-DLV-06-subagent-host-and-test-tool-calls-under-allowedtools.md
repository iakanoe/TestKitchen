---
id: SPK-DLV-06
type: spike
title: Subagent host and test-tool calls under allowedTools
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out whether a `ticket-deliverer` subagent in an unattended `/deliver all` run can make its own host CLI calls (`gh` or `glab`: open a draft change request, edit its description, mark it ready, read checks and the head sha, and run the printed merge command) and run the project's test tools, under the parent's `--allowedTools`, and which of the calls it needs are denied.

## Context

- SPK-DLV-04 (2026-12-03) showed the subagent starts under `--allowedTools "Bash(git *)" "Bash(python3 scripts/*)"` with `--permission-mode acceptEdits`, on a `host: manual` project. Plain `git` and `python3 scripts/*` calls passed in the subagent, including the branch push, `gate red`, `check`, `record`, and `gate pr`.
- It also saw 8 denials in the subagents: a command chain with a part outside the allowed patterns, `python3 -m pytest …` (not allowed), a redirection to a path outside the working directories, `sed -i`, and a push with `2>&1 | tail -3` (refused by the guard too). The subagents adapted with single commands and the Edit and Write tools. Whether the playbook's own host commands (`gh pr create --draft …`, `gh pr checks <n> --watch`, the printed merge command) pass is not known: SPK-DLV-04 used `host: manual`.
- `--max-turns` counts only the main agent's turns, so it cannot end a run after the first subagent returns; use another way to bound a run.

## Done when

- To be written at refinement: the throwaway project with a GitHub or GitLab host (and the access it needs without touching a real repository), the exact command with `--allowedTools` for the host CLI and the test tools, how the run is bounded, and what Findings record (the denials with their commands, each outcome, the Claude Code version, and the settings in effect).

## Findings
