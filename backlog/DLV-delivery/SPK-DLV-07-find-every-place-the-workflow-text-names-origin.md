---
id: SPK-DLV-07
type: spike
title: Find every place the workflow text names origin
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
---

## Goal

List every place that names `origin` as the git remote the workflow uses, in the workflow's own text (the playbooks, the guide, the skills and agent files, the CI and change-request templates, the `AGENTS.md` and `CONTRIBUTING.md` templates), in the messages, comments, docstrings, and code of the guard and the scripts, in tests, and in live criteria of done tickets, so that stories can make them follow `kitchen.yml`'s `remote` (CONF-R30). The spike is time-boxed to one pass of the search below and ends when its Findings are written and the follow-ups are filed.

## Context

- DEC-CONF-04 was decided as option (b) on 2026-12-04: an optional `remote` key, default `origin`. Its Context says the requirements were searched, not DLV, and the DLV-side text was not searched.
- Found at the ticket reviews of US-DLV-46 and US-GRD-20 (2026-12-04 and 2026-12-10), as examples and not a full list: `template/playbooks/deliver.md` names `origin` in its commands (a fetch in its commands part, the pull in step 1, `git push -u origin <branch>` in step 5, the fetch and merge in step 8, and others), `template/playbooks/review.md` names `origin/<default>`, and three live criteria of done tickets name it: US-DLV-01/AC4 ("pushed to origin"), US-DLV-23/AC2 ("fetches origin"), and US-DLV-26/AC2 ("fetches and merges `origin/<default>`"). Also expected: `template/playbooks/define.md` (the `--refine` branch check), `template/CONTRIBUTING.md` and `guide/agents.md` (the guard's push rule), a live criterion US-DLV-33/AC1 that names the diff range `origin/<default>...HEAD` with no replacing story, and history that stays as written (`CHANGELOG.md`, delivery records, the decision log, the approved spec). `AGENTS.md` at the root names a bare local `origin` as a test fixture.
- The guard's own texts name `origin` too: messages (the push help, the force-push ask, the `glab mr create --push` text), comments and docstrings, and code that hard-codes the name (its branch pattern, its remote check, the `remote.origin.push` setting). US-GRD-20 covers the push denial message, the help text, and the push rules (US-GRD-21 the fetch and pull rules); no story covers the guard's comments and docstrings.
- Code outside the guard hard-codes it too: `git ls-remote --heads origin` in `hosts.py` (US-HOST-15), the lookups of `deliver.py` (US-DLV-46, US-CONF-20), and `backlog_check.py` (US-DEF-36).
- With `remote: upstream`, an agent that follows the playbooks runs `git push -u origin <branch>`, which the guard denies (GRD-R46), so the text and the guard disagree until a story fixes it.
- The root copies of the framework files (`playbooks/`, `CONTRIBUTING.md`, `scripts/`, `.claude/`) are an installed release and change only through `init.py update` from `template/` (see `AGENTS.md`, "This project"). `guide/` exists only at the repository root and is edited directly, so the follow-ups differ by route.
- Deliberately kept: the installer detects the host from `origin` at install (INST-R38, unchanged, DEC-CONF-04's Outcome). The lines of `guide/hosts.md`, `guide/install.md`, `guide/configuration.md`, and `AGENT-INSTALL.md` that describe that detection are exempt by line, not by file; the other `origin` lines of those pages describe the gates, the guard, the default branch, or the pushed branches, and belong to the stories named below.
- Already owned: US-DLV-46 covers the delivery scripts and `status` (and `guide/hosts.md` line 42), US-HOST-15 covers the pushed branches (and `guide/hosts.md` line 38), US-CONF-20 covers the default-branch lookup (and `guide/configuration.md` line 72), US-GRD-20 and US-GRD-21 cover the guard's rules, US-DEF-36 covers `--refine`, and US-INST-30 covers `doctor`. None covers the playbook text or the rest listed above.

## Done when

- The search is `grep -rniw origin` (whole word, any case) over `template/`, `guide/`, `docs/`, `backlog/`, `tests/`, `examples/`, `tools/`, `init.py`, `README.md`, `CHANGELOG.md`, `AGENTS.md`, `AGENT-INSTALL.md`, and the root framework files. The findings record the command and a count per file, give each hit in `template/`, `guide/`, `init.py`, and the root files as a file and line with the tree it belongs to (a `template/` and root pair that is identical is listed once with its mapping), and give `tests/` and `backlog/` hits per file with a count and what they pin. Where the search finds nothing (the skills, agents, CI templates, change-request templates, `AGENTS.md.tmpl`), the findings say "none".
- The findings group the hits as: a command an agent runs, a statement of behavior, a message the guard or a script prints, a comment or docstring, code that hard-codes the remote (with the owning story), a test or fixture, an example, and history left as written (delivery records, the decision log, the approved spec, superseded requirements, removed criteria, `CHANGELOG.md`).
- Every live criterion of a done ticket that names `origin` is listed with one disposition: replaced by a story (the criterion is named in that story's `replaces:`; give the ID), kept because the installer detects the host from `origin` (INST-R38), not the workflow's remote (a fixture that contrasts `origin` with the configured remote, or a statement that `host` is never read from the URL), or uncovered. For each uncovered one, the findings name the ticket's `source_reqs`, say whether the requirement's own text names `origin` or CONF-R34 already covers it, and say which places need a requirement change in `docs/` (a person decides it).
- Each follow-up is filed as a draft story, task, or decision, never decided here, and the findings name each one and its route (`template/` plus `init.py update`, or `guide/` in place). The findings also list the frozen tests that pin `origin` text and that a follow-up must change. Changes outside this ticket are limited to those drafts, this ticket's delivery record, and the `## Open` line of this epic and of each epic that gets a follow-up. When the Findings are written, the ticket is `done` and leaves the epic's `## Open` line.

## Findings

