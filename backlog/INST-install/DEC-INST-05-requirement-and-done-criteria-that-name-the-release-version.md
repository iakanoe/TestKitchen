---
id: DEC-INST-05
type: decision
title: A requirement and two done criteria name the release version
epic: EP-INST
source_reqs: [INST-R46]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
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
- (d) The install commands follow a moving tag `latest` (the owner's request, 2026-12-24, offered in the decision round as a recorded option).
  - For: the documents never go stale at a release, and nothing that names a release is left in a requirement or a criterion.
  - Against: a moved tag is a mutable ref, so what `curl | python3` fetches can change without a commit on `main`; a workflow, or a person, must move it at every release; INST-R28 changes meaning, so it is superseded and US-INST-23's AC1 and AC3 are replaced through a new story; it conflicts with the wording "the pinned URL" of INST-R01, a wording fix.

## Recommendation

Proposed in the round: (d), the owner's request, offset by documenting the pinned form in `guide/install.md`. It beats (a) because (a) keeps the release-by-release editing, and beats (b) and (c) because they leave false statements. Strongest reason against it: a mutable ref is a weaker supply-chain footing than a pinned tag.

## Decides

- Whether INST-R28 is reworded, and whether a task replaces US-INST-23's AC1 and AC3.

## Outcome

Decided on 2026-12-24 by Ianick Noejovich: option (d), with three answers. Only the install commands (the one-liner, the clone commands, and the agent prompt in `README.md`, `AGENT-INSTALL.md`, and `guide/install.md`) follow `latest`; every other link stays pinned to the version. A workflow moves `latest` when a `vX.Y.Z` tag is pushed (the person still tags). `guide/install.md` also documents installing a fixed release. Recorded in INST-R46 (which supersedes INST-R28), INST-R47, the wording fix of INST-R01, US-INST-32 (replaces US-INST-23's AC1 and AC3), TASK-INST-05, and the decision-log entry "Install lines follow a moving latest tag".
