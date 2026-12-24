---
id: US-INST-32
type: story
title: Install lines follow the latest tag
epic: EP-INST
source_reqs: [INST-R49]
blocked_by: [TASK-INST-05]
owner: TBD
assignee_type: either
status: draft
replaces: [US-INST-23/AC1, US-INST-23/AC3]
---

As a developer evaluating Test Kitchen, I want the install commands in the documentation to always install the newest release, so that I never copy a line that points to an old version.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. A "release number" is three dot-separated integers, with or without a leading `v` (`python3 3.9` is not one). A "sentence" is prose outside code blocks, with its inline code. AC1 restates in full US-INST-23/AC1 with `latest` in place of the version. AC2 restates in full US-INST-23/AC3, changes "the files v0.1.0 installs" to "the files an install writes", and adds the release the list is for.

- AC1: Given `README.md`, when a person reads its Install section (from `## Install` to the next `##`), then it gives the one-liner for the tag `latest` with how to add `--dry-run`, the clone-then-run commands for `latest`, and a copyable agent prompt pointing to `AGENT-INSTALL.md` at `latest`, and says that `init.py` is not copied into the project and how to run `doctor`.
- AC2: Given `guide/install.md`, when a person reads it, then its sections `The lock: kitchen.lock`, `Updating`, `Doctor`, `Installed files`, and `Removing Test Kitchen` explain the lock's fields, the update outcome per file, the doctor checks with the guard hook block to restore, the files an install writes, and how to remove Test Kitchen by hand; the `Installed files` section has a sentence that begins "For v", a release number and a colon, and a sentence that contains both `latest` and `newer`, saying that `latest` may install a newer release than the one the list is for.
- AC3: Given `guide/install.md`, when a person wants a fixed release, then a section headed `Install a fixed release` (running to the next heading of the same or a higher level) shows `--version vX.Y.Z` and the one-liner with `vX.Y.Z` in its URL, written with the literal letters `vX.Y.Z` and no release number.
- AC4: Given `guide/install.md` and `AGENT-INSTALL.md`, when a person or an agent follows them, then every install command in them names `latest`, the section of AC3 excepted. An install command is a line with a `raw.githubusercontent.com/…/init.py` URL that runs the installer without the `update` or `doctor` subcommand, a `git clone --branch` line, or the `github.com/…/blob/<ref>/AGENT-INSTALL.md` link of the agent prompt.
- AC5: Given the Install section of `README.md`, the `Installing` section of `guide/install.md`, and all of `AGENT-INSTALL.md`, when a person reads their sentences and `#` comments, then none names a release number or calls a command "pinned", except the sentence of AC2 and the one sentence of `README.md` that holds the pinned `doctor` one-liner, which may name the version in `init.py`. Lines inside code blocks, such as the lock example and the `update` and `doctor` lines, are not read by this rule.
- AC6: Given `README.md`, `AGENT-INSTALL.md`, and `guide/install.md`, when `tests/test_release.py` runs, then for each of the three files it fails while an install command (as AC4 defines it) names a ref other than `latest` (a version, `main`, or a commit) and while the file holds no install command at all, and passes when every install command names `latest`; the section of AC3 is excepted, and install commands are no longer checked against `VERSION`.

## Notes

- Decided by the owner on 2026-12-24 (DEC-INST-05, decision-log entry "Install lines follow a moving latest tag"): only the install commands follow `latest`; every other link in the shipped files, the `kitchen.yml` comment of an installed project, and the `init.py` docstring and update hints stay pinned to the version, so they match the code they describe. The existing test `test_pinned_links_name_this_version` keeps checking those, and the delivery must keep it passing for every link that is not an install command (INST-R49's last sentence); there is no criterion for it because it already holds.
- The owner confirmed on 2026-12-24 the two additions beyond INST-R49's first text, the sentence rule (AC1's prompt and sentences, now AC5) and the release the file list is for (AC2), and asked that INST-R49 say them (decision-log entries "Release tickets are refined" and "Release tickets are refined again"). The scopes of AC5 (which sections it reads) and the empty-file case of AC6, and the choice to keep the `update` and `doctor` lines pinned, are the agent's proposals, for a person to confirm; INST-R49 says only "the sentences about these commands".
- The `doctor` one-liners stay pinned and are checked today. The `update` lines of `guide/install.md` are skipped by a blanket rule on any line containing "update" (`tests/test_release.py`, "shows updating to a later release on purpose"); the delivery keeps that skip. They are not the install commands INST-R49 lists; a person who wants them on `latest` too files a change. The bare `… | python3 - update --yes` and `… | python3 - doctor` lines of `AGENT-INSTALL.md` elide the URL and stay as they are.
- Also pinned on purpose: the lock example of `guide/install.md` (its `source`, its `"version"`) and the sentence of AC2 that begins "For v", which show the lock and the file list for that version. This story asks only that the sentence exists with a release number (AC2); TASK-DLV-10 AC2 owns the test assertion that it and the lock's version name `VERSION`, and that task is blocked by this story, since both edit `tests/test_release.py`.
- Phrases that become false and change with the commands: "(pinned to a release)" in `README.md`, "# 1. One line, pinned to a release" in `guide/install.md`, "Pinned copy:" and the sentence "You are installing Test Kitchen v0.2.0" in `AGENT-INSTALL.md`.
- The tag `latest` must exist before this story merges: `README.md` would otherwise point at a URL that returns 404. That is why it is blocked by TASK-INST-05, whose AC4 creates the tag.
- The replaced criteria are US-INST-23/AC1 and AC3. US-INST-23/AC2 (every flag, and the other documentation contents) is not replaced and still cites the superseded INST-R28; the delivery record says so, and it still holds INST-R49's "document every flag". No done ticket's body references US-INST-23/AC1 or AC3 in the `<ID>/AC<n>` form the repoint rule reads (checked 2026-12-24); DEC-INST-05 and delivery records mention them in prose, so the delivery repoints nothing.
- GitHub serves raw files with `max-age=300` (checked 2026-12-24): a moved `latest` can take up to five minutes to show.
- `README.md` is also the subject of TASK-INST-04 (a diagram, and proposed badges); the Install section is this story's.
- How the criteria are shown: AC1 to AC5 are documentation a test reads by named strings (the commands, `latest`, the section headings above, the sentence beginning "For v", the sentence with `latest` and `newer`); AC2's `latest` and `newer` sentence and AC5 fail today (the "For v0.2.0:" sentence already holds). AC6 changes a test file: it fails against today's pinned lines, and its scan needs a root parameter so a test can run it on a temporary tree (the plan names the scan function), including a tree with no install command at all, so the scan cannot pass by finding nothing. US-INST-23 was adopted, so no test is tagged for its criteria yet; the tests tagged for this story are the first. A test file change is better as a task of its own; this story keeps AC6 whole because it is about the same install lines.

## Open questions

- None. A person confirms the agent's proposals named in Notes before the story is `ready`.
