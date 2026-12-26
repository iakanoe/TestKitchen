---
id: TASK-DLV-14
type: task
title: Describe the hands-free mode
epic: EP-DLV
source_reqs: [DLV-R81, DLV-R82, DLV-R83, DLV-R84, DLV-R85, DLV-R87]
blocked_by: [US-DLV-49, US-DLV-50]
owner: TBD
assignee_type: either
status: draft
---

Make the texts that agents and people read say what `/deliver all hands-free` does. The product is `template/`; the root copies follow through `init.py update`.

## Acceptance criteria

- AC1: `template/playbooks/deliver.md` has a "Hands-free" section that states DLV-R81 to DLV-R85, including how a person frees a parked ticket, and its headless paragraph says that being headless alone does not start the mode.
- AC2: `template/claude/skills/deliver/SKILL.md` accepts the argument `hands-free`, never asks a question under it, and says the caller bounds the run with a budget and a timeout because `--max-turns` counted only the main agent's turns in SPK-DLV-04.
- AC3: `template/claude/agents/ticket-deliverer.md` says how a helper started by the hands-free request parks its ticket (DLV-R82), and that it never waits.
- AC4: `template/CONTRIBUTING.md` and `guide/agents.md` give the hands-free command, say a bypass-permissions run belongs on an isolated, non-root machine, say that host branch protection is what holds, and list what is not verified (SPK-DLV-09), as DLV-R87 says; `guide/workflow.md` mentions the mode where it describes `/deliver all`.
- AC5: `CHANGELOG.md` has an entry under Unreleased for the new mode, with a migration note.

## Notes

- Defined 2026-12-26 (decision log, "The hands-free deliver mode is defined"). An untestable task: the final review verifies each criterion by reading the files.
- The root copies (`playbooks/`, `.claude/`, `CONTRIBUTING.md`) change only through `init.py update`, never by hand.
- The Claude Code facts below come from a reading of code.claude.com on 2026-12-26 and were not run here: subagents inherit the main conversation's bypass mode; the docs advise isolated environments and refuse the mode for root; whether PreToolUse hooks run under bypass and whether `env` in `.claude/settings.local.json` reaches a hook are not documented. The texts must not claim what SPK-DLV-09 has not shown.

## Open questions

- Who owns this ticket?
