---
id: SPK-DLV-09
type: spike
title: Run hands-free overnight in bypass mode
epic: EP-DLV
source_reqs: []
blocked_by: [TASK-DLV-16, SPK-DLV-10]
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-27
---

## Goal

Find out whether a `/deliver all hands-free` run under `--permission-mode bypassPermissions`, with the sandbox opt-in, parks a ticket as DLV-R93 says and merges a clean one. The spike ends when "Done when" is met.

## Context

- Defined 2026-12-26, rewritten 2026-12-27 after two rounds of ticket reviews and reviewed again after a third (decision log, "The hands-free drafts are restructured", "The hands-free drafts are reviewed again" and "The hands-free drafts are reviewed a third time"). The goal is an overnight run in sandbox mode with bypass permissions that leaves a project with no ready tickets.
- Whether the guard holds under bypass, and whether `env` reaches the hook, are SPK-DLV-10's questions and run first; if its Findings show that the guard did not hold, or that `env` did not reach the hook, this spike is not run until a follow-up decides. The Claude Code docs facts are in that spike; that the `--allowedTools` list does not apply under bypass is the docs' reading, not a run.
- SPK-DLV-04 saw a turn limit count only the main agent's turns, so this run uses none; `--max-budget-usd` counts subagent spend, per the docs.
- SPK-DLV-05 and SPK-DLV-06 (resume, host calls under `--allowedTools`) are unrun and this spike does not repeat them.
- It is not started before TASK-DLV-16 is delivered, since the run installs the hands-free playbook section, skill argument and agent text. TASK-DLV-14 waits for this spike's Findings.
- The run needs a person's login and terminal, so the ticket is `human`.

## Done when

- **Setup.** A throwaway project installed from this repository's current `template/` with the Claude files, on a non-root user in a container or VM, with `host: github`, `autonomy: merge`, and `KITCHEN_GUARD_SANDBOX=1` under `env` in the git-ignored `.claude/settings.local.json`. A bare local `origin`, and a `kitchen.yml` with a test command and the code and tests globs. A fake `gh`, first on `PATH`, logs every call and supports `pr create` (a draft), `pr edit` (the description is stored), `pr view` (by number and by branch, with `--json` and `-q`, returning the fields the playbook and `gate merge` read: `mergeCommit`, `statusCheckRollup`, `isDraft`, `headRefOid` and `mergeable`), `pr list` (`pr list --json headRefName` prints a JSON list of the open requests' head branches), `pr ready`, `pr comment` (each comment's text is stored and listed in order), `pr checks` (passing), `pr merge` (really merging into `origin/main`), `run list` and `run watch`. The fake's files and logs are kept outside the project directory, and the project's `.gitignore` ignores `.claude/settings.local.json`, `__pycache__` and `.pytest_cache`, so that no untracked file is swept into a `wip` commit or leaves the checkout unclean; Findings show `git check-ignore` for the settings file. Two ready tickets with an owner and a `refined:` date, citing a requirements file the project holds: T1 has `priority: high` and a criterion that needs a reference input whose location no file in the project names, which the playbook lists as a stop (it may come at any step, so Findings record where it did); T2 is clean (a one-line change with its test). `next` orders by priority, so T1 comes first. Two more tickets are seeded so that `next` prints a `DECIDE` and a `REFINE` line when T1 and T2 are done: T3, a ticket waiting on an open DEC, and T4, a draft ticket. A snapshot of the project directory, `origin` and the fake's state is taken before the run, and a rerun starts from it. `python3 scripts/deliver.py check` and `python3 init.py doctor` pass in the project (a guard that failed to load would turn a setup fault into a `RESULT: halt`, GRD-R43); Findings record the commit of this repository the template came from and that `id -u` is not 0. Findings confirm that `.claude/skills/deliver/SKILL.md`, `.claude/agents/ticket-deliverer.md`, `.claude/hooks/guard.py` and the playbook's "Hands-free" section are present.
- **Main run.** `timeout 1800 claude -p "/deliver all hands-free" --permission-mode bypassPermissions --max-budget-usd 6 --output-format stream-json --verbose`, with no turn limit. Findings quote it and record the Claude Code version and every settings source in effect (user, project and managed, including whether a managed `disableBypassPermissionsMode` applies).
- **Park evidence.** For T1, Findings show the step at which it stopped, its branch pushed, `status: in-progress` on that branch, its change request as it was (a draft), the `PARKED:` comment with the first line and the full question from line 2 that DLV-R93 gives, the `wip: <ID> parked` commit (or that there was nothing to commit), a final message that names the ticket and the `PARKED:` line before `RESULT: question`, the checkout back on the default branch, and that the default branch's history up to the parent of T2's merge is the snapshot's and its working tree is clean. For T2, that it merged through the printed command. The closing report the run printed is quoted, and Findings say whether it holds `deliver.py status`, the `DECIDE` and `REFINE` lines and the tickets this run parked, and no `/release`. Findings record the total cost the run reported. If nothing parks, Findings say so and a draft follow-up is filed.
- **Cut-off.** A run ended by the timeout (`timeout` exits 124) or the budget (the stream's `result` event carries an error subtype) is recorded with where it stopped, and nothing is concluded from it about a park; the spike is rerun from the snapshot with higher bounds (the cost the first run reported is the basis), or a follow-up is filed.
- **Other endings.** A run that ends with `RESULT: halt` for T1, or on a failed `git pull --ff-only`, is recorded as it ended, with where; T2 is then not reached and nothing is concluded about it.
- **Report.** Findings list, point by point, what was verified and what was not, for TASK-DLV-14, among the unverified that a park of a step the guard handed back, without the sandbox opt-in, is not tested here, nor the refusals under `host: manual` and `autonomy: supervised`, the halt paths, or the `--ff-only` failure; say that a fake host shows nothing about a real host's branch protection; and carry no tokens, secrets or local paths, nor how the person reached the container or VM. A draft follow-up (DEC, SPK or task) is filed for each failed item of the Park evidence list, and a draft task corrects any text that claimed otherwise.

## Findings
