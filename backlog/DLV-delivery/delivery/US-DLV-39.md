# Delivery record: US-DLV-39

- Branch: `us-dlv-39-leave-adopted-tickets-out-of-release-notes`
- Ticket: US-DLV-39
- Change request: #34

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-DLV-39 Leave adopted tickets out of release notes (requirements DLV-R49). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-DLV-39/AC1 | `tests/test_dlv_release_notes_adopted.py`, through `deliver.py release-notes v1` run as a subprocess in a throwaway project with `releases: [v1, v2]`. Slice v1 holds a done story, a done task, and a done hotfix story that are not adopted, plus a done story and a done task marked `adopted: true`; v2 holds another done adopted story and a done non-adopted one. Allowed: the output equals `# Release notes: v1` followed by exactly the three non-adopted v1 tickets in the US-DLV-21 layout. Denied: no adopted ticket's ID appears, and v2's tickets don't either. |
| US-DLV-39/AC2 | Same file, `deliver.py release-notes` with no slice: after a tag, delivery records are committed for a non-adopted done story (a `-cr<n>` record), a non-adopted done task, an adopted done story, and an adopted done task. Allowed: the output equals `# Release notes since <tag>` with exactly the two non-adopted tickets. Denied: neither adopted ID appears, though their records were added since the tag. |
| US-DLV-39/AC3 | Same file, `deliver.py release-notes` with no slice and no tag, over done stories and tasks, some adopted (and a ready story, which was never listed). Allowed: the output equals `# Release notes` with every non-adopted done story and task. Denied: no adopted ID appears. |
| US-DLV-39/AC4 | Same file: a run whose chosen tickets are all adopted prints the heading then `No changes.`, on each path: a slice holding only adopted done tickets (`# Release notes: v1`), records added since the tag only for adopted tickets (`# Release notes since <tag>`), and no tag with every done ticket adopted (`# Release notes`). |

Files: `template/scripts/deliver.py` (`cmd_release_notes`: drop tickets with `adopted: true` from the done list before any path chooses, with a comment citing DLV-R49 and DEC-DLV-02), installed into `scripts/deliver.py` by `python3 init.py update`; the new test file (no no-trace marker, so its test names are real tags of US-DLV-39; fixture IDs are plain ticket IDs, never written as criterion tags, as in `tests/test_def_replaces.py`); `guide/workflow.md` (its release-notes lines say adopted tickets are left out, per the plan review's warning); the ticket (`replaces:` from its Notes, then `done`); US-DLV-21 (AC1, AC3, AC4 crossed out at capture); `docs/decision-log.md`. No data changes. Interface: `deliver.py release-notes [SLICE]`, run by anyone with the repository; its arguments and refusals (US-DLV-21/AC2) are unchanged. User-visible parts: the release notes' content; no new texts.

`replaces:` field: the Notes list US-DLV-21/AC1, AC3, AC4 "to become a `replaces:` field once US-DEF-33 is delivered"; US-DEF-33 is done, and the owner's yes is recorded (decision log, the entry closing DEC-DEF-04). The claim commit adds `replaces: [US-DLV-21/AC1, US-DLV-21/AC3, US-DLV-21/AC4]` to the frontmatter; criteria and open questions are not touched.

Constrained by: no ADRs; DEC-DLV-02 (done, option (b): leave adopted tickets out on every path); US-DLV-21 (done, adopted: its AC2, AC5, AC6 stay as they are); US-DEF-33 (done: the `replaces:` field and its check).

## Gaps found

- None

## Decisions

- One filter before every path, the `replaces:` field and the cross-outs in US-DLV-21, the reused leftover branch, the code comment's citation, and the guide line. Log: How US-DLV-39 was delivered
- Leaving adopted tickets out on every path: DEC-DLV-02 (done). Log: Release notes leave out adopted tickets

## Platform changes

- None

## Test changes

- `tests/test_dlv_release_notes_adopted.py`: the module docstring named the decided DEC by ID, which `backlog_check.py` reads as an open-decision seam and warns about; it now cites the decision-log entry instead (final review, warning 2). No test or assertion changed.

## Review report

**Plan review** (plan mode): CRITICAL: 0, WARNING: 1, SUGGESTION: 1.
1. WARNING: `guide/workflow.md`'s release-notes section was not in the plan though the command's output changes. Fixed: the guide now says adopted tickets are always left out.
2. SUGGESTION: say whether the new test file carries the no-trace marker. Done: it does not (its names are real tags), and fixture IDs are never written as criterion tags.

**Tests review** (tests mode): every live criterion has a tagged test that fails for the missing behavior (`gate red` PASS); exact-output assertions on every path. CRITICAL: 0, WARNING: 0, SUGGESTION: 0.

**First final review** (diff mode, ef18c5b): CRITICAL: 1, WARNING: 1, SUGGESTION: 0.
1. CRITICAL: the shipped script's comment named a decision ID, which projects scanning installed scripts report as a missing DEC (`test_framework_files_listed_in_kitchen_lock_are_not_scanned` failed). Fixed: the comment cites DLV-R49, US-DLV-39, and the decision-log title.
2. WARNING: the same ID in the code and the test docstring raised "is decided; revisit this seam" warnings. Fixed: both cite the decision log; the test change is listed above.

**Final review** (diff mode, origin/main...HEAD): AC1 to AC4 implemented by one filter before every path and tested on exact output; root copy identical; no frozen test changed beyond the listed docstring.
1. SUGGESTION: the ticket's Notes still said the `replaces:` field was to come. Done at capture.
2. SUGGESTION: the `release-notes` line in `template/AGENTS.md.tmpl` doesn't mention adopted tickets. Noted, not applied (decision log, "How US-DLV-39 was delivered"): the line stays true, and changing it would touch the installed `AGENTS.md`, which asks the person.

Reviewed commit: c50e2a1d2fd5ee9d1129ce87bab9d6b012bb2a65
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS (backlog check 0 errors, 0 warnings; self-tests; 350 passed). The run before the fix failed 1 test (the CRITICAL above).
- `gate red` before implementing: PASS, the four tagged tests failed because adopted tickets were listed.
- By hand: `init.py update --yes` refreshed `scripts/deliver.py` (identical to the template); `backlog_check.py` exits 0 after the cross-outs in US-DLV-21.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
