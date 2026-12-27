---
id: TASK-DLV-14
type: task
title: Describe the hands-free mode in the guides
epic: EP-DLV
source_reqs: [DLV-R87]
blocked_by: [TASK-DLV-16, SPK-DLV-09, SPK-DLV-10]
owner: TBD
assignee_type: either
status: draft
---

Make the contributing guide and the agents guide say how to run `/deliver all hands-free` and what holds when it runs unattended. The product is `template/` and `guide/`; the root copy of `CONTRIBUTING.md` follows through `init.py update`.

## Acceptance criteria

- AC1: `template/CONTRIBUTING.md`, in section 4 "Running it", keeps its existing unattended bullet (for plain `/deliver all`) and gains a bullet that gives `timeout <seconds> claude -p "/deliver all hands-free" --permission-mode bypassPermissions --max-budget-usd <amount>`.
- AC2: That bullet says, citing Claude Code's documentation (the page by name and the date it was read) and not claiming it as verified, that a bypass-permissions run belongs on an isolated, non-root machine. It says that host branch protection is what holds, and lists point by point what the Findings of SPK-DLV-09 and SPK-DLV-10 verified and what they did not (a probe with no conclusion is listed as not verified), with the Claude Code version. It claims nothing beyond the Findings, and says so plainly where a probe's call passed that the guard should have denied.
- AC3: `guide/agents.md`, in its "Claude Code (recommended)" section next to the "Unattended machines" and "Headless runs" bullets, gives the same command and each statement of AC2, in the same words or equivalent.
- AC4: Neither text contains an ID of this repository's backlog or requirements (a `DLV-`, `GRD-`, `HOST-`, `TASK-` or `SPK-` ID); the `US-PAY-03` examples in `template/CONTRIBUTING.md` stay.
- AC5: `CHANGELOG.md` has an Unreleased "Added" entry for the mode (it does not claim that `deliver.py status` lists parked tickets) and, in the existing "Migration notes", the line "Hands-free mode: none, it runs only when asked for by name, as `/deliver all hands-free`."
- AC6: The root `CONTRIBUTING.md` and `kitchen.lock` follow the template after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-26, restructured 2026-12-27 (decision log, "The hands-free drafts are restructured" and "The hands-free drafts are reviewed again"). An untestable task: the final review verifies each criterion by reading the files. The changelog entry, which is this project's own, may cite IDs; the installed texts may not (AC4). AC2 is compound and is checked clause by clause. AC5 and AC6 follow from AGENTS.md "Document everything" and the installed-copy rule, not from DLV-R87.
- It waits for SPK-DLV-09 and SPK-DLV-10, and AC2 is not met until their Findings exist, so that it states findings, not guesses. The Claude Code facts known so far come from a reading of code.claude.com on 2026-12-26 and were not run here: subagents inherit the main conversation's bypass mode; the docs advise isolated environments and refuse the mode for root; whether PreToolUse hooks run under bypass and whether `env` in `.claude/settings.local.json` reaches a hook are not documented.
- `guide/workflow.md` is not changed: DLV-R87 names only `CONTRIBUTING.md` and `guide/agents.md`.
- The root copy changes only through `init.py update`, never by hand.

## Open questions

- Who owns this ticket? A person sets the owner when the ticket is confirmed.
