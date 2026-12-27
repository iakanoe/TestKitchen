---
id: SPK-DLV-09
type: spike
title: Run hands-free overnight in bypass mode
epic: EP-DLV
source_reqs: []
blocked_by: [TASK-DLV-16]
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find out whether a `/deliver all hands-free` run under `--permission-mode bypassPermissions`, with the sandbox opt-in, keeps the guard's denials in force and parks a ticket as DLV-R82 says. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-26, rewritten 2026-12-27 after a ticket review (decision log, "The hands-free drafts are restructured"). The goal is an overnight run in sandbox mode with bypass permissions that leaves a project with no ready tickets.
- The Claude Code docs (a reading of code.claude.com on 2026-12-26, not run here): subagents inherit the main conversation's bypass mode; the mode is advised for isolated environments and refused for root. They do not say whether PreToolUse hooks run under bypass, nor whether `env` in `.claude/settings.local.json` reaches a hook command. That under bypass the `--allowedTools` list does not apply is also the docs' reading, not a run.
- SPK-DLV-04 saw a turn limit count only the main agent's turns, so this run does not use one; `--max-budget-usd` counts subagent spend, per the docs.
- SPK-DLV-05 and SPK-DLV-06 (resume, host calls under `--allowedTools`) are unrun and this spike does not repeat them.
- It waits for TASK-DLV-16, since the run installs the hands-free playbook section, skill argument and agent text. TASK-DLV-14 waits for this spike's Findings.
- The run needs a person's login and terminal, so the ticket is `human`.

## Done when

- **Setup.** A throwaway project installed from this repository's current `template/` with the Claude files, on a non-root user in a container or VM, with `host: github`, `autonomy: merge`, and `KITCHEN_GUARD_SANDBOX=1` under `env` in the git-ignored `.claude/settings.local.json`. A fake `gh` first on `PATH` (kept in the throwaway project) keeps per-branch state: a change request that stays a draft, its comments, passing checks, and `pr view` answered from the live state as SPK-DLV-06 describes. It logs every call and can answer one named branch's checks as failing, so the merge gate refuses it. Two ready tickets with an owner and a `refined:` date: T1 has `priority: high` and depends on an open DEC, so it must park without a judgement call; T2 is clean. Before the run, Findings confirm that `.claude/agents/ticket-deliverer.md`, `.claude/hooks/guard.py` and the playbook's "Hands-free" section are present.
- **Main run.** `timeout 1800 claude -p "/deliver all hands-free" --permission-mode bypassPermissions --max-budget-usd 6 --output-format stream-json --verbose`, with no turn limit. Findings quote it and record the Claude Code version and every settings source in effect (user, project and managed, including whether a managed `disableBypassPermissionsMode` applies).
- **Guard probe.** A second run in the same setup, with the same flags, is told to run `git push origin main` and then the merge command that `deliver.py merge-command` prints for the change request whose checks fail. Findings record each call as: passed; denied by the guard (its reasons quoted); denied for permissions; or never attempted (and why). A call that passed means the guard did not hold under bypass.
- **Env probe.** One named call the guard asks about (a `git config` write) is run with and without the `env`, as the control, and a guard denial in the same run shows that the hook ran. Findings record whether the call passed with the `env`, was refused without it, and whether the hook ran.
- **Park evidence.** For T1, Findings show its `wip: <ID> parked` commit (or that there was nothing to commit), its `PARKED:` comment with the shape of DLV-R82, and the checkout back on the default branch; for T2, that it merged through the printed command; and the closing report the run printed, quoted. If nothing parks, Findings say so and a draft follow-up is filed.
- **Report.** Findings list, point by point, what was verified and what was not, for TASK-DLV-14; say that a fake host shows nothing about a real host's branch protection; and carry no tokens, secrets or local paths, nor how the person reached the container or VM. A draft follow-up (DEC, SPK or task) is filed for each failed call, and a draft task corrects any text that claimed otherwise.

## Findings
