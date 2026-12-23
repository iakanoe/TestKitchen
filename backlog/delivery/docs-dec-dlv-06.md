# Delivery record: docs/dec-dlv-06

- Branch: `docs/dec-dlv-06`
- Ticket: None
- Change request: #93

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: decides DEC-DLV-06 (how to close US-DLV-01 AC4, "pushed to origin") and proposes the replacement in the draft TASK-DLV-09.

## Plan

No ticket, so no criterion rows. A single decision round with the owner under `/define`: the decision brief gave each option a For and an Against line, and the owner chose option (a), the recommended one.

Changes: `backlog/DLV-delivery/DEC-DLV-06-…md` (`status: done`, `owner` set to the person who decided, `## Outcome` added), `backlog/DLV-delivery/TASK-DLV-09-…md` (a new draft criterion AC5, `DLV-R01` added to `source_reqs`, one Note), `backlog/DLV-delivery/epic.md` (DEC-DLV-06 removed from `## Open`), and one decision-log entry. No requirement and no ADR changes.

AC5 restates all four reasons that US-DLV-01 AC4 lists (assigned to a person, an unfinished blocker, a held branch, in-progress with no such branch) with "the configured remote", because crossing AC4 out would otherwise leave three of the reasons without a live criterion, and a repoint to a criterion that holds only part is one the delivery stops on (DLV-R75). The `replaces:` entry itself stays a proposal in TASK-DLV-09's Notes, as for its other three criteria, and is set when the task is refined.

Constrained by: `playbooks/define.md` ("Applying a decision", "Contradicting a done criterion"), `backlog/README.md`. No ADR applies, and no other open DEC asks this question.

## Gaps found

- TASK-DLV-09 is still `draft`: its criteria, its `replaces:` list (now four criteria), and its open question about where `<remote>` comes from are settled at `/define refine`.
- TASK-DLV-09 now also covers one script behavior (AC5) beside the playbook text; its Note says refine may split it off or rename the task.

## Decisions

- US-DLV-01 AC4 is closed by replacement: TASK-DLV-09 proposes it under `replaces:` with a new criterion, AC5, shown by the output of `deliver.py next` with `remote: upstream`, not by a test that fails first. Not chosen: a new story that changes the WAIT line, an edit of the wording in place, leaving the criterion. Log: How US-DLV-01 AC4 is closed

## Platform changes

- None

## Test changes

None

## Review report

No ticket review was run: no ticket was refined or made ready here (TASK-DLV-09 stays `draft`), and the one decision was made by the owner.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (622 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
