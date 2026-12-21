---
id: TASK-CONF-04
type: task
title: Describe the remote setting as every reader uses it
epic: EP-CONF
source_reqs: [CONF-R34]
blocked_by: [US-DLV-46, US-DEF-36, US-GRD-20, US-INST-30]
owner: TBD
assignee_type: either
status: draft
---

Once the remote stories ship, three texts still describe the `remote` setting as unread or partly read. Make them say what the code and the guide's readers do then.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`. Line numbers are those of SPK-DLV-07 (2026-12-21).

- AC1: The comment on `Config.remote` in `template/scripts/kitchen_lib.py` (line 235) no longer says the scripts and the guard read the field "in later stories", and says which readers use it.
- AC2: The docstring of `Host.remote` in `template/scripts/hosts.py` (line 122) no longer says `backlog_check.py` builds a host with no configuration, once US-DEF-36 changes that, and still says that a host built with no configuration reads `origin`, as a configuration with no `remote` key does.
- AC3: The `remote` row of `guide/configuration.md` (line 42) no longer says the scripts, the guard, and `doctor` "start using it as their stories ship"; it lists the readers as built (and, with INST-R42, that `doctor` reads no remote to choose the host), edited in place.

## Notes

- Found by SPK-DLV-07 (Findings). Each text is true today and goes stale when the stories it waits for ship, so this task waits for them. It is a task with no tagged tests: the criteria are shown by the changed lines and the reviewer.
- The route is `template/scripts/` plus `init.py update` for the root copies (AC1, AC2), and `guide/` in place (AC3). No requirement changes.
- US-DLV-46 and US-DEF-36 update the docstrings and messages of `deliver.py` and `backlog_check.py` that name `origin`; this task leaves them alone. The guard's comments are in US-GRD-22.
- The changed texts are comments and one guide row, with no behavior change, so the delivery adds no `CHANGELOG.md` line unless a person asks for one.

## Open questions

- None. The three texts are named by SPK-DLV-07, and CONF-R34 says which readers the setting has.
