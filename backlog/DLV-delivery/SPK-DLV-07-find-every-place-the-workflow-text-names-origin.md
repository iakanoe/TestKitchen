---
id: SPK-DLV-07
type: spike
title: Find every place the workflow text names origin
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

## Goal

List every place in the workflow's own text (the playbooks, the guide, the skills and agent files, the CI and change-request templates, the `AGENTS.md` and `CONTRIBUTING.md` templates), in the messages of the guard and the scripts, and in live criteria of done tickets that names `origin` as the git remote, so that stories can make them follow `kitchen.yml`'s `remote` (CONF-R30).

## Context

- DEC-CONF-04 was decided as option (b) on 2026-12-04: an optional `remote` key, default `origin`. Its Context says the requirements were searched, not DLV, and the DLV-side text was not searched.
- Found at the ticket reviews of US-DLV-46 and US-GRD-20 (2026-12-04 and 2026-12-10): `template/playbooks/deliver.md` names `origin` in its commands (the fetch and pull in step 1, `git push -u origin <branch>` in step 5, the fetch and merge in step 8, and others), `template/playbooks/review.md` names `origin/<default>`, and three live criteria name it: US-DLV-01/AC4 ("pushed to origin"), US-DLV-23/AC2 ("fetches origin"), and US-DLV-26/AC2 ("fetches and merges `origin/<default>`").
- The guard's own messages name `origin` too (the push help, the force-push ask, the `glab mr create --push` text); US-GRD-20 leaves them out.
- With `remote: upstream`, an agent that follows the playbooks runs `git push -u origin <branch>`, which the guard denies (GRD-R41), so the text and the guard disagree until a story fixes it.
- The root copies of the framework files (`playbooks/`, `CONTRIBUTING.md`, `scripts/`, `.claude/`) are an installed release and change only through `init.py update` from `template/` (see `AGENTS.md`, "This project"). `guide/` exists only at the repository root and is edited directly, so the follow-ups differ by route.
- Deliberately not replaced: the installer detects the host from `origin` at install (INST-R38, unchanged, DEC-CONF-04's Outcome), so US-INST-29/AC1 and AC5, US-INST-16/AC1, `guide/hosts.md`, `guide/install.md`, and `AGENT-INSTALL.md` may name `origin` for that reason.
- US-DLV-46 covers the delivery scripts and `status`; US-GRD-20 covers the guard's rules; US-HOST-15, US-DEF-36, US-CONF-20, and US-INST-30 cover the rest of the code. None covers this text.

## Done when

- The search is a recorded `grep -rn origin` over `template/`, `guide/`, `docs/`, `backlog/`, and the root framework files, and the findings give each hit as a file and line with the tree it belongs to (`template/` or the root copy), including "none" for the skills, agents, CI templates, change-request templates, and `AGENTS.md.tmpl` if that is what the search finds.
- The findings list each place, grouped by whether it is a command an agent runs, a statement of behavior, a message, or an example.
- For each live criterion of a done ticket that names `origin`, the findings name it with its disposition: replaced by a story (give the ID), kept because the installer keeps `origin` (INST-R38), or uncovered. The ticket's `source_reqs` are named, and the findings say whether the requirement's own text names `origin` or CONF-R32 already covers it.
- The findings say which places would need a requirement change in `docs/` before a story can be written.
- Each follow-up is filed as a draft story, task, or decision, never decided here, and the findings name each one. Changes outside this ticket are limited to those drafts, this ticket's delivery record, and the epic's `## Open` line.

## Findings

