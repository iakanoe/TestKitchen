# Delivery record: TASK-DEF-10

- Branch: `task-def-10-add-the-replaces-edit-to-the-define-and-why-guides`
- Ticket: TASK-DEF-10
- Change request: #59

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DEF-10 Add the replaces edit to the define and why guides (requirements DEF-R46, DEF-R54). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DEF-10/AC1 | Untestable task (no step 6): shown by reading `guide/define.md`, the "Checkpoints" paragraph: after "Done tickets are never rewritten: a change to delivered behavior is a new ticket." it adds a sentence saying the one allowed edit is crossing out a replaced criterion as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` when the ticket that lists it under `replaces:` is delivered, so the old line stays visible as history. Confirmed by `grep -n "replaced by <ID>" guide/define.md`, which prints that line. |
| TASK-DEF-10/AC2 | Shown by reading `guide/why.md`, the bullet "**Done tickets are never rewritten.**": it keeps its two sentences and adds one saying one edit is allowed: when the ticket that lists a criterion under `replaces:` is delivered, that criterion is crossed out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, so the old line stays visible as history. Confirmed by `grep -n "replaced by <ID>" guide/why.md`, which prints that line. |

Files: `guide/define.md` and `guide/why.md`, edited in place (`guide/` is not installed, so no `init.py update`, no `kitchen.lock` change, and no CHANGELOG entry: no installed file changes), and a decision-log entry, "TASK-DEF-10 is delivered", recording where each sentence went and what the review found. The wording follows `playbooks/define.md` ("Checkpoints", the bullet "Done tickets are never rewritten") and `backlog/README.md` ("Rules"). No code, data, interface, or test changes; the only user-visible parts are the two sentences.

Constrained by: no accepted ADR applies. Related DECs: DEC-DEF-07 (done, option (a), through DEF-R54); the open DECs, DEC-GRD-07 (draft) and DEC-GRD-08 (draft), which concern the guard, have no seam in this wording, so the plan builds nothing at any open DEC's seam.

## Gaps found

- None

## Decisions

- Built where no criterion settles it, decided by the agent and logged: where each sentence goes. In `guide/define.md` it follows the sentence the criterion quotes, in the same paragraph; in `guide/why.md` it is added to the same bullet after its two sentences. Log: TASK-DEF-10 is delivered

## Platform changes

- None

## Test changes

None: an untestable task, no test file.

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 0, SUGGESTION 2. Both settled.

- SUGGESTION, the plan's `Files:` paragraph named a decision-log entry while `## Decisions` said None: the plan now names the entry ("TASK-DEF-10 is delivered") and `## Decisions` has a bullet for where each sentence goes, ending with its `Log:`.
- SUGGESTION, the open DECs were named without their status: now "DEC-GRD-07 (draft) and DEC-GRD-08 (draft)".

Final review (diff mode, step 9): no CRITICAL or WARNING; each of AC1 and AC2 verified by reading the two guides, the wording matches `playbooks/define.md`, `backlog/README.md`, DEF-R46, and DEF-R54, and `grep -n "replaced by <ID>"` prints one line from each guide.

- SUGGESTION, `guide/why.md`: "so history stays true" and "so the old line stays visible as history" repeat the same idea. Left as is: the wording is the criterion's own (AC2), and changing it would depart from the ticket.

Reviewed commit: 7b4cedace1b82c42aef2bec6c7a6ebd49cf86387
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS, 427 tests passed (on the reviewed commit); `python3 scripts/backlog_check.py`: 0 errors after the capture edits.
- `gate red`: not run; an untestable task has no tests (Variants, Tasks). Each criterion was verified by the final review reading the two guides.
- By hand: `grep -n "replaced by <ID>" guide/define.md guide/why.md` prints exactly one line from each guide.
