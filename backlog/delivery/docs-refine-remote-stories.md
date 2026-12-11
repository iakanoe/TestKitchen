# Delivery record: docs/refine-remote-stories

- Branch: `docs/refine-remote-stories`
- Ticket: None
- Change request: #77 https://github.com/iakanoe/TestKitchen/pull/77

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Refines the seven remote stories (US-CONF-19, US-CONF-20, US-GRD-20, US-HOST-15, US-DLV-46, US-DEF-36, US-INST-30) written for DEC-CONF-04, and files the follow-ups the reviews found.

## Plan

`/define refine` ran the ticket reviewer on each story, fixed the findings with the person, and set `refined: 2026-12-11` and `status: ready` on the stories whose reviews left no critical finding and no open warning. Four rounds of reviews ran: the first found 7 critical findings, the second 3, the third 3 (one of them in a new task), the fourth and fifth none in the stories.

What changed:

- Stories: criteria reworded or added where reviews found them untestable, ambiguous, or overlapping; every `replaces:` list checked against the done criteria it names. US-GRD-20 was split into US-GRD-20 (push) and a new US-GRD-21 (fetch, pull, and a broken `kitchen.yml`), which also replaces US-GRD-02/AC3. US-INST-30 gained AC4 (the commented `remote` line) and a wider AC2. US-DEF-36 gained a default-remote case and a missing-remote case. US-DLV-46 gained the `gate merge` base and message cases.
- Requirements: GRD-R41 replaced by GRD-R46, GRD-R45 by GRD-R47, INST-R23 by INST-R44, CONF-R32 by CONF-R34 (each old line marked superseded), and GRD-R03, GRD-R38, GRD-R40, INST-R40, and INST-R41 replaced by GRD-R43, GRD-R44, GRD-R45, INST-R42, and INST-R43 earlier in the refinement.
- New tickets: SPK-DLV-07 (find every place the workflow text names `origin`), ready; TASK-DLV-08 (let a delivery repoint references to a replaced criterion), a draft.
- Decisions of the person, each with For and Against lines at the time: ASCII-only letters in CONF-R30, `doctor` reads the host only from `kitchen.yml`, a broken `kitchen.yml` also denies fetch and pull, SPK-DLV-07 filed for the playbook text, the branch-word shape for fetch and pull, which commands count as a fetch or pull, the reworded `doctor` warning, SPK-DLV-07 filing draft follow-ups, repointing references in done tickets, and the split of the guard story.

No code, test, or template changes.

## Gaps found

- TASK-DLV-08 is a draft with open points from its first review (the requirement change in DLV-R51, DEF-R54, and DEF-R46; done criteria that call crossing out "the one" allowed edit; review-only criteria; the guides). US-INST-30 and US-DLV-46 are blocked by it, so neither can be delivered until it is refined and done.
- SPK-DLV-07 holds the playbook and guide text, the guard's comments and messages, and three live criteria (US-DLV-01/AC4, US-DLV-23/AC2, US-DLV-26/AC2) that still name `origin`, plus US-DLV-33/AC1, which no story replaces.
- Requirements GRD-R43, GRD-R44, GRD-R46, GRD-R47, CONF-R30 to R34, HOST-R28 and R29, DEF-R55, DLV-R72 to R74, INST-R42 to R44 have no code or test yet; US-CONF-19, US-CONF-20, US-GRD-20, US-GRD-21, US-HOST-15, US-DEF-36, US-DLV-46, and US-INST-30 hold them.

## Decisions

- ASCII letters only in the remote name (CONF-R30). Log: Doctor reads the host only from kitchen.yml
- `doctor` reads the host only from `kitchen.yml`, with no fallback to a remote, and its warning is reworded. Log: Doctor reads the host only from kitchen.yml
- A broken `kitchen.yml` also denies fetch and pull, and the words after the remote follow a push's branch shape. Log: A broken kitchen.yml also denies fetch and pull
- A delivery may repoint a reference to a replaced criterion (a second allowed edit to a done ticket). Log: A delivery may repoint a reference to a replaced criterion
- US-GRD-20 is split, and US-GRD-21 replaces US-GRD-02/AC3. Log: Split the guard story
- Four requirement lines replaced after the reviews. Log: Four requirement edits from the remote-story refinement

## Platform changes

- None

## Test changes

None

## Review report

Fresh-context ticket reviews ran on all eight stories, SPK-DLV-07, and TASK-DLV-08, in five rounds. Every CRITICAL finding was fixed with the person's decisions listed above. The last round left no CRITICAL on any story; its warnings were fixed in the ticket text or by the four requirement edits. TASK-DLV-08's first review found 4 critical findings, which are listed in its open questions; the task stays a draft. Remaining suggestions were taken where they were cheap and otherwise left; none changes a criterion.

## Checks

`python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings (decided DECs to revisit, the same count as before). `python3 scripts/deliver.py next` names US-CONF-19 as the next ticket. Nothing was tried by hand: this change holds no code.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
