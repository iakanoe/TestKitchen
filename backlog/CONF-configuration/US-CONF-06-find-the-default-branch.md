---
id: US-CONF-06
type: story
title: Find the default branch
epic: EP-CONF
source_reqs: [CONF-R10]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
adopted: true
---

As a project maintainer, I want the default branch found without any setting, so that the gates compare against the branch the project really merges into.

## Acceptance criteria

- AC1: (removed 2026-12-14, replaced by US-CONF-20)
- AC2: (removed 2026-12-14, replaced by US-CONF-20)
- AC3: (removed 2026-12-14, replaced by US-CONF-20)
- AC4: (removed 2026-12-14, replaced by US-CONF-20)

## Notes

`guide/configuration.md` states the order as `origin/HEAD`, else `main`, else `master`; the code also accepts local branches of those names.

## Open questions

- None. Adopted behavior, recorded as the code does it now; a person confirms the requirements.
