# Delivery record: TASK-DLV-04

- Branch: `task-dlv-04-teach-deliverys-questions-the-new-rules`
- Ticket: TASK-DLV-04
- Change request: #32

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-04 Teach delivery's questions the new rules (requirements DLV-R62, DLV-R63, DLV-R65). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-04/AC5 | Untestable task (DLV-R37): the final review reads step 3 of `template/playbooks/deliver.md` and checks, part by part, that it says every question of the questions round follows define's "Check open decisions before recommending" and, from "Decision format", the lettered option with one For and one Against line plus the three rules "Each option gets one 'For' line and one 'Against' line", "The recommendation compares", and "When the person questions a recommendation"; that a question only confirming how to read a criterion lists each reasonable reading as such an option; that a question which is an open DEC gets that DEC's full decision round (Defer and the brief's headings included); that the recommended option comes first, with "The recommendation compares" governing what it says; that "About three questions per round" never applies in delivery; and that, for a question that is not an open DEC, the table of small sub-questions and the rest of the template (Defer, the brief's headings, the "**Recommendation:**" line) do not apply. Author's choice following the ticket's Notes (not required by AC5): step 3 also says a question about a criterion depending on a ticket that isn't `done` lists its real choices (wait for that ticket, split, or a stated reading) as lettered options. |
| TASK-DLV-04/AC7 | Untestable task: the final review reads step 3, "You decide, then log", and confirms it tells the agent to check the open DECs before deciding such an item itself, to ask an item that matches an open DEC's option, or otherwise answers an open DEC's question, in the questions round instead of deciding it, and that "Ground rules" covers such items that come up after step 3. |
| TASK-DLV-04/AC8 | Untestable task: the final review reads step 10 ("Capture", "Gaps") and the "Spikes" variant's step 4 and confirms each tells the agent to write each option of a new DEC, and each proposal added after "None recorded. Proposals:", as `- (x) …` with indented `- For:` and `- Against:` lines (the format `backlog/README.md` sets in "Bodies", Decision), the options still coming only from what `docs/` records, otherwise "None recorded". Author's choice following the Notes (not required by AC8): step 10 also says proposals are optional and labeled as proposals. |
| TASK-DLV-04/AC10 | Untestable task: the final review reads "Stop and ask" and confirms the bullet "a DEC option to choose" also names an answer to an open DEC's question, in that same bullet. |
| TASK-DLV-04/AC11 | Untestable task: the final review reads "How to stop" and confirms it says every question asked there follows step 3's questions-round rules as a whole (lettered options with For and Against lines, each reasonable reading of an ambiguous criterion as such an option, an open DEC given its full decision round); that a question with nothing to choose between (a location, a credential, an approval) needs only "Check open decisions before recommending" and, when the person questions its recommendation, the rule to re-evaluate and say what was missed or that nothing changed; and that a yes on a drafted change to `docs/`, criteria, or open questions is a choice between the draft and leaving things as they are, while an approval is only the supervised approval of an already-reviewed plan or tests. |
| TASK-DLV-04/AC12 | Untestable task: the final review reads "Ground rules" and confirms a bullet says that in every variant (hotfix stories, spikes, decisions, other changes included) and at any step, before deciding itself an item of the kind step 3's "You decide, then log" lists (plumbing, names, the wording of required texts, limits an ADR leaves open), the agent checks the open DECs, and that such an item matching an open DEC's option, or otherwise answering an open DEC's question, found after step 3 or in a variant that skips step 3, is a stop under "Stop and ask". |

Files: `template/playbooks/deliver.md` ("Ground rules", step 3, step 10 "Gaps", "Spikes" step 4, "Stop and ask" list and "How to stop"), the root copy `playbooks/deliver.md` refreshed only through `python3 init.py update`, the ticket, and `docs/decision-log.md` (one entry for the wording, "How delivery words the questioning rules"). No data changes, no interfaces, no code. User-visible parts: the playbook text agents follow.

Constrained by: no ADRs; DEC-DEF-05 (done, reversed: no `(review)` marker); TASK-DEF-06 and TASK-DEF-08 (done: define's named rules this ticket points to); US-DLV-24 (done; its AC3 stays true, so no `replaces:`); TASK-DLV-05 (ready, edits other parts of the same file; whichever merges second brings in the default branch and reruns `init.py update` so the root copy matches the template).

## Gaps found

- None

## Decisions

- The wording of the questioning rules in `deliver.md` ("Ground rules", step 3, step 10, "Spikes", "Stop and ask", "How to stop"). Log: How delivery words the questioning rules

## Platform changes

- None

## Test changes

None

## Review report

**Plan review** (plan mode): CRITICAL: 0, WARNING: 1, SUGGESTION: 1.
1. WARNING: the AC5 and AC8 rows wrote two items from the ticket's Notes (a not-`done` dependency's real choices; proposals optional and labeled) as checks the criteria require. Fixed: both rows now mark them as the author's choices following the Notes.
2. SUGGESTION: say how a conflict with TASK-DLV-05 (same file) is handled. Done: whichever merges second brings in the default branch and reruns `init.py update`.

**Final review** (diff mode, origin/main...HEAD): AC5 (each part checked one by one), AC7, AC8, AC10, AC11, and AC12 met by reading the file; root copy byte-identical to the template; `kitchen.lock` consistent with `init.py update`.
1. SUGGESTION: "the brief's headings" in step 3 is not a term `define.md` uses. Noted, not applied: the words are AC5's own; recorded in the decision-log entry below.

Reviewed commit: 63e33b8bebd212c31060dad83fb823fae0514053
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS (backlog check 0 errors, 0 warnings; self-tests; 346 passed).
- `gate red`: skipped, an untestable task (DLV-R37); step 6 does not apply.
- By hand: `python3 init.py update --yes` refreshed `playbooks/deliver.md` (doctor: all checks passed; `cmp` with the template: identical); `python3 scripts/backlog_check.py` exits 0 after capture.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
