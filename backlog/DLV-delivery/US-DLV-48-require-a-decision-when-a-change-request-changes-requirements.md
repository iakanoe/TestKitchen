---
id: US-DLV-48
type: story
title: Require a decision when a change request changes requirements
epic: EP-DLV
source_reqs: [DLV-R80]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

As a person who merges change requests, I want `gate pr` to fail when requirement text changed and `## Decisions` says `None`, so that wording an agent wrote reaches me as a recorded decision.

## Acceptance criteria

- AC1: Given a change request that changes, between `--base` and `--head`, an `.md` file under `docs/requirements/` other than a `README.md`, and whose `## Decisions` section is the single bullet `None`, when `gate pr` runs, then it fails, naming the first such file and saying that a changed requirement is recorded as a decision with a `Log:` entry.
- AC2: Given the same change and a `## Decisions` section with at least one bullet, when `gate pr` runs, then this rule raises no failure.
- AC3: Given a change request that changes no such file, when `gate pr` runs, then this rule raises no failure, whatever `## Decisions` says.
- AC4: Given a ticket or a non-ticket change request, with the description from `--body-file` or from the record, when `gate pr` runs, then the rule applies alike.

## Notes

- `gate pr` already reads the branch's changes between the base and the head (`branch_changes` in `deliver.py`).
- A wording fix that keeps a requirement's meaning also needs a bullet; `playbooks/define.md` treats it as an edit, and the owner accepted this cost on 2026-12-26.

## Open questions

- None. The rule is fixed by DLV-R80.
