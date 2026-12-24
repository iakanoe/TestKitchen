# Delivery record: docs/define-refine-remote-text-tickets

- Branch: `docs/define-refine-remote-text-tickets`
- Ticket: None
- Change request: #96

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: refines TASK-CONF-04, TASK-DLV-09, and US-GRD-22 (each now `ready`, refined 2026-12-24, owner Ianick Noejovich).

## Plan

No ticket, so no criterion rows. Run through `/define refine` for the three drafts that keep the `remote` setting consistent before the next release. Three rounds of the fresh-context `ticket` review (all three tickets, then all three again, then TASK-DLV-09 once more) and four decision rounds with the owner, each option with its For and Against.

Changes: `backlog/CONF-configuration/TASK-CONF-04-…md` (criteria rewritten, AC2 crossed out as already true, AC4 and AC5 added, citations and blockers), `backlog/DLV-delivery/TASK-DLV-09-…md` (renamed title, `replaces:` of four criteria, eight criteria that restate them in full, `source_reqs` extended), `backlog/GRD-guard/US-GRD-22-…md` (criteria rewritten, AC4 to AC6 added, open question settled), and one decision-log entry. No requirement and no ADR changes.

The rule behind the TASK-DLV-09 rewrite (TASK-DLV-08, DLV-R75): a delivery repoints a reference to a replaced criterion only to the one live criterion that holds all of the replaced behavior, so each of the four replaced criteria is restated in full with `<remote>`. US-DLV-46, a done ticket, cites three of them.

Constrained by: `playbooks/define.md` (refine, "Contradicting a done criterion"), `backlog/README.md`. No ADR applies, and no open DEC asks these questions (DEC-DLV-06 is done and is what AC5 of TASK-DLV-09 carries out).

## Gaps found

- None. The reviewers' remaining suggestions were applied as Notes or wording. The stale `CHANGELOG.md` sentences now have an owner: TASK-CONF-04 (two clauses) and US-GRD-22 (the force-push sentence).

## Decisions

- TASK-CONF-04, TASK-DLV-09, and US-GRD-22 are refined and `ready`: AC2 of TASK-CONF-04 is crossed out as already true; the guard's other messages name `origin` when it cannot know the remote; four criteria of done tickets are replaced by TASK-DLV-09, each restated in full; `<remote>` is defined once as the `remote` key of `kitchen.yml`; TASK-DLV-09 is renamed and keeps eight criteria with a Note. Log: The three remote-text tickets are refined and ready

## Platform changes

- None

## Test changes

None

## Review report

Three rounds of the `ticket` review. Round 1 (closing lines quoted exactly): TASK-CONF-04 "CRITICAL: 1, WARNING: 2, SUGGESTION: 2", US-GRD-22 "CRITICAL: 1, WARNING: 3, SUGGESTION: 2", TASK-DLV-09 "CRITICAL: 1, WARNING: 4, SUGGESTION: 3"; all settled with the owner and fixed. Round 2: TASK-CONF-04 "CRITICAL: 0, WARNING: 2, SUGGESTION: 4", US-GRD-22 "CRITICAL: 0, WARNING: 2, SUGGESTION: 4", TASK-DLV-09 "CRITICAL: 1, WARNING: 4, SUGGESTION: 1" (its AC4 contradicted AC3); all settled with the owner and fixed. Round 3, TASK-DLV-09 only: "CRITICAL: 0, WARNING: 1, SUGGESTION: 4"; the warning (how AC5's cases are produced) and the suggestions were applied as Notes and wording. TASK-CONF-04 and US-GRD-22 were not reviewed a third time after the round 2 fixes, which were wording, citations, a corrected note, and Given/when/then form for two criteria; each ticket is reviewed again when it is delivered (a plan review and a diff review, and for US-GRD-22 a tests review).

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (622 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
