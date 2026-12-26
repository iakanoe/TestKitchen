---
id: TASK-DEF-11
type: task
title: Tell the skills and guides about the question check
epic: EP-DEF
source_reqs: [DEF-R61]
blocked_by: [US-DEF-39]
owner: TBD
assignee_type: either
status: draft
---

Make the texts that agents and people read say what the question check enforces. The product is `template/`; the root copies follow through `init.py update`.

## Acceptance criteria

- AC1: `template/claude/skills/define/SKILL.md` and `template/claude/skills/deliver/SKILL.md` each say that every option's description holds `For:` then `Against:`, and that the header `Checkpoint` is only for a question with nothing to choose between (an approval, a location, or a credential).
- AC2: `template/playbooks/define.md`, "Checkpoints", says that a yes on text to be written is asked with For and Against lines, as `playbooks/deliver.md`, "Stop and ask", says of a yes on a drafted change, and that the header `Checkpoint` is only for a question with nothing to choose between.
- AC3: `template/CONTRIBUTING.md`, section 2, has a row for the question check and what enforces it, and `guide/define.md`, "How it asks", says what the hook checks.

## Notes

- A skill, a playbook and a guide are prose, so no test can fail on them: the final review verifies each criterion by reading the files, as for TASK-DLV-11.

## Open questions

- None.
