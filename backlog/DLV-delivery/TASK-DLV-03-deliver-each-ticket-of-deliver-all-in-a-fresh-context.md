---
id: TASK-DLV-03
type: task
title: Deliver each ticket of /deliver all in a fresh context
epic: EP-DLV
source_reqs: [DLV-R39, DLV-R46, DLV-R52, DLV-R54, DLV-R55, DLV-R68, DLV-R69, GRD-R36]
blocked_by: [TASK-DLV-06]
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Change the `/deliver` skill and add a `ticket-deliverer` agent, so that `/deliver all` delivers each ticket in a fresh context, and the skill and the agent read their files one per call. Later tickets then stop carrying earlier tickets' context and cost. The playbook half is TASK-DLV-06.

## Acceptance criteria

- AC1: `template/claude/skills/deliver/SKILL.md` tells the agent to read `playbooks/deliver.md` in full first, then `CONTRIBUTING.md`, `AGENTS.md`, and `backlog/README.md`, with the file-read tool, one file per call, never combined with other commands in one shell call; under `/deliver all`, to start one `ticket-deliverer` subagent per ticket, given only what TASK-DLV-06/AC1 lets a fresh helper be given, starting the next only after the previous one finished (AC4); and, for `/deliver <ID>` and `/deliver next`, to deliver in the current session.
- AC2: `template/claude/agents/ticket-deliverer.md` sets no model and no tools list, and tells the subagent to read its files as AC1 says; to follow `playbooks/deliver.md` for the one ticket it was given, including TASK-DLV-06/AC3 to AC5; to keep the skill's Claude Code mechanics (the guard, a denial is final, plain push and merge commands); and to run its reviews through the `ticket-reviewer` subagent (DLV-R69).
- AC3: `template/claude/skills/deliver/SKILL.md` tells the main session to ask a returned question or approval in one AskUserQuestion round (an open DEC gets its full decision round, as the playbook says) and pass each question with its answer back by resuming that same subagent; when resuming fails (the call errors, or the subagent no longer exists), to start a new `ticket-deliverer` subagent for that ticket, asked to continue it, with each question and its answer (TASK-DLV-06/AC1 and AC3); and, headless, to print the question and stop.
- AC4: `template/claude/skills/deliver/SKILL.md` tells the main session to read the `RESULT:` line that ends a subagent's final message (TASK-DLV-06/AC4, DLV-R68): after `RESULT: finished` or `RESULT: ready to merge`, to pick the next ticket with `deliver.py next`; after `RESULT: question`, to do AC3 or AC5; and to stop `/deliver all`, with a report of what the subagent returned, when the line is missing or says anything else, or when `deliver.py next` names the ticket just delivered again (it did not finish).
- AC5: `template/claude/skills/deliver/SKILL.md` and `template/claude/agents/ticket-deliverer.md` tell the main session and the subagent that, when the guard refuses a step in a subagent and says to hand it back (GRD-R36), the subagent ends with `RESULT: question` naming the step and why, and the main session runs that step itself (the guard asks the person there) and then resumes the subagent with the result.

## Notes

- Replaces US-DLV-42, retired and never reused (decision log, "The fresh-context story becomes a task"). An untestable task: the final review verifies each criterion by reading the files (DLV-R37; decision log, "Review-only work stays in untestable tasks").
- The worker is the dedicated `ticket-deliverer` agent, and a subagent that cannot be resumed is replaced by a new one (decision log, "TASK-DLV-03 names its worker agent and when a ticket is finished"). DLV-R69 states what the agent file holds.
- The root copies (`.claude/skills/deliver/SKILL.md`, `.claude/agents/`) are an installed release: they change only through `init.py update`, never by hand.
- Documents that name the Claude Code agents and need `ticket-deliverer` added (step 10): `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md` (the Claude Code part of "Running it"), `guide/install.md` (the installed-files table), and `guide/agents.md`.
- The agent file sets no model, like the skills and the reviewer (DLV-R46), and no tools list, so it can start the `ticket-reviewer` subagent (decision log, "TASK-DLV-03 settles the checkout, the agent file, and DLV-R55").
- Measured on the US-DLV-38 delivery run (2026-11-26, desktop app): about 1.61M effective tokens (first reported as 2.37M; decision log, "The US-DLV-38 run cost about 1.61M effective tokens, not 2.37M"); the context reached 254k tokens on that one ticket. A combined `cat playbooks/deliver.md && deliver.py next` call overflowed into a saved file that was then read a second time.
- Documented on code.claude.com (sub-agents and hooks pages, checked 2026-11-26): a subagent starts with a fresh context and may start subagents up to three levels deep; a returned subagent can be resumed by its ID through `SendMessage`, keeping its full history; `PreToolUse` hooks from project settings run on a subagent's tool calls; `AskUserQuestion` is always removed from subagents, so the main session asks and runs the hand-off to define. Not documented: resuming a subagent in a headless `claude -p` run (headless prints the question and stops, so it doesn't need to).
- AC4 follows step 14 and the autonomy rules (DLV-R36: change requests waiting for a person's merge don't block `/deliver all`) and applies DLV-R39 (stop and ask) to a subagent that stops for any other reason. A subagent never delivers a decision ticket: a DEC needs a person to choose, `deliver.py next` never picks one, and decision tickets come only through the hand-off to define in the main context. A question that is an open DEC, met mid-ticket, is not a DEC ticket: it is asked like any question (AC3) and the answer goes back to the subagent.
- AC4 does not trust the subagent's word alone: `deliver.py next` picks from the repository, so a ticket that did not finish is picked again, and that stops the run. A `RESULT: ready to merge` ticket is skipped by `next` because its branch is taken.
- AC5 is the consumer of GRD-R36 that DEC-GRD-05 names: in a subagent the guard denies what it would ask (a retry is denied again, since every ask becomes a deny), so the step goes back to the main session, where the person is asked, and the subagent continues with the result.
- Documented on code.claude.com (sub-agents page, checked 2026-11-26): background subagents surface every permission prompt in the main session, and foreground subagents pass prompts through; neither denies on its own.
- The `/define` half of DLV-R54 is TASK-DEF-05 (EP-DEF owns the define skill).
- Related criteria, compatible: US-DLV-37/AC3 already holds the one-round, recommendation-first rule for the skill (AC3 here adds only what happens to a returned question); US-DLV-31/AC1 and AC3 (stop, ask, and note what is waiting in the draft change request) still hold, since a subagent commits and pushes before it returns (TASK-DLV-06/AC4); US-DLV-37/AC1 and US-DLV-23/AC3 are not contradicted (`/deliver all` still repeats until nothing is ready, each ticket's subagent reads the playbooks in full, and tickets waiting for a person's merge still don't block it).
- Refined 2026-12-01 with Ianick Noejovich (two rounds of ticket-mode reviews, decision log, "How TASK-DLV-03 was refined and split"): a subagent that cannot be resumed is replaced by a new one that continues on the checkout's branch (TASK-DLV-06/AC3, DLV-R66); the playbook half, including the switch to the default branch at "ready to merge" (DLV-R67), is TASK-DLV-06, which this task waits on; AC4 no longer mentions decision tickets; a subagent ends with a `RESULT:` line (DLV-R68); an open DEC met mid-ticket is asked like any question; a refused step is handed back (AC5); the agent file's rules are DLV-R69. This task's criteria were renumbered from AC1 (a draft that no test or code refers to).

## Open questions

- None. DEC-GRD-05 decided how the guard's asks reach the person, US-GRD-17 built it, and SPK-DLV-02 is done; the review points were settled on 2026-12-01 (see Notes).
