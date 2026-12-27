---
id: TASK-DLV-16
type: task
title: Tell the deliver skill and the helper agent about hands-free
epic: EP-DLV
source_reqs: [DLV-R70, DLV-R81, DLV-R95, DLV-R93]
blocked_by: [TASK-DLV-17]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-27
---

Change the `/deliver` skill and the `ticket-deliverer` agent so that Claude Code runs `/deliver all hands-free` as the playbook's "Hands-free" section says (TASK-DLV-15 and TASK-DLV-17). The product is `template/`; the root copies follow through `init.py update`.

## Acceptance criteria

- AC1: `template/claude/skills/deliver/SKILL.md` accepts the argument `hands-free` only as `all hands-free`, with nothing after it (in its argument list, as a separate bullet that gives the argument and points to the section, in its `argument-hint` and in its `description`). In any other form (after a ticket ID or `next`, before `all`, alone, or followed by more arguments) it refuses, saying that `hands-free` follows `all` only.
- AC2: The skill has its own section "Under `/deliver all hands-free`", after "Under `/deliver all`", that states only this: it never uses AskUserQuestion and never resumes a subagent; it starts each helper with the hands-free request word for word and waits for each helper's return before starting the next (a subagent may start in the background); it never runs a step a guard handed back; the helper parks that step before the merge (ending with `RESULT: question`, the park's comment quoting the exact command or edit, why it was refused and the guard's reasons) and halts on it after the merge (ending with `RESULT: halt`), the sandbox opt-in `KITCHEN_GUARD_SANDBOX` not being required; it sets no limit of its own, the caller bounding the run with a budget and a timeout. For everything else it points to the playbook's "Hands-free" section and restates none of it. It cites no ID of this repository's backlog or requirements.
- AC3: The skill says in one sentence, at the top of "Under `/deliver all`", that the rest of the file (the `all` line of "Arguments", the bullets under "Under `/deliver all`", the "Questions" and "Hand-off" bullets and the "Headless" line of "Claude Code mechanics") describes `/deliver all` without `hands-free`; the section of AC2 is the one part this sentence does not cover.
- AC4: `template/claude/agents/ticket-deliverer.md` names both requests in its description, and its rule for when you are a helper covers both. A helper started by the hands-free request parks or halts as the playbook says, never waits and expects no resume. It puts, in the park comment for a step handed back before the merge, the exact command or edit, why it was refused and the guard's reasons; a step handed back after the merge halts. The bullet that has the main session resume a helper after a handed-back step applies to a helper started by the plain request only. It cites no ID of this repository's backlog or requirements.
- AC5: The root `.claude/skills/deliver/SKILL.md` and `.claude/agents/ticket-deliverer.md` equal the templates, and `kitchen.lock` is current, after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-27 (decision log, "The hands-free drafts are restructured", "The hands-free drafts are reviewed again" and "The hands-free drafts are reviewed a third time"). An untestable task: the final review verifies each criterion by reading the files. The texts cite no ticket or requirement ID of this repository. AC2 is checked clause by clause: the closed list is what the skill may state, and everything else is by pointer.
- This is the skill and agent half of what TASK-DLV-03 did for `/deliver all`. By the owner's reading of 2026-12-27, TASK-DLV-03 AC1, AC3 and AC5, US-DLV-23 AC3 and AC4, and US-DLV-37 AC4 describe `/deliver all` without `hands-free`; none is crossed out and no `replaces:` is listed (see TASK-DLV-15). AC3 rests on that reading and on DLV-R70's added sentence.
- The park comment's quote of a handed-back step carries TASK-DLV-03/AC5's plain-mode rule over to a park (decision log, "The hands-free drafts are reviewed a third time").
- In one headless run a turn limit counted only the main agent's turns, so the texts name a budget and a timeout, not a turn limit, as the bound.
- The root copies change only through `init.py update`, never by hand.

## Open questions

- None. The owner is named in the front matter.
