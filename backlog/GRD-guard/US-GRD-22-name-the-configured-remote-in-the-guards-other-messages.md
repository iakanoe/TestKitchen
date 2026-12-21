---
id: US-GRD-22
type: story
title: Name the configured remote in the guard's other messages and comments
epic: EP-GRD
source_reqs: [CONF-R34, GRD-R39, GRD-R46]
blocked_by: [US-GRD-20]
owner: TBD
assignee_type: either
status: draft
---

As a project owner whose git remote is not named `origin`, I want every guard message that tells an agent how to push to name the configured remote, so that the command a message suggests is one the guard allows.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`.

- AC1: Given a force push through the configured remote, when it runs, then the guard asks, and the reason says the force push rewrites the branch on `<remote>`, not `origin`. `<remote>` is the configured remote (CONF-R30).
- AC2: Given `glab mr create --push`, `glab mr create --fill`, `gh repo sync <repository>`, or a host API call that merges, moves, or deletes a branch, when it runs, then the guard's refusal names `git push [-u] <remote> <branch>` as the push to use.
- AC3: Given no `remote` key, when any of those runs, then the message reads as it does today, with `origin`.

## Notes

- Found by SPK-DLV-07 (Findings). US-GRD-20 covers the push denial, the help line every denial prints, and the push rules, and says the force-push ask and the `glab mr create --push` text are listed by the spike; the `glab mr create --fill` text, the `gh repo sync` text, and the host-API-merge text are the same kind (`template/claude/hooks/guard.py` lines 584, 1296, 1300, 1336, and 1344 on 2026-12-21).
- No frozen test pins these texts (searched in `tests/`), so the delivery adds its own, and nothing is replaced. No live criterion of a done ticket names them.
- What a delivery updates: the guard's comments and docstrings that name `origin` (lines 28, 30, 128, 308, and 1291 on 2026-12-21; line 308 says which denials keep `origin` in their help line and goes stale when US-GRD-20 ships; the comments at lines 412 and 1009 and the docstring at line 466 stay true, because the guard keeps refusing an `origin/` prefix, GRD-R47), `guide/agents.md` line 22 (the push rule, edited in place; its line 24 already names the configured remote), and `CHANGELOG.md`. The route is `template/claude/hooks/guard.py` plus `init.py update` for the root copy `.claude/hooks/guard.py`.
- US-GRD-20 was delivered on 2026-12-21 and already updated, because it changed the rule they state: the guard's module docstring (the push shape and the push settings, lines 28 to 30 before), the comment on the help line (line 308 before), and `guide/agents.md` line 22. What is left for this story is the rest of the list above: line 128, line 1291, the messages at lines 584, 1296, 1300, 1336, and 1344 before US-GRD-20 moved them (search for `origin` in the guard), and the `CHANGELOG.md` sentence that says a forced push's ask still names `origin`. US-GRD-20 made the help line a function, `help_line()`, that names the configured remote and `origin` when the guard cannot know it; the messages of this story can use it.
- When the guard cannot know the remote (a load failure, US-GRD-21/AC3), US-GRD-20 keeps `origin` in the help line; whether these messages do the same is the open question below.

## Open questions

- Do these messages keep `origin` when the guard cannot know the remote, as US-GRD-20's help line does? A person settles it at refinement; not yet settled.
