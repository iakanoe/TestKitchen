---
id: TASK-DLV-16
type: task
title: Tell the deliver skill and the helper agent about hands-free
epic: EP-DLV
source_reqs: [DLV-R81, DLV-R82, DLV-R88, DLV-R89]
blocked_by: [TASK-DLV-15]
owner: TBD
assignee_type: either
status: draft
---

Change the `/deliver` skill and the `ticket-deliverer` agent so that Claude Code runs `/deliver all hands-free` as the playbook's "Hands-free" section says (TASK-DLV-15). The product is `template/`; the root copies follow through `init.py update`.

## Acceptance criteria

- AC1: `template/claude/skills/deliver/SKILL.md` accepts the argument `hands-free` after `all` only. Under it the skill never asks a question (it does not use AskUserQuestion) and never resumes a subagent, starts each helper with the hands-free request word for word, and parks a step the guard hands back. It says the caller bounds the run with a budget and a timeout.
- AC2: The skill points to the playbook's "Hands-free" section for the rest and restates none of it.
- AC3: `template/claude/agents/ticket-deliverer.md` says that a helper started by the hands-free request parks or halts as the playbook says and never waits, and keeps its rules for a helper started by the plain request.
- AC4: The root `.claude/skills/deliver/SKILL.md` and `.claude/agents/ticket-deliverer.md` equal the templates after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-27 (decision log, "The hands-free drafts are restructured"). An untestable task: the final review verifies each criterion by reading the files. The texts cite no ticket or requirement ID of this repository.
- This is the skill and agent half of what TASK-DLV-03 did for `/deliver all`; the narrowing reading recorded in TASK-DLV-15 covers TASK-DLV-03 AC1, AC3 and AC5 here too.
- In one headless run a turn limit counted only the main agent's turns, so the texts name a budget and a timeout, not a turn limit, as the bound.
- The root copies change only through `init.py update`, never by hand.

## Open questions

- Who owns this ticket? A person sets the owner when the ticket is confirmed.
