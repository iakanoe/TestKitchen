# Delivery record: TASK-DLV-03

- Branch: `task-dlv-03-deliver-each-ticket-of-deliver-all-in-a-fresh-context`
- Ticket: TASK-DLV-03
- Change request: #50

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-03 Deliver each ticket of /deliver all in a fresh context (requirements DLV-R39, DLV-R46, DLV-R52, DLV-R54, DLV-R68, DLV-R69, DLV-R70, GRD-R36). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-03/AC1 | Untestable task (no step 6): shown by reading `template/claude/skills/deliver/SKILL.md`: the opening paragraph names the reads in order (`playbooks/deliver.md` in full, then `CONTRIBUTING.md`, `AGENTS.md`, `backlog/README.md`) with the file-read tool, one file per call, never combined with other commands in one shell call; a new bullet for `/deliver all` says to start one `ticket-deliverer` subagent per ticket, given only what the playbook's "Under `/deliver all`" lets a helper be given (the ticket ID, the request quoted word for word with the ID filled in: "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`.", and on a resume each question with its answer), and says a paraphrase would not make the subagent a helper, and to start the next only after the previous returned its closing `RESULT:` line; the Arguments list says `<ID>` and `next` deliver in the current session. |
| TASK-DLV-03/AC2 | Shown by reading `template/claude/agents/ticket-deliverer.md` (new): its frontmatter has no `model:` and no `tools:` line (also `grep -nE '^(model|tools):'` on it finds nothing, noted under Checks), and its `description` says it is started only by `/deliver all`, one ticket per start, so Claude Code's delegation never hands it `/deliver <ID>` or `/deliver next`, which AC1 keeps in the current session; its body repeats the read order of AC1; follows the playbook for the one ticket as a helper only when the request says so, quoting the same sentence (the file repeats the rule and does not itself make an agent a helper; started otherwise it ends with its questions in its message); keeps the guard rules (plain push and merge commands, only the printed merge command, a denial is final except a refusal that says to hand the step back); runs reviews through the `ticket-reviewer` subagent. |
| TASK-DLV-03/AC3 | Shown by reading SKILL.md, clause by clause: after a returned stop (a question, an approval, or what stopped it) one AskUserQuestion round with the existing rules, each question with its answer passed back by resuming that same subagent by its ID; `/deliver all` stops with a report when a subagent cannot be started or resumed (the call errors, or the subagent no longer exists); headless, print what was returned and stop. |
| TASK-DLV-03/AC4 | Shown by reading SKILL.md: the first ticket and each next one come from `deliver.py next`; the main session reads the `RESULT:` line that ends each subagent's final message, a resumed one's included; it points to the playbook for what each value means, the stops (missing or other line, same ticket again, failing `next`), the hand-off to define and the closing status, and restates none of them except that after `RESULT: question` it does what AC3 or AC5 says. |
| TASK-DLV-03/AC5 | Shown by reading SKILL.md and `ticket-deliverer.md`: when the guard refuses a step in a subagent and says to hand it back, the subagent ends `RESULT: question` quoting the exact command or edit, why it was refused, and the guard's reasons; the skill names the guard's fixed hand-back line (the phrase "hand this step back to the main session", from `HAND_BACK` in `guard.py`) as what the main session recognises, and says in a short note that the phrase is the guard's, so a later guard edit is not made without it; headless it prints and stops (AC3); otherwise it runs the step itself (the guard asks the person there) and resumes the subagent with the step and its outcome (done, denied by the main session's own guard, or declined by the person), so the subagent does not repeat it. |

