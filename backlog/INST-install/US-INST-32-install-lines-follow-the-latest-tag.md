---
id: US-INST-32
type: story
title: Install lines follow the latest tag
epic: EP-INST
source_reqs: [INST-R46]
blocked_by: [TASK-INST-05]
owner: TBD
assignee_type: either
status: draft
replaces: [US-INST-23/AC1, US-INST-23/AC3]
---

As a developer evaluating Test Kitchen, I want the install commands in the documentation to always install the newest release, so that I never copy a line that points to an old version.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. AC1 and AC2 each restate in full the criterion of US-INST-23 they replace, with `latest` in place of the version.

- AC1: Given `README.md`, when a person reads its Install section, then it gives the one-liner for the tag `latest` with how to add `--dry-run`, the clone-then-run commands for `latest`, and a copyable agent prompt pointing to `AGENT-INSTALL.md` at `latest`, and says that `init.py` is not copied into the project and how to run `doctor`.
- AC2: Given `guide/install.md`, when a person reads it, then it explains the lock's fields, the update outcome per file, the doctor checks with the guard hook block to restore, the files the release installs, and how to remove Test Kitchen by hand.
- AC3: Given `guide/install.md`, when a person wants a fixed release, then it shows `--version vX.Y.Z` and the one-liner with `vX.Y.Z` in its URL.
- AC4: Given `AGENT-INSTALL.md`, when an agent follows it, then its one-liner and its clone command name `latest` and no version number.
- AC5: Given `README.md`, `AGENT-INSTALL.md`, and `guide/install.md`, when `tests/test_release.py` runs, then it fails while an install command in them names a version number instead of `latest`, the fixed-release examples of AC3 excepted.

## Notes

- Decided by the owner on 2026-12-24 (DEC-INST-05, decision-log entry "Install lines follow a moving latest tag"): only the install commands follow `latest`; every other link in the shipped files, the `kitchen.yml` comment of an installed project, and the `init.py` docstring and update hints stay pinned to the version, so they match the code they describe. `tests/test_release.py` keeps checking those.
- The tag `latest` must exist before this story merges: `README.md` would otherwise point at a URL that returns 404. That is why it is blocked by TASK-INST-05, whose AC4 creates the tag.
- The replaced criteria are US-INST-23/AC1 and AC3. US-INST-23/AC2 (every flag, and the other documentation contents) is not replaced.
- GitHub serves raw files with `max-age=300` (checked 2026-12-24): a moved `latest` can take up to five minutes to show.
- `README.md` is also the subject of TASK-INST-04 (a diagram, and proposed badges); the Install section is this story's.
- AC1 to AC4 are documentation a test can read; AC5 changes a test file and needs a failing test first (it fails against today's pinned lines).

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
