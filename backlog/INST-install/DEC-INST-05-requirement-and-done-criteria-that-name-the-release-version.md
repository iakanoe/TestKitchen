---
id: DEC-INST-05
type: decision
title: A requirement and two done criteria name the release version
epic: EP-INST
source_reqs: [INST-R28]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Question

INST-R28 says `README.md` and `guide/install.md` document the install paths "pinned to v0.1.0", and two live criteria of the done, adopted story US-INST-23 name v0.1.0 (AC1: the clone-then-run commands for v0.1.0; AC3: the files v0.1.0 installs). Each release bumps the pinned links (`tests/test_release.py` fails until it does), so after the 0.2.0 release the requirement and the two criteria no longer match the documents. How should they follow a release?

## Context

- Found while preparing the 0.2.0 release (the release bullet of `AGENTS.md`, "Releasing"): `README.md`, `AGENT-INSTALL.md`, and `guide/install.md` now pin `v0.2.0`, as the release test requires, and nothing checks INST-R28 or the two criteria against them.
- `playbooks/define.md` says a wording fix that keeps the meaning is an edit of the requirement, and a change of meaning supersedes it. `backlog/README.md` says a done ticket is never rewritten apart from crossing out a replaced criterion and repointing references to it (DLV-R75).
- US-INST-23 is `adopted: true` and has no tagged test for those criteria (`backlog_check.py --test-debt`), so neither is shown by a test.
- Edits under `docs/requirements/` need a person's yes.

## Options

None recorded. Proposals:

- (a) Reword INST-R28 to "pinned to the release `init.py` names" (a wording fix), and replace US-INST-23's AC1 and AC3 in a new task whose criteria say "the release `init.py` names" instead of v0.1.0.
  - For: the requirement and the criteria stop going stale at every release, through the replacement path the repository already uses.
  - Against: a new task and a replacement for two criteria nothing tests, and an edit of a requirement that needs a yes; it conflicts with nothing recorded.
- (b) Reword INST-R28 only, and leave the two criteria of US-INST-23 as the record of what was built at 0.1.0.
  - For: one line changes and no ticket is added.
  - Against: two live criteria of a done ticket keep naming v0.1.0 and contradict the documents from 0.2.0 on, which is the kind of contradiction `playbooks/define.md` says to warn about.
- (c) Leave them as they are, as the history of 0.1.0.
  - For: nothing to edit or build.
  - Against: a live requirement and two live criteria state something false about `README.md` and `guide/install.md` after each release.

## Recommendation

Proposal, not decided: (a). It fixes the cause (a version number in a requirement) once, instead of at every release, and uses the replacement path for the done criteria. (b) leaves two criteria false, and (c) leaves three statements false. A person decides.

## Decides

- Whether INST-R28 is reworded, and whether a task replaces US-INST-23's AC1 and AC3.
