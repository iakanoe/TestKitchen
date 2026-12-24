---
id: TASK-CONF-04
type: task
title: Describe the remote setting as every reader uses it
epic: EP-CONF
source_reqs: [CONF-R34, INST-R42, INST-R44]
blocked_by: [US-CONF-20, US-DLV-46, US-DEF-36, US-GRD-20, US-GRD-21, US-HOST-15, US-INST-30]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-24
---

Now that the remote stories have shipped, three texts and two `CHANGELOG.md` sentences still describe the `remote` setting as unread or partly read. Make them say what the code and the guide's readers do.

## Acceptance criteria

Settled with the person at refinement (2026-12-23). The readers to list are the ones the code has now: the default-branch lookup, the pushed branches, the delivery gates and `status`, `--refine`, and the guard's push, fetch, and pull rules (CONF-R34).

- AC1: The comment on `Config.remote` in `template/scripts/kitchen_lib.py` no longer says the scripts and the guard read the field "in later stories" or that "only the name is loaded and validated here"; it lists the readers named above.
- AC2: (removed 2026-12-23, already true: US-DEF-36 updated the docstring of `Host.remote` in `template/scripts/hosts.py`, which now says no script builds a host with no configuration and that such a host reads `origin`)
- AC3: The `remote` row of `guide/configuration.md` no longer says the scripts, the guard, and `doctor` "start using it as their stories ship"; it lists the readers named above, and says that `doctor` accepts and checks the setting but reads no git remote to choose the host (INST-R42, INST-R44), edited in place.
- AC4: Under `## Unreleased`, `CHANGELOG.md` no longer says that nothing reads the setting yet (the `remote` entry under Added), and the entry of the guard's fetch and pull rules no longer says that the other denials keep `origin` "until US-GRD-20 ships" nor that "a push still needs `origin` until then": both clauses are removed, and the entry says nothing about which remote the guard's other messages name (US-GRD-22's).
- AC5: The root `scripts/kitchen_lib.py` equals the `template/` file after `init.py update --source .`.

## Notes

- Found by SPK-DLV-07 (Findings), and re-read at refinement on 2026-12-23: the `Host.remote` docstring was already fixed by US-DEF-36 (hence AC2), and the two `CHANGELOG.md` sentences of AC4 were found by the ticket review. It is a task with no tagged tests: the criteria are shown by the changed lines and the final reviewer.
- The route is `template/scripts/` plus `init.py update` for the root copy (AC1), `guide/` in place (AC3), and `CHANGELOG.md` in place (AC4). No requirement changes.
- US-DLV-46 and US-DEF-36 updated the docstrings and messages of `deliver.py` and `backlog_check.py` that name `origin`; this task leaves them alone. The guard's comments and messages are in US-GRD-22, which also owns the `CHANGELOG.md` sentence that says a forced push's ask still names `origin`.
- The second ticket review (2026-12-24) found that the `CHANGELOG.md` sentence of AC4 has two stale clauses, not one, and that the true wording of the other denials depends on US-GRD-22, which is a draft: AC4 removes both clauses and leaves that wording to US-GRD-22, so the two tickets can be delivered in either order. The `blocked_by` list names every story whose reader AC1 and AC3 list.
- The texts are comments, one guide row, and two existing sentences, with no behavior change, so the delivery adds no new `CHANGELOG.md` entry unless a person asks for one.

## Open questions

- None. The texts are named in the criteria, and CONF-R34 says which readers the setting has.