Files: `template/claude/skills/deliver/SKILL.md` (changed) and `template/claude/agents/ticket-deliverer.md` (new), the product's source files; then the documents that name the Claude Code agents: `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md`, `guide/install.md` (installed-files table), `guide/agents.md`, `backlog/DLV-delivery/epic.md`, and a `CHANGELOG.md` entry with a migration note (a new installed file, one more framework file); the root copies (`.claude/skills/deliver/SKILL.md`, `.claude/agents/ticket-deliverer.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `kitchen.lock`) come through `python3 init.py update --source . --yes`, never by hand; a decision-log entry. No code, data, or tests change; if `deliver.py check` shows a test that counts the framework files or lists the agents, that test is updated (step 9 would then need its review). The new text carries no ticket or requirement ID of this repository, since the files are installed into other projects. `CONTRIBUTING.md`'s unattended command lists `--allowedTools`; whether a headless run can start the subagent under it is not verified here, so the gap is filed as the new draft spike SPK-DLV-04 (listed in the epic's Open list), the CHANGELOG migration note tells unattended users that a run stopping with "cannot start a subagent" may need an allow for the subagent tool, and the change request says it is unverified.

Constrained by: no accepted ADR applies. Related DECs, all `draft` (open): DEC-DEF-06, DEC-DEF-07, DEC-DLV-04, DEC-GRD-06, DEC-HOST-03. This plan builds nothing at any of their seams: it adds skill and agent text only and answers none of their questions, which is the fail-closed answer. Related: TASK-DLV-06 (done; the playbook rules this task points at).

## Gaps found

- SPK-DLV-04 (draft) holds whether the unattended `claude -p "/deliver all"` command, with only `Bash(...)` tools under `--allowedTools`, can start the subagent.

## Decisions

- Built where no criterion settles it, decided by the agent and logged: the agent's `description`, the exact wording and order of the new skill bullets and agent file, and the short note on the guard's hand-back phrase (the name `ticket-deliverer` and the documents to update are fixed by the ticket). Log: TASK-DLV-03 is delivered

## Platform changes

- None

## Test changes

None: an untestable task, no test file.

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 3, SUGGESTION 3. All settled.

- WARNING, the unattended `--allowedTools` command may not allow starting a subagent: filed as the draft spike SPK-DLV-04 (epic Open list), and the CHANGELOG migration note and `template/CONTRIBUTING.md` say it is unverified.
- WARNING, SKILL.md must quote the pinned helper request: it does, word for word, and says a paraphrase does not make a helper.
- WARNING, the agent's `description` could make Claude Code hand it `/deliver <ID>` or `/deliver next`: the description says it is started only by `/deliver all`, one ticket per start.
- SUGGESTION, `## Decisions` overstated what was decided: narrowed to the description, wording, and the note on the guard's phrase.
- SUGGESTION, flag the coupling to the guard's hand-back line: SKILL.md says the line is the guard's own and changes only together with the skill and the agent file.
- SUGGESTION, check `model:` and `tools:` mechanically: `grep -nE '^(model|tools):' template/claude/agents/ticket-deliverer.md` finds nothing (under Checks).

Final review (diff mode, step 9): CRITICAL 0, WARNING 1, SUGGESTION 2; each of AC1 to AC5 verified by reading SKILL.md and `ticket-deliverer.md`, clause by clause for AC1, AC3, and AC5, with no contradiction of the playbook.

- WARNING, no decision-log entry yet: written in step 10, "TASK-DLV-03 is delivered".
- SUGGESTION, a missing comma in the epic's list of wrappers: fixed.
- SUGGESTION, the skill's parenthetical naming the stops restates what the playbook says: kept, since AC4 itself names the same stops and the playbook stays the one source of what they mean.

Reviewed commit: 57ec84a70077d012bbf10acf0c18a26faa947416
CRITICAL: 0, WARNING: 1, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS, 427 tests passed (on the reviewed commit); `python3 scripts/backlog_check.py`: 0 errors after the capture edits.
- `gate red`: not run; an untestable task has no tests (Variants, Tasks).
- By hand: `grep -nE '^(model|tools):' template/claude/agents/ticket-deliverer.md` finds nothing; both files parse as YAML frontmatter; no `DLV-`, `TASK-`, or `AC<n>` ID in the new skill and agent text (the one `TASK-CI-01` is the skill's existing example of an ID); the root copies came through `python3 init.py update --source . --yes` and `doctor` passed.
- Not verified, and not tried: a real `/deliver all` run (subagent start, resume by ID, the guard's hand-back round trip), and a headless run under the `CONTRIBUTING.md` command; SPK-DLV-04 holds the headless part.
