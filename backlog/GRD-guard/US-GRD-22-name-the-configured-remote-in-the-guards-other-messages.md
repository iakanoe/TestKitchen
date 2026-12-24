---
id: US-GRD-22
type: story
title: Name the configured remote in the guard's other messages and comments
epic: EP-GRD
source_reqs: [CONF-R34, GRD-R39, GRD-R46]
blocked_by: [US-GRD-20]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-24
---

As a project owner whose git remote is not named `origin`, I want every guard message that tells an agent how to push to name the configured remote, so that the command a message suggests is one the guard allows.

## Acceptance criteria

Settled with the person at refinement (2026-12-23). The criteria are derived from the first sentence of CONF-R34 ("Wherever the workflow names a git remote, it means the configured remote"), as US-GRD-20's are; the requirements cited do not mention message text.

- AC1: Given a force push through the configured remote, when it runs, then the guard asks, and the reason names `<remote>` as the remote whose branch is rewritten, and no other remote. `<remote>` is the configured remote (CONF-R30).
- AC2: Given `glab mr create --push`, `glab mr create --fill`, `gh repo sync <repository>`, `gh repo sync --force`, or a host API call that merges, moves, or deletes a branch, when the guard refuses it with a message, then the message names `git push [-u] <remote> <branch>` as the push to use, and no other remote.
- AC3: Given no `remote` key, when any of those runs, then the message reads as it does today, with `origin`.
- AC4: Given a project that does not load, so the guard cannot know the remote, when the guard refuses a call of AC2 with its message, then the message names `origin`, as the help line of US-GRD-20 does.
- AC5: Given a comment or docstring of `template/claude/hooks/guard.py` that names `origin` as the remote (the comment on `TIMEOUT`, and the docstring of the `glab` check that says a push is only `git push [-u] origin <branch>`), or the `CHANGELOG.md` sentence that says a forced push's ask still names `origin`, when this story is delivered, then each names the configured remote instead.
- AC6: Given this story is delivered, when `init.py update --source .` has run, then the root `.claude/hooks/guard.py` equals the `template/` file.

## Notes

- Found by SPK-DLV-07 (Findings). US-GRD-20 covers the push denial, the help line every denial prints, and the push rules, and says the force-push ask and the `glab mr create --push` text are listed by the spike; the `glab mr create --fill` text, the `gh repo sync` text, and the host-API-merge text are the same kind. Find them in `template/claude/hooks/guard.py` by searching for `origin` in its messages; line numbers drift.
- No frozen test pins these texts (searched in `tests/`), so the delivery adds its own, and nothing is replaced. No live criterion of a done ticket names them.
- What a delivery updates (AC5): the guard's comments and docstrings that still name `origin` as the remote (the comment on `TIMEOUT` that says the merge gate fetches `origin`, when `gate merge` has fetched the configured remote since US-DLV-46, so it says "the configured remote", and the docstring of the `glab` check that says a push is only `git push [-u] origin <branch>`), and the `CHANGELOG.md` sentence that says a forced push's ask still names `origin`; the delivery edits that sentence and adds no new `## Unreleased` entry. The comments that stay true, because the guard keeps refusing an `origin/` prefix (GRD-R47) or counts `remote.origin.push=…` as an alias, are left alone. `guide/agents.md`, line 22 (the push rule), was updated by US-GRD-20. The route is `template/claude/hooks/guard.py` plus `init.py update` for the root copy `.claude/hooks/guard.py`.
- US-GRD-20 made the help line a function, `help_line()`, that names the configured remote and `origin` when the guard cannot know it (a load failure, US-GRD-21/AC3); the messages of this story can use it, which is what AC4 asks for. The person chose on 2026-12-23 that these messages say `origin` in that case too. AC4 covers each message of AC2, because the second ticket review (2026-12-24) ran the guard on a project that does not load and found that `glab mr create --push`, `--fill`, `gh repo sync`, and an API call on a ref reach their own refusal text, which names `origin`; only a call whose text holds a standalone `merge` or `push` word (a merge endpoint, say) is denied with the load error first (US-GRD-21/AC3). The force-push ask of AC1 cannot show on a project that does not load, so AC4 does not cover it. A delivery may test each listed command on its own.
- The `CHANGELOG.md` sentence of the guard's fetch and pull entry that says the other denials keep `origin` "until US-GRD-20 ships" is TASK-CONF-04's (its AC4), not this story's.

## Open questions

- None. The person decided on 2026-12-23 that the messages name `origin` when the guard cannot know the remote (AC4).
