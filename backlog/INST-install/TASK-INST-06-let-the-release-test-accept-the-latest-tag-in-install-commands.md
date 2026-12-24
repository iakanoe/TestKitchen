---
id: TASK-INST-06
type: task
title: Let the release test accept the latest tag in install commands
epic: EP-INST
source_reqs: [INST-R49]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Change the scan of install commands in `tests/test_release.py` so that an install command naming the tag `latest` passes, while the other links keep being checked against the version in `init.py`. Split from US-INST-32 at its refinement on 2026-12-24 (decision-log entry "Release tickets are refined again"), because a change to a test file is technical work and `backlog/README.md` puts it in a task. It is delivered before US-INST-32, which changes the three files the scan reads.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`. An install command is as US-INST-32/AC4 defines it.

- AC1: Given `README.md`, `AGENT-INSTALL.md`, and `guide/install.md`, when `tests/test_release.py` runs, then an install command passes when it names `latest` or the version in `init.py`, and fails when it names `main`, a commit, or any other version; the section of `guide/install.md` headed `Install a fixed release` is excepted, and every link that is not an install command is still checked against the version in `init.py`.

## Notes

- Why not strict `latest` only: until US-INST-32 changes the files, they pin the version, so a strict scan would fail `deliver.py check` on `main`. US-INST-32's own tests are strict and read the three files. After both are delivered, the scan's allowance for the version stays only for the `update` and `doctor` lines that are not install commands.
- The scan needs a root parameter so a test can run it on a temporary tree; the plan names the function. A test where an install command names `latest` fails today, which is the failing test of AC1.
- TASK-DLV-10 AC2 also edits `tests/test_release.py` and is blocked by US-INST-32, so it follows this task.
- How the criterion is shown: a test, tagged with `TASK-INST-06/AC1`.

## Open questions

- None.
