---
id: US-DEF-39
type: story
title: Deny a decision question without For and Against
epic: EP-DEF
source_reqs: [DEF-R59, DEF-R60]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a person who decides with an agent, I want a question whose options lack For and Against lines to be refused before it reaches me, so that I get both sides of every choice without relying on the agent remembering the decision format (DEF-R29, DEF-R50).

## Acceptance criteria

- AC1: Given the hook is registered, when an agent calls `AskUserQuestion` and the `description` of every option of every question not headed `Checkpoint` has `For:` followed later by `Against:`, then the hook allows the call and prints nothing.
- AC2: Given a call in which an option's `description` lacks `For:`, or has no `Against:` after it, when the hook runs, then it denies the call, and the reason names the question, the option, and the missing line.
- AC3: Given a question whose `header` is exactly `Checkpoint`, when its options have no `For:` or `Against:`, then the hook allows the call; a header spelled `checkpoint`, `Checkpoint ` or `Checkpoint:` gets no exemption.
- AC4: Given hook input that is not a JSON object, a `tool_input` whose `questions` is not a list of objects that each hold a list of option objects, or an error inside the hook, when the hook runs, then it denies the call.
- AC5: Given `template/claude/settings.json`, when it is read, then it registers a second PreToolUse entry with the matcher `AskUserQuestion` and the command `python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/question_check.py" || exit 2`, and the guard's own entry is unchanged.

## Notes

- Place and exemption decided by the owner on 2026-12-26 (decision log, "The question check is defined").
- Claude Code documents that a PreToolUse matcher can name `AskUserQuestion`, that the hook receives the `questions` array, and that a denial's reason is shown to the model; read on 2026-12-26 through a summarizing fetch, so check the wording against the live pages at delivery. Whether the hook fires under `claude -p` is not documented, and `AskUserQuestion` is unavailable there (the define skill, "Headless").
- `AskUserQuestion` is not available to a subagent (`ticket-deliverer.md`), so the hook acts in the main session.
- The hook reads only the options' text: it cannot see the brief in the message or whether what the lines say is true.

## Open questions

- None. The place and the exemption were decided on 2026-12-26.
