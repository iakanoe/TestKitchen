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

List every place in the workflow's own text (the playbooks, the guide, the skills and agent files, the CI and change-request templates, the `AGENTS.md` and `CONTRIBUTING.md` templates) and in live criteria of done tickets that names `origin` as the git remote, so that a story can make them follow `kitchen.yml`'s `remote` (CONF-R30).

## Context

- DEC-CONF-04 was decided as option (b) on 2026-12-04: an optional `remote` key, default `origin`. Its Context says the requirements were searched, not DLV, and the DLV-side text was not searched.
- Found at the ticket reviews of US-DLV-46 and US-GRD-20 (2026-12-04): `template/playbooks/deliver.md` names `origin` in its commands (the fetch and pull in step 1, `git push -u origin <branch>` in step 5, the fetch and merge in step 8, and others), `template/playbooks/review.md` names `origin/<default>`, and three live criteria name it: US-DLV-01/AC4 ("pushed to origin"), US-DLV-23/AC2 ("fetches origin"), and US-DLV-26/AC2 ("fetches and merges `origin/<default>`").
- With `remote: upstream`, an agent that follows the playbooks runs `git push -u origin <branch>`, which the guard denies (GRD-R41), so the text and the guard disagree until a story fixes it.
- The root copies of the framework files are an installed release and change only through `init.py update` from `template/` (see `AGENTS.md`, "This project").
- US-DLV-46 covers the delivery scripts and `status`; US-GRD-20 covers the guard. Neither covers this text.

## Done when

- The findings list each place by file and line, grouped by whether it is a command an agent runs, a statement of behavior, or an example.
- For each live criterion of a done ticket that names `origin`, the findings name it and the requirement it cites.
- The findings say which of the places would need a requirement change in `docs/` before a story can be written, and propose, as drafts, the stories or tasks that follow. A proposal is never decided here.
- Nothing is changed outside this ticket.

## Findings

