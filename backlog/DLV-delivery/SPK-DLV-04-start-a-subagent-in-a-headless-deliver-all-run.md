---
id: SPK-DLV-04
type: spike
title: Start a subagent in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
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

Run on 2026-12-03 by the person, in their own terminal. An agent's first attempt, from the agent's own session, failed with "Not logged in" before any tool call, and the person's first run in their terminal failed the same way; neither is counted. The run below came after the person logged in.

**Outcome: the subagent started.** No allow beyond the two `Bash(...)` entries was needed, and the run delivered the throwaway ticket to "ready to merge" through it.

- **Setup.** A throwaway project installed from this repository's current `template/` with the Claude files (`init.py install --source`, not the 0.1.0 release), `host: manual`, one ready story (US-APP-01) with an owner and a `refined:` date, and a local bare repository as `origin`. Before the run: `.claude/agents/ticket-deliverer.md` and `.claude/hooks/guard.py` were present, and `deliver.py next` printed `NEXT US-APP-01`.
- **Command, exactly:** `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(python3 scripts/*)" --max-turns 14 --output-format stream-json --verbose`, run from the project folder. The extra flags are `--max-turns 14` and the two output flags.
- **Version and settings.** Claude Code 2.1.332, model claude-sonnet-5-5, permission mode `acceptEdits` (the init event). Settings sources on the machine: the project's `.claude/settings.json` (the guard hook); the user's `~/.claude/settings.json`, which holds only `theme`; and a managed `/etc/claude-code/managed-settings.json` that sets `permissions.defaultMode` to `bypassPermissions`. The command-line `--permission-mode acceptEdits` overrode it (the init event reports `acceptEdits`, and the run had permission denials, which bypass mode would not). These were read on the machine the run's output paths belong to; any account-level or enterprise settings beyond them were not inspected.
- **Evidence** (stream-json, paths removed). The main agent read `playbooks/deliver.md`, `CONTRIBUTING.md`, `AGENTS.md`, and `backlog/README.md`, ran `deliver.py next` (`NEXT US-APP-01 (Greet) branch us-app-01-greet`), said it was handing the ticket to a `ticket-deliverer` subagent, and called the subagent tool with `subagent_type: ticket-deliverer`, `run_in_background: false`, and the prompt "Deliver US-APP-01 as a helper under `/deliver all`, following `playbooks/deliver.md`." A `task_started` event and the subagent's first message (that prompt) followed, and every later tool call of the subagent carries its `parent_tool_use_id`. The subagent ended with a report that US-APP-01 was built and pushed, stopped at "ready to merge" because the host is `manual`, with `check` and `gate pr` passing and all three reviews at `CRITICAL: 0`. The main agent read it, ran `deliver.py next` (`NEXT none … WAIT US-APP-01: branch … is taken`) and `deliver.py status`, and printed that `/deliver all` delivered one ticket and needs a person.
- **The tool.** The start went through the subagent tool, named `Agent` in the tool call and `Task` in the init event's tool list. `ticket-deliverer` was found (the init event lists it with `ticket-reviewer`). The start was not denied.
- **Nested starts.** The subagent itself started three `ticket-reviewer` subagents (plan, tests, diff) through the same tool, and each returned.
- **The turn limit did not stop the run.** `--max-turns` counts the main agent's turns (9 of 14 here), not a subagent's, so it did not end the run once the first subagent returned: the whole delivery ran (about 2.3 minutes, 0.88 US dollars). The only push was to the local bare `origin`.
- **Permission denials in the subagents (8, from the result event).** Under `acceptEdits` with only those two allowed `Bash` patterns, a subagent's call was denied when it was a command chain with a part outside the patterns (`ls -R backlog | head -30; python3 …`, `python3 -m pytest -q 2>&1 | tail -15`), a redirection to a path outside the working directories (`… > /tmp/…`), or `sed -i`; a branch push with `2>&1 | tail -3` was also denied (the project's guard refuses it as an unplain push). The subagents adapted without asking: single plain commands, the Edit and Write tools, and the body file under a git-ignored path of the project. Plain `git` and `python3 scripts/*` calls passed, including the branch push, `deliver.py gate red`, `check`, `record`, and `gate pr`. `python3 -m pytest` was not in the allowed tools and was denied in three calls; the host CLI (`gh`, `glab`) was not exercised (`host: manual`).

So the worry in `template/CONTRIBUTING.md` and in the `CHANGELOG.md` entry of TASK-DLV-03 (a headless run may stop at "a subagent cannot be started") did not occur with these tools. This does not show that unattended delivery works in general (host calls, test tools, a ticket that needs a question, a resumed subagent).

**Follow-ups filed (drafts):** TASK-DLV-07, to update the two texts that say this was not verified; SPK-DLV-06, for the subagent's own host and test-tool calls under `--allowedTools` and the denials seen here.

