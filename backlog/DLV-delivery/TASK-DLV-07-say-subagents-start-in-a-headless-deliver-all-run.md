---
id: TASK-DLV-07
type: task
title: Say that subagents start in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

Two texts say that starting the `ticket-deliverer` subagent in an unattended `claude -p "/deliver all"` run was not verified, and that it may need an extra allow. SPK-DLV-04 ran it (Claude Code 2.1.332, `--permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(python3 scripts/*)"`) and the subagent started without one. Update both texts to say what the run showed, and no more than it showed.

## Acceptance criteria

- AC1: `template/CONTRIBUTING.md`, in the unattended bullet, no longer says the start "has not been verified in a headless run" or that the listed tools "may need an allow for the subagent tool as well"; it says a headless run with `--allowedTools` listing only `Bash(git *)` and `Bash(python3 scripts/*)` started the subagent (SPK-DLV-04, 2026-12-03), and still says a run that stops with a report that a subagent could not be started is a stop to read, not a fault in the command.
- AC2: The `CHANGELOG.md` migration note of TASK-DLV-03 is corrected the same way: it says the start was seen to work in a headless run, and no longer says it "was not verified" or tells the person to add an allow for the subagent tool.
- AC3: Neither text claims more than the spike found: nothing says unattended delivery works in general, and each points to SPK-DLV-06 for what is still unverified (host calls, test tools).

## Notes

- The root `CONTRIBUTING.md` changes only through `init.py update` from `template/CONTRIBUTING.md`; the `CHANGELOG.md` is edited in place.
- A released `CHANGELOG.md` section is history: if TASK-DLV-03's note is already in a released version's section, add a correcting line under Unreleased instead of rewriting it.
- Filed by SPK-DLV-04, which required it whatever its outcome.

## Open questions

- None.
