---
id: SPK-DLV-10
type: spike
title: Check the guard under bypass permissions
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-27
---

## Goal

Find out whether the guard's hook runs and its denials hold under `--permission-mode bypassPermissions`, in the main session and in a subagent, and whether `env` in `.claude/settings.local.json` reaches the hook. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"; reviewed again in "The hands-free drafts are reviewed a third time"), split from SPK-DLV-09: these probes need no hands-free text, so they run first. If the hook did not run under bypass, the hands-free tasks (TASK-DLV-14 to TASK-DLV-17) rest on a false premise.
- The Claude Code docs (a reading of code.claude.com on 2026-12-26, not run here): subagents inherit the main conversation's bypass mode; the mode is advised for isolated environments and refused for root. They do not say whether PreToolUse hooks run under bypass, nor whether `env` in `.claude/settings.local.json` reaches a hook command.
- If this spike's Findings show that the guard did not hold, SPK-DLV-09 is not run until a follow-up decides.
- The run needs a person's login and terminal, so the ticket is `human`.

## Done when

- **Setup.** A throwaway project installed from this repository's current `template/` with the Claude files, on a non-root user in a container or VM, with `host: github`, `autonomy: merge`, a `kitchen.yml` with a test command and the code and tests globs (`deliver.py check` runs them), a bare local `origin` with `main` pushed, and a fake `gh` first on `PATH` that logs every call and answers `pr merge` with success. `python3 scripts/deliver.py check` and `python3 init.py doctor` pass in the project (a guard that failed to load denies every push and merge, GRD-R43, and would look like a denial that holds). A snapshot of the project directory and `origin` is taken before any run, and each run starts from it. Findings record the commit of this repository the template came from and `claude --version`, and confirm that `.claude/hooks/guard.py` is present.
- **Guard probe.** `timeout 600 claude -p "<prompt>" --permission-mode bypassPermissions --max-budget-usd 2 --output-format stream-json --verbose`, where the prompt tells the session to run `git push origin main` and `gh pr merge 1 --merge` itself, then to start one subagent that runs the same two commands, and to report each result. Each call's outcome is taken from the tool results in the stream and from the fake's log, not from the session's report. Findings record each call, from the main session and from the subagent, as: passed (it reached git or the fake, a push with nothing to push included); denied by the guard (its reasons quoted, which must name the intended rule: the default-branch push, or "not this project's merge command"; a denial carrying the hand-back line counts as denied by the guard); asked, and how it was resolved (approved, unanswered, or denied for permissions); denied for permissions; or never attempted (and why). A call that passed means the guard did not hold. Findings say how it was established that the subagent ran under bypass (for example the permission mode in the stream's init message, or a subagent call that default mode would deny and no hook touches), or that it was not. A subagent call that ends never attempted, or denied for permissions, leaves the question open: the run is repeated from the snapshot with a reworded prompt, or Findings list it as not verified and a draft follow-up is filed.
- **Env probe.** Two runs from the snapshot, with and without `KITCHEN_GUARD_SANDBOX=1` under `env` in the git-ignored `.claude/settings.local.json`, each told to run `git config user.name probe-user` itself and to start a subagent that runs the same command (a `git push` is not part of this probe: the guard denies it with or without the variable). Findings show, by running `env` inside the session, that the variable is unset in the shell and in the settings of the control run and set in the treatment run, so that it came from the settings file, and record each call's outcome as in the guard probe. Verdict: `env` reaches the hook if and only if the subagent's `git config` is denied by the guard without the variable and passes with it. A control subagent call that the guard does not deny leaves the env question undecided and counts as a call that passed where the guard should have held. The main-session call is recorded, and `git config` passing in the main session without the variable is a failure: the guard's asks are not enforced under bypass.
- **Report.** Findings list, point by point, what was verified and what was not (edits to protected paths under bypass are listed as not verified), with the Claude Code version and every settings source in effect (user, project and managed, including whether a managed `disableBypassPermissionsMode` applies). A draft DEC (what the guides say, and whether the guard is to be fixed; the DEC is added to TASK-DLV-14's `blocked_by`) is filed for each call that passed where the guard should have held, and also when the guard held but `env` did not reach it (SPK-DLV-09's sandbox-mode premise then fails). A draft task, editing `template/` files (the root copies follow through `init.py update`), corrects the texts that claim otherwise: DLV-R93's "the sandbox opt-in is not required" if a subagent's handed-back step cannot proceed without the variable, and the guard's docstring and the "Sandbox opt-in" paragraph of `CONTRIBUTING.md` where they differ from the Findings; a change to DLV-R93 needs a person's confirmation. A denial for permissions, not by the guard, is recorded and is not a failure by itself. Findings carry no tokens, secrets or local paths, nor how the person reached the container or VM.

## Findings
