# Delivery record: TASK-DLV-06

- Branch: `task-dlv-06-tell-every-agent-to-deliver-each-ticket-of-deliver-all-in-a-fresh-context`
- Ticket: TASK-DLV-06
- Change request: #49

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-06 Tell every agent to deliver each ticket of /deliver all in a fresh context (requirements DLV-R31, DLV-R36, DLV-R39, DLV-R40, DLV-R52, DLV-R62, DLV-R67, DLV-R68, DLV-R70). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-06/AC1 | Untestable task (no step 6): shown by reading `template/playbooks/deliver.md`: a new section "Under `/deliver all`" gives the main context the picking, the hand-off to define and the closing status, and says each ticket goes to a fresh context (a subagent or a new session), one at a time, given only the ticket ID, the request of AC3, and, on resuming, each question with its answer (a handed-back step: its outcome). |
| TASK-DLV-06/AC2 | Shown by reading the same section: an agent that cannot start a fresh context delivers the tickets one after another in the same session. |
| TASK-DLV-06/AC3 | Shown by reading the same section: the exact request sentence "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`." makes an agent a helper; only a helper returns a stop (AC4); any other agent, a person's plain "deliver <ID> following `playbooks/deliver.md`" included, stops, asks, and waits. The Commands table row for `/deliver all` and the "Stop and ask" bullets point at it. |
| TASK-DLV-06/AC4 | Shown by reading the section "A helper's stop" (new; the "How to stop" bullets "Commit and push before you wait" and "Headless" point to it), clause by clause: every kind of stop it returns (a question, a supervised approval, a gate that keeps failing, a failed CI run or deploy at step 12 or 13, any other stop under "Stop and ask"); what is committed and pushed from step 5 on (with the freeze qualifier and the before-step-5 case), the note in the draft change request, made as a comment and never by editing the description (the description must keep matching the delivery record that `gate pr` and `gate merge` compare; manual host: the pushed branch is the claim and the returned question is the note), what is returned (a DEC's decision brief), and the three `RESULT:` lines. |
| TASK-DLV-06/AC5 | Shown by reading the "One checkout" ground rule and the last line of "Never" (the exception and its helper timing), and step 12's "ready to merge" paragraph (reports the change request, head sha, and gate result, then switches to the up-to-date default branch). A helper that stops with `RESULT: question` stays on its branch, so it can be resumed; the text says the switch is only for "ready to merge". Step 14.1 already returns after a merge. |
| TASK-DLV-06/AC6 | Shown by reading the same new section and step 14.4: a helper delivers its one ticket and ends (it still does 14.1 to 14.3, the return to the default branch and the report, and then writes its `RESULT:` line; it skips 14.4); "Picking", the hand-off, and step 14.4's loop are the main context's. |
| TASK-DLV-06/AC7 | Shown by reading the section "The main context" (new), clause by clause: next ticket after `finished` or `ready to merge` (`NEXT none` leads to the hand-off and closing status, a failing `next` stops with its message); after `question`, ask (an open DEC gets its full round from the helper's brief) and pass the answers back to the same helper, headless print and stop; the three stop conditions with a report. |

Files: the one source file `template/playbooks/deliver.md` (Commands row, new sections for the helper's and the main context's rules, steps 12 and 14.4, the "One checkout" ground rule, "Stop and ask" How to stop, "Never"); then `CHANGELOG.md`, `guide/workflow.md` and `guide/agents.md` where they describe `/deliver all`, a decision-log entry, and the root copy `playbooks/deliver.md` through `python3 init.py update --source . --yes` (never by hand). `US-DLV-32/AC5` is crossed out as replaced (`replaces:`, step 10). The CHANGELOG gets an `Unreleased` entry and a Migration note (the installed playbook's behavior changes). No code or data changes; the only interface is the playbook's own text (the helper's request sentence and the `RESULT:` lines, fixed by the criteria). The new text carries no ticket or requirement ID of this repository, since the playbook is installed into other projects.

Constrained by: no accepted ADR applies. Related DECs, all `draft` (open): DEC-DEF-06, DEC-DEF-07, DEC-DLV-04 (whether `context` lists the tickets named in `replaces`), DEC-GRD-06, DEC-HOST-03. This plan builds nothing at any of their seams: it adds playbook text only and answers none of their questions, which is the fail-closed answer.

## Gaps found

- None

## Decisions

- Built where no criterion settles it, decided by the agent and logged: the three names of the new playbook sections, the pointers to them from the Commands row, "Stop and ask" (How to stop) and step 14.4 that keep the playbook consistent with AC3 to AC6, the note at a stop made as a change-request comment (a new row in "Host commands": `gh pr comment <n> --body-file <file>`, `glab mr note <n> --message <text>`; never an edit of the description), and the guide and CHANGELOG edits. Log: TASK-DLV-06 is delivered

## Platform changes

- None

## Test changes

None: an untestable task, no test file.

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 4, SUGGESTION 3. All settled in the plan above.

- WARNING, `Constrained by:` named the DECs without their statuses: now says all five are `draft` and that the plan builds nothing at any of their seams.
- WARNING, `## Decisions` was `None` although the plan makes choices: the Decisions bullet above lists them, with the log entry.
- WARNING, the AC4 row did not name the stop kinds or what a helper does after step 11: it now lists every kind of stop (steps 12 and 13 included) and the AC6 row says a helper still does 14.1 to 14.3.
- WARNING, how the note in the draft change request is made: decided as a comment, never an edit of the description (which must keep matching the delivery record); new "Host commands" row.
- SUGGESTION, drop "only" from the Files line and add a CHANGELOG migration note: both done.
- SUGGESTION, say that a helper that stops with a question stays on its branch: in the AC5 row and in the playbook text.
- SUGGESTION, keep this repository's ticket and requirement IDs out of the playbook text: noted in the plan; `grep` of `template/playbooks/deliver.md` for `DLV-` and `TASK-` finds none.

Final review (diff mode, step 9): no CRITICAL finding and no WARNING; each of AC1 to AC7 checked by reading `template/playbooks/deliver.md`, clause by clause for AC4, AC5, and AC7, with no contradiction found. Two SUGGESTIONS, both step 10 items done: the decision-log entry "TASK-DLV-06 is delivered" (the note-as-comment choice and the new Host commands row), and the crossed-out `US-DLV-32` AC5 (`(removed 2026-12-01, replaced by TASK-DLV-06)`).

Reviewed commit: e49632cb5fba8b6577e8689ce7d965bf44e5e98f
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS, 427 tests passed (before the capture edits); `python3 scripts/backlog_check.py`: 0 errors after them.
- `gate red`: not run; an untestable task has no tests (Variants, Tasks). Each criterion was verified by the final review reading the playbook.
- By hand: `diff playbooks/deliver.md template/playbooks/deliver.md` is empty (the root copy came through `python3 init.py update --source . --yes`, and `doctor` passed); no `DLV-` or `TASK-` ID in the new playbook text.
