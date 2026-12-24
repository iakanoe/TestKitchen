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

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. AC1 restates in full US-INST-23/AC1 with `latest` in place of the version, and adds that the prompt and the sentences about the install commands name no version. AC2 restates in full US-INST-23/AC3, changes "the files v0.1.0 installs" to "the files an install writes", and adds that the list names the release it is for and says `latest` may install a newer one, because the guide no longer names one fixed release; that addition is what a test can see fail first.

- AC1: Given `README.md`, when a person reads its Install section, then it gives the one-liner for the tag `latest` with how to add `--dry-run`, the clone-then-run commands for `latest`, and a copyable agent prompt pointing to `AGENT-INSTALL.md` at `latest`, says that `init.py` is not copied into the project and how to run `doctor`, and names no Test Kitchen release number (`vX.Y.Z` or `X.Y.Z`; `python3 3.9` is not one) in the prompt or in the sentences of the Install section, none of which calls the one-liner "pinned", except on the `doctor` line, which stays pinned to the version (AC6).
- AC2: Given `guide/install.md`, when a person reads it, then it explains the lock's fields, the update outcome per file, the doctor checks with the guard hook block to restore, the files an install writes with the release the list is for (a sentence "For vX.Y.Z:" naming the `VERSION` of `init.py`) and a statement that `latest` may install a newer release, and how to remove Test Kitchen by hand.
- AC3: Given `guide/install.md`, when a person wants a fixed release, then a section headed `Install a fixed release` (running to the next heading of the same or a higher level) shows `--version vX.Y.Z` and the one-liner with `vX.Y.Z` in its URL, written with those letters as placeholders and no version number.
- AC4: Given `guide/install.md` and `AGENT-INSTALL.md`, when a person or an agent follows them, then every install command in them names `latest`, the fixed-release section of AC3 excepted; and in `AGENT-INSTALL.md` no sentence names a Test Kitchen release number (as in AC1) or calls a command "pinned". An install command is a line with a `raw.githubusercontent.com/…/init.py` URL that runs the installer without the `update` or `doctor` subcommand, a `git clone --branch` line, or the `github.com/…/blob/<ref>/AGENT-INSTALL.md` link of the agent prompt.
- AC5: Given `README.md`, `AGENT-INSTALL.md`, and `guide/install.md`, when `tests/test_release.py` runs, then it fails while an install command (as AC4 defines it) in them names a ref other than `latest`, the section headed `Install a fixed release` excepted.
- AC6: Given every shipped file, when `tests/test_release.py` runs, then it still fails while a link pinned to a tag, the `doctor` one-liners included, names a version other than `VERSION` in `init.py`; the lines of `guide/install.md` that show updating are excepted as they are today, and the install commands of AC5 are excepted because AC5 checks them instead (today the scan checks them against `VERSION`).

## Notes

- Decided by the owner on 2026-12-24 (DEC-INST-05, decision-log entry "Install lines follow a moving latest tag"): only the install commands follow `latest`; every other link in the shipped files, the `kitchen.yml` comment of an installed project, and the `init.py` docstring and update hints stay pinned to the version, so they match the code they describe. AC6 keeps `tests/test_release.py` checking those; it is INST-R46's last sentence.
- The `doctor` one-liners (`README.md`, `guide/install.md`) stay pinned and are checked today. The `update` lines of `guide/install.md` are skipped by a blanket rule on any line containing "update" (`tests/test_release.py`, "shows updating to a later release on purpose"); AC6 keeps that skip as it is, and the delivery changes it only if the plan finds it hides an install command. They are not the install commands INST-R46 lists (the one-liner, clone then run, and the agent prompt); a person who wants them on `latest` too files a change. The bare `… | python3 - update --yes` and `… | python3 - doctor` lines of `AGENT-INSTALL.md` elide the URL, and stay as they are.
- Also pinned on purpose: the lock example of `guide/install.md` (its `source`, its `"version"`) and the sentence "For vX.Y.Z:" of AC2, which show the lock and the file list for that version and which TASK-DLV-10 AC2 makes the test check. AC2's added sentence about a newer `latest` is the agent's proposal, to confirm.
- Phrases that become false and change with the commands: "(pinned to a release)" in `README.md`, "# 1. One line, pinned to a release" in `guide/install.md`, and "Pinned copy:" in `AGENT-INSTALL.md`.
- The tag `latest` must exist before this story merges: `README.md` would otherwise point at a URL that returns 404. That is why it is blocked by TASK-INST-05, whose AC4 creates the tag.
- The replaced criteria are US-INST-23/AC1 and AC3. US-INST-23/AC2 (every flag, and the other documentation contents) is not replaced and still cites the superseded INST-R28; the delivery record says so. No done ticket's body references US-INST-23/AC1 or AC3 (checked 2026-12-24), so the delivery repoints nothing.
- GitHub serves raw files with `max-age=300` (checked 2026-12-24): a moved `latest` can take up to five minutes to show.
- `README.md` is also the subject of TASK-INST-04 (a diagram, and proposed badges); the Install section is this story's.
- AC1 to AC4 are documentation a test can read, by named strings (the commands, `latest`, the heading `Install a fixed release`, the absence of a version number in the prompt). AC5 fails against today's pinned lines. US-INST-23 was adopted, so no test is tagged for its criteria yet; the tests tagged for this story are the first. AC5 is the proof of the command lines in AC1 and AC4, so the tests tagged for AC1 and AC4 read the wording around them and AC5 runs the scan. AC6 describes what already holds; its test must fail first, for example by running the scan on a temporary tree whose link names another version, or the plan stops and asks (`deliver.md`: a criterion that cannot be proven).
- INST-R46's clause that `README.md` and `guide/install.md` document every flag is held by US-INST-23/AC2, which is not replaced and still cites the superseded INST-R28; a person may repoint it at INST-R46 at a later refinement. AC1's "`init.py` is not copied into the project" comes from the replaced US-INST-23/AC1.

## Open questions

- None.
