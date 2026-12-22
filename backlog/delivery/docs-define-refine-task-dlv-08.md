# Delivery record: docs/define-refine-task-dlv-08

- Branch: `docs/define-refine-task-dlv-08`
- Ticket: None
- Change request: #89

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: refines TASK-DLV-08 (now `ready` and refined 2026-12-22) and supersedes DLV-R51, DEF-R46, and DEF-R54 with DLV-R75, DEF-R57, and DEF-R58.

## Plan

No ticket, so no criterion rows. Run through `/define refine` for TASK-DLV-08, whose open questions were the findings of its first review (2026-12-10). Two decision rounds with the owner, each option evaluated for and against, then two rounds of the fresh-context `ticket` review.

Changes: `docs/requirements/DLV-delivery.md` (DLV-R51 marked superseded, DLV-R75 added), `docs/requirements/DEF-definition.md` (DEF-R46 and DEF-R54 marked superseded, DEF-R57 and DEF-R58 added), `backlog/DLV-delivery/TASK-DLV-08-…md` (rewritten: seven criteria, `replaces:` of five criteria of done tickets, `source_reqs` updated, open questions answered, `status: ready`, `refined: 2026-12-22`), and one decision-log entry.

The rule, as the owner chose it: a delivery repoints a reference to a criterion it replaces, anywhere in the body of a `done` ticket, to the one live criterion of the delivered ticket that holds all of the replaced behavior, with no further yes; with no such criterion, or a reference in `fixes:`, it stops and asks. This makes "the one edit" a done ticket allows into two edits, so the five live criteria that say "the one" (the only criterion of TASK-DLV-02, the second and third of TASK-DEF-04, the first and second of TASK-DEF-10) are listed under `replaces:` after the owner saw them; they are crossed out when TASK-DLV-08 is delivered.

Constrained by: `playbooks/define.md` (refine, "Contradicting a done criterion"), `backlog/README.md`. No ADR applies, and no open DEC asks these questions (DEC-DLV-06 is about another criterion).

## Gaps found

- None. The ticket review's suggestions were applied as Notes or wording. The reference that US-INST-25 and US-HOST-13 make to criteria that US-INST-30 and US-DLV-46 replace is the case this task exists for, and those two stories stay blocked by it.

## Decisions

- A delivery repoints a reference to a replaced criterion with no further yes, anywhere in a done ticket's body, to the one live criterion holding all of the behavior, else it stops; `fixes:` references stop; the two edits replace "the one edit"; DLV-R75, DEF-R57, and DEF-R58 supersede DLV-R51, DEF-R46, and DEF-R54; the ticket keeps seven criteria. Log: How a delivery repoints a reference to a replaced criterion

## Platform changes

- None

## Test changes

None

## Review report

Two rounds of the `ticket` review on TASK-DLV-08, no third.

- Round 1: 1 CRITICAL (AC3 did not say whether the repoint is an exception to asking before editing a ticket's criteria), 3 WARNING (the cited decision-log entry did not exist; places the checker refuses that AC1 did not allow; two texts that also call crossing out the only edit), 2 SUGGESTION. All settled with the owner and fixed.
- Round 2, closing line quoted exactly: "CRITICAL: 0, WARNING: 4, SUGGESTION: 4". The WARNINGs were settled with the owner and fixed: the owner chose "all of the replaced behavior, else stop" over the facet the citing text relies on, and chose to keep seven criteria with a Note over splitting the guides into a second task; AC1 restores the README's frontmatter example and field list, and AC5 and AC6 carry the form, timing, and purpose of the crossing out. Three of the four SUGGESTIONs were applied (two Notes, one wording) and the fourth (drop the decision-log half of "listed") was applied too. No third review was run after these fixes; the task is reviewed again when it is delivered (a plan review and a diff review; it is untestable, so it has no tests review).

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (583 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
