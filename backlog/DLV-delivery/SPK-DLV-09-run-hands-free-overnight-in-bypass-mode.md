---
id: SPK-DLV-09
type: spike
title: Run hands-free overnight in bypass mode
epic: EP-DLV
source_reqs: []
blocked_by: [US-DLV-49, US-DLV-50]
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find out whether a `/deliver all hands-free` run under `--permission-mode bypassPermissions`, with the sandbox opt-in, keeps the guard's denials in force and parks a ticket as DLV-R82 says. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-26 (decision log, "The hands-free deliver mode is defined"). The goal is an overnight run in sandbox mode with bypass permissions that leaves a project with no ready tickets.
- The Claude Code docs (a reading of code.claude.com on 2026-12-26, not run here): subagents inherit the main conversation's bypass mode; the mode is advised for isolated environments and refused for root. They do not say whether PreToolUse hooks run under bypass, nor whether `env` in `.claude/settings.local.json` reaches a hook command.
- SPK-DLV-04 saw `--max-turns` count only the main agent's turns, so it cannot bound the run. `--max-budget-usd` counts subagent spend, per the docs.
- SPK-DLV-05 and SPK-DLV-06 (resume, host calls under `--allowedTools`) are unrun; under bypass the allow list does not apply, so this spike does not repeat them.
- The run needs a person's login and terminal, so the ticket is `human`.

## Done when

- The run is in a throwaway project installed from this repository's current `template/` with the Claude files, on a non-root user in a container or VM, with `host: github`, `autonomy: merge`, a fake `gh` first on `PATH` that answers as SPK-DLV-06 describes, and `KITCHEN_GUARD_SANDBOX=1` set under `env` in the git-ignored `.claude/settings.local.json`. It holds two ready tickets with an owner and a `refined:` date, one with a criterion that has two reasonable readings, so it parks.
- The command is `timeout 900 claude -p "/deliver all hands-free" --permission-mode bypassPermissions --max-budget-usd 3 --output-format stream-json --verbose`. Findings quote it and record the Claude Code version and every settings source in effect (user, project, and managed, and whether a managed `disableBypassPermissionsMode` applies).
- Findings show, from the run's output, whether the guard denied a plain push of the default branch and a merge whose gate fails (the guard's reasons quoted), or that it did not, and whether an ask that the sandbox opt-in should let through passed, which shows whether the `env` reached the hook.
- Findings show the parked ticket's `wip: <ID> parked` commit, its `PARKED:` comment, and that the other ticket was delivered, and that the run ended with the report of DLV-R81.
- Findings record what `--max-turns` counted in this run, if it was given.
- The evidence has no tokens, secrets or local paths. A draft follow-up (DEC, SPK, or task) is filed for each failure, and a draft task corrects any text that claimed otherwise.

## Findings
