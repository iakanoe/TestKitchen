---
id: TASK-DLV-07
type: task
title: Say that subagents start in a headless deliver all run
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-03
---

Two texts say that starting the `ticket-deliverer` subagent in an unattended `claude -p "/deliver all"` run was not verified, and that it may need an extra allow. SPK-DLV-04 ran it (Claude Code 2.1.332, `--permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(python3 scripts/*)"`, a `host: manual` project) and the subagent started without one. Update both texts to say what the run showed, and no more than it showed.

## Acceptance criteria

- AC1: `template/CONTRIBUTING.md`, in the unattended bullet, no longer says the start "has not been verified in a headless run" or that the listed tools "may need an allow for the subagent tool as well". In plain words, with no ticket IDs (the file is installed into other projects), it says that one headless run (Claude Code 2.1.332, a `host: manual` project) with `--allowedTools` listing only `Bash(git *)` and `Bash(python3 scripts/*)` started the subagent, and that these are not verified: host CLI calls in the subagent, test tools (a test command outside `python3 scripts/*` was denied in that run), a ticket that needs a question, and resuming a subagent. It keeps one sentence saying that a run that cannot start a subagent stops with a report that says so.
- AC2: The `CHANGELOG.md` migration note of TASK-DLV-03 (under Unreleased) is corrected the same way: it says the start was seen to work in one headless run, with the same qualifiers and the same unverified list as AC1, and no longer says it "was not verified" or tells the person to add an allow for the subagent tool. It may cite SPK-DLV-04, SPK-DLV-05, and SPK-DLV-06.
- AC3: Neither text contains a sentence saying that unattended delivery works in general or needs no further allow, nor the old guess that the subagent tool "may need an allow". Each carries the whole unverified list of AC1, and the `CHANGELOG.md` note also points to SPK-DLV-06 for host calls and test tools and to SPK-DLV-05 for resuming a subagent.
- AC4: After delivery the root `CONTRIBUTING.md` equals `template/CONTRIBUTING.md` (through `init.py update --source .`, which also refreshes `kitchen.lock`), and `init.py doctor` passes.

## Notes

- The root `CONTRIBUTING.md` changes only through `init.py update` from `template/CONTRIBUTING.md`; the `CHANGELOG.md` is edited in place.
- TASK-DLV-03's migration note sits under Unreleased in `CHANGELOG.md`, so it is edited in place (it is not a released section).
- AC1 to AC3 are shown by reading both texts and by searching them for the removed phrases ("not been verified", "was not verified", "subagent tool"); AC4 is mechanical.
- Filed by SPK-DLV-04, which required it whatever its outcome. SPK-DLV-06 may later require a further correction of the same bullet (host calls, test tools); that is its own follow-up.

## Open questions

- None.
