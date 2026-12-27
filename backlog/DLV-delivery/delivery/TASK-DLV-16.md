# Delivery record: TASK-DLV-16

- Branch: `task-dlv-16-tell-the-deliver-skill-and-the-helper-agent-about-hands-free`
- Ticket: TASK-DLV-16
- Change request: #120

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-16 Tell the deliver skill and the helper agent about hands-free (requirements DLV-R70, DLV-R81, DLV-R95, DLV-R93). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| TASK-DLV-16/AC1 | Untestable: final review reads `template/claude/skills/deliver/SKILL.md`: the argument list's separate bullet (gives `all hands-free`, points to the section), `argument-hint`, `description`, and the refusal for each other form (after a ticket ID or `next`, before `all`, alone, followed by more arguments) saying `hands-free` follows `all` only |
| TASK-DLV-16/AC2 | Untestable: final review reads the new section after "Under `/deliver all`" clause by clause (never AskUserQuestion, never resumes; each helper a `ticket-deliverer` subagent; the request word for word; waits for each return; never runs a handed-back step; park before the merge with `RESULT: question` and the comment quoting command or edit, why refused, guard's reasons; halt after the merge with `RESULT: halt`; sandbox opt-in not required; no limit of its own, caller's budget and timeout; pointer for the rest, nothing restated; no backlog or requirement ID) |
| TASK-DLV-16/AC3 | Untestable: final review reads the one sentence at the top of "Under `/deliver all`" and the parts it names |
| TASK-DLV-16/AC4 | Untestable: final review reads `template/claude/agents/ticket-deliverer.md` (both requests in the description and the helper rule; hands-free helper parks or halts, never waits, expects no resume; park comment content for a handed-back step before the merge, halt after it; the resume bullet for the plain request only; no ID) |
| TASK-DLV-16/AC5 | Untestable: `python3 init.py update --source . --yes`, `diff` of both file pairs (empty), `--dry-run` (nothing to add or update), `sha256sum` of both root files equal to `kitchen.lock`, `python3 init.py doctor` |

Files: `template/claude/skills/deliver/SKILL.md`, `template/claude/agents/ticket-deliverer.md`; `.claude/skills/deliver/SKILL.md`, `.claude/agents/ticket-deliverer.md` and `kitchen.lock` through `init.py update` only; `docs/decision-log.md` (a new entry at the top with the wording I choose); the ticket's status.

Data changes: none. Interfaces: the `hands-free` argument of the `/deliver` skill (run by the person who starts it) and the second helper request of the `ticket-deliverer` agent. No changelog entry (TASK-DLV-14 holds it). The texts cite no ticket or requirement ID of this repository.

Constrained by: no accepted ADR. Open DECs (DEC-DEF-08, DEC-DLV-09, DEC-DLV-10, DEC-INST-06) are unrelated.

## Gaps found

- Nothing checks that installed skill and agent frontmatter parses: SPK-INST-02.

## Decisions

- The wording of the skill and agent texts, `ticket-deliverer` named in the new section, and the folded descriptions. Log: TASK-DLV-16: hands-free in the deliver skill and helper agent

## Platform changes

- None

## Test changes

None

## Review report

Plan review (CRITICAL 0, WARNING 1, SUGGESTION 1):

1. WARNING: nothing said a hands-free run starts `ticket-deliverer` subagents. Fixed: the new section names it.
2. Decisions said "None" while a log entry was planned. Fixed.

Final review, first pass at 47a66fe (CRITICAL 2, WARNING 0, SUGGESTION 1):

1. CRITICAL: the skill's frontmatter no longer parsed. Fixed with a folded block.
2. CRITICAL: the agent's frontmatter no longer parsed. Fixed the same way.
3. SUGGESTION: nothing checks frontmatter. Filed as SPK-INST-02.

Final review, second pass: nothing left to fix.

Reviewed commit: aa4bfa10f570d15439e2173306a889449691fcae
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Checks

- `python3 scripts/deliver.py check`: PASS, 660 passed.
- `gate red`: not run, untestable task.
- By hand: both root files equal their templates and their `kitchen.lock` hashes; `init.py doctor` passes; every skill and agent frontmatter parses with PyYAML.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
