---
id: TASK-DLV-14
type: task
title: Describe the hands-free mode in the guides
epic: EP-DLV
source_reqs: [DLV-R87]
blocked_by: [TASK-DLV-16, SPK-DLV-09]
owner: TBD
assignee_type: either
status: draft
---

Make the contributing guide and the guides say how to run `/deliver all hands-free` and what holds when it runs unattended. The product is `template/` and `guide/`; the root copy of `CONTRIBUTING.md` follows through `init.py update`.

## Acceptance criteria

- AC1: `template/CONTRIBUTING.md`, in its unattended section, gives `claude -p "/deliver all hands-free"` with the permission mode, a budget and a timeout the caller sets. It says a bypass-permissions run belongs on an isolated, non-root machine and that host branch protection is what holds.
- AC2: In the same place it states, point by point, what SPK-DLV-09's Findings verified and what they did not, with the Claude Code version, and claims nothing beyond them.
- AC3: `guide/agents.md` and `guide/workflow.md` give the same command, and `guide/workflow.md` mentions the mode where it describes `/deliver all`.
- AC4: `CHANGELOG.md` has an Unreleased "Added" entry for the mode and a "Migration notes" line.
- AC5: The root `CONTRIBUTING.md` equals the template after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-26, restructured 2026-12-27 (decision log, "The hands-free drafts are restructured"). An untestable task: the final review verifies each criterion by reading the files. The installed texts cite no ticket or requirement ID of this repository; the changelog entry, which is this project's own, may.
- It waits for SPK-DLV-09 so that AC2 states findings, not guesses. The Claude Code facts known so far come from a reading of code.claude.com on 2026-12-26 and were not run here: subagents inherit the main conversation's bypass mode; the docs advise isolated environments and refuse the mode for root; whether PreToolUse hooks run under bypass and whether `env` in `.claude/settings.local.json` reaches a hook are not documented.
- The root copy changes only through `init.py update`, never by hand.

## Open questions

- Who owns this ticket? A person sets the owner when the ticket is confirmed.
