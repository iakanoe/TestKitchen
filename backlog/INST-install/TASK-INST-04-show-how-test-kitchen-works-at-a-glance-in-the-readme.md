---
id: TASK-INST-04
type: task
title: Show how Test Kitchen works at a glance in the README
epic: EP-INST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

Make `README.md` show the define, deliver, and review loop at a glance, with a Mermaid diagram or something similar, so a reader sees how Test Kitchen works before reading the guides. Asked for by the owner on 2026-12-23 ("a better readme with a mermaid graph or something"); what the README should show, and for whom, is not yet settled.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `README.md` shows the loop from definition to merge as a diagram that GitHub renders, with each step naming its playbook.
- AC2: `README.md` shows shields.io badges at its top.

## Notes

- AC2 was asked for by the owner on 2026-12-24 ("I want shields.io badges in the readme", for this task and not for the latest-tag change); which badges is not yet settled.
- A shields.io badge is an image loaded from a third-party host and carries no secret; a CI badge names the workflow file in `.github/workflows/` (`check.yml` or `ci.yml`), so it must name one that exists.

- `README.md` is scanned by `tests/test_release.py`, so every link in it pinned to a tag must name the version in `init.py`.
- The repository's rule against kitchen metaphors (anywhere except the name and the tagline) applies to the diagram and its text.
- This is documentation: no test can show it, so the final review verifies each criterion by reading the file.

## Open questions

- What should the README show, and for which reader? A person settles it at refinement; not yet settled.
- Which badges: the version, the CI status, the licence, or others? A person settles it at refinement; not yet settled. The Install section of `README.md` is not this task's: US-INST-32 changes it.
