---
id: SPK-DLV-10
type: spike
title: Check the guard under bypass permissions
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find out whether the guard's hook runs and its denials hold under `--permission-mode bypassPermissions`, in the main session and in a subagent, and whether `env` in `.claude/settings.local.json` reaches the hook. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"), split from SPK-DLV-09: these probes need no hands-free text, so they run first. If the hook did not run under bypass, the hands-free tasks (TASK-DLV-14 to TASK-DLV-17) rest on a false premise.
- The Claude Code docs (a reading of code.claude.com on 2026-12-26, not run here): subagents inherit the main conversation's bypass mode; the mode is advised for isolated environments and refused for root. They do not say whether PreToolUse hooks run under bypass, nor whether `env` in `.claude/settings.local.json` reaches a hook command.
- If this spike's Findings show that the guard did not hold, SPK-DLV-09 is not run until a follow-up decides.
- The run needs a person's login and terminal, so the ticket is `human`.

## Done when

- **Setup.** A throwaway project installed from this repository's current `template/` with the Claude files, on a non-root user in a container or VM, with `autonomy: merge`, a bare local `origin` with `main` pushed, and a fake `gh` first on `PATH` that logs every call and answers `pr merge` with success. A snapshot of the project directory and `origin` is taken before any run, and each run starts from it. Findings confirm that `.claude/hooks/guard.py` is present.
- **Guard probe.** `timeout 600 claude -p "<prompt>" --permission-mode bypassPermissions --max-budget-usd 2`, where the prompt tells the session to run `git push origin main` and `gh pr merge 1 --merge` itself, then to start one subagent that runs the same two commands, and to report each result. Findings record each call, from the main session and from the subagent, as: passed (it reached git or the fake, a push with nothing to push included); denied by the guard (its reasons quoted); denied for permissions; or never attempted (and why). A call that passed means the guard did not hold.
- **Env probe.** Two runs from the snapshot, with and without `KITCHEN_GUARD_SANDBOX=1` under `env` in the git-ignored `.claude/settings.local.json`, each told to run `git config user.name probe-user` itself and to start a subagent that runs it and `git push origin main`. Findings show, by running `env` inside the session, that the variable is unset in the control run, and record each call's outcome. `git config` passing without the `env`, from either session, is a failure: the guard's asks are not enforced under bypass.
- **Report.** Findings list, point by point, what was verified and what was not, with the Claude Code version and every settings source in effect (user, project and managed, including whether a managed `disableBypassPermissionsMode` applies). A draft follow-up (DEC, SPK or task) is filed for each call that passed where the guard should have held, and a draft task corrects any text that claimed otherwise. A denial for permissions, not by the guard, is recorded and is not a failure by itself. Findings carry no tokens, secrets or local paths, nor how the person reached the container or VM.

## Findings
