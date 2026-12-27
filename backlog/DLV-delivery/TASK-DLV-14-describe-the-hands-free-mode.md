---
id: TASK-DLV-14
type: task
title: Describe the hands-free mode in the guides
epic: EP-DLV
source_reqs: [DLV-R94]
blocked_by: [TASK-DLV-16, SPK-DLV-09, SPK-DLV-10]
owner: Ianick Noejovich
assignee_type: either
status: ready
refined: 2026-12-27
---

Make the contributing guide and the agents guide say how to run `/deliver all hands-free` and what holds when it runs unattended. The product is `template/` and `guide/`; the root copy of `CONTRIBUTING.md` follows through `init.py update`.

## Acceptance criteria

- AC1: `template/CONTRIBUTING.md`, in section 4 "Running it", keeps its existing unattended bullet (for plain `/deliver all`) and gains a bullet that gives `timeout <seconds> claude -p "/deliver all hands-free" --permission-mode bypassPermissions --max-budget-usd <amount>`.
- AC2: That bullet says, citing Claude Code's documentation (the page by name and the date the deliverer read it; if the documentation cannot be read at delivery, the deliverer stops and asks), that a bypass-permissions run belongs on an isolated, non-root machine; that statement is advice from the documentation, not a finding. It says that host branch protection is what holds, as this project's own position and not as the documentation's. It lists point by point what the Findings of SPK-DLV-09 and SPK-DLV-10 verified and what they did not (a probe with no conclusion is listed as not verified), with the Claude Code version and the conditions each verified point was observed under (the sandbox opt-in, a fake `gh`, a non-root container, the timeout, the budget and the output format), and says plainly where a probe's call passed that the guard should have denied, or that none did. Apart from those two statements, what it says about the guard or about bypass permissions rests on the Findings, and what it says about what the mode does rests on the delivered playbook section, skill and agent text.
- AC3: `guide/agents.md`, in its "Claude Code (recommended)" section next to the "Unattended machines" and "Headless runs" bullets, gives the identical command and every statement and point of AC2, the wording free.
- AC4: Neither whole file contains an ID of this repository's backlog or requirements. That is checked by searching both for an epic code of this repository (`CONF`, `DEF`, `DLV`, `GRD`, `HOST`, `INST`) followed by `-` and a digit or by `-R` and a digit (this finds `TASK-DLV-14`, `DEC-GRD-09`, `US-HOST-16` and `DLV-R94`) and for `EP-` followed by an epic code; a new epic's code is added to the list when the epic is made. The `US-PAY-03` examples in `template/CONTRIBUTING.md` stay (`PAY` is no epic code here), and the description "`DEC-…` mentions exist" does not match.
- AC5: `CHANGELOG.md` has an Unreleased "Added" entry for the mode (it does not claim that `deliver.py status` lists parked tickets, and claims nothing the Findings of the two spikes and the delivered tickets do not show) and, in the existing "Migration notes", the line "Hands-free mode: none, it runs only when asked for by name, as `/deliver all hands-free`."
- AC6: The root `CONTRIBUTING.md` and `kitchen.lock` follow the template after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-26, restructured 2026-12-27 (decision log, "The hands-free drafts are restructured", "The hands-free drafts are reviewed again" and "The hands-free drafts are reviewed a third time"). An untestable task: the final review verifies each criterion by reading the files. The changelog entry, which is this project's own, may cite IDs; the installed texts may not (AC4). AC2 is compound and is checked clause by clause. AC5 and AC6 are this project's practice (AGENTS.md "Document everything" and the installed-copy rule), not a requirement; the owner accepted them on 2026-12-27 (decision log, "The hands-free drafts are reviewed a third time"). AC2 follows DLV-R94, which superseded DLV-R87 on 2026-12-27 and added the verified list, the conditions and the plain statement of a passed call.
- It waits for SPK-DLV-09 and SPK-DLV-10, and AC2 is not met until their Findings exist, so that it states findings, not guesses. The Claude Code facts known so far come from a reading of code.claude.com on 2026-12-26 and were not run here: subagents inherit the main conversation's bypass mode; the docs advise isolated environments and refuse the mode for root; whether PreToolUse hooks run under bypass and whether `env` in `.claude/settings.local.json` reaches a hook are not documented.
- `guide/workflow.md` is not changed: DLV-R94 names only `CONTRIBUTING.md` and `guide/agents.md`.
- The root copy changes only through `init.py update`, never by hand.

## Open questions

- If a spike's Findings show that the guard did not hold under bypass, what do the guides say, and does AC1 still give the command? SPK-DLV-10 files a DEC for it and adds it to this ticket's `blocked_by`. Until decided: this task is not started.
- None. The owner is named in the front matter.
