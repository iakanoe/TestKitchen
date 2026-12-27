---
name: deliver
description: >-
  Deliver backlog tickets end to end in this repository, following playbooks/deliver.md. Pick deterministically, plan from the acceptance criteria, write failing tests and gate them, implement, check, get fresh-context reviews, record every gap and decision, open the change request, merge on green through the merge gate (as the autonomy setting allows), and verify. When nothing is ready, hand off to /define. Use for "/deliver US-PAY-03", "/deliver next", "/deliver all", "/deliver all hands-free" (for a person who is away: a stop parks the ticket and the run goes on), or any request to work through the backlog, take the next ticket, or build a ticket.
argument-hint: "[ticket ID | next | all [hands-free]]"
---

# Deliver

Follow `playbooks/deliver.md`. Read it in full first, then `CONTRIBUTING.md`, `AGENTS.md`, and `backlog/README.md`, with the file-read tool, one file per call, never combined with other commands in one shell call: a combined call can overflow into a saved file that is then read a second time. It is the process; this file adds only what is specific to Claude Code.

## Arguments

- A ticket ID (`US-PAY-03`, `TASK-CI-01`, `SPK-PAY-01`, `DEC-PAY-02`): deliver that ticket in the current session.
- `next`, or no argument: deliver the ticket `python3 scripts/deliver.py next` names, in the current session.
- `all`: repeat until nothing is ready and the hand-off to define leaves nothing to do, or a question needs the person. Each ticket is delivered by its own subagent (below).
- `all hands-free`: `/deliver all` for a person who is away, as "Under `/deliver all hands-free`" below says.
- `hands-free` is accepted only as `all hands-free`, with nothing after it. In any other form (after a ticket ID or `next`, before `all`, alone, or followed by more arguments), refuse, saying that `hands-free` follows `all` only.

Keep a task list of the playbook's steps for the current ticket.

## Under `/deliver all`

The `all` line of "Arguments", the bullets of this section, the "Questions" and "Hand-off" bullets and the "Headless" line of "Claude Code mechanics" describe `/deliver all` without `hands-free`; "Under `/deliver all hands-free`" is the one part this sentence does not cover.

The playbook's "Under `/deliver all`" is the process; this is how Claude Code runs it.

- **One subagent per ticket.** Start one `ticket-deliverer` subagent (`.claude/agents/ticket-deliverer.md`) for each ticket, one at a time. Wait for its return, and start the next only after the previous one has returned its closing `RESULT:` line: a subagent may start in the background, so do not move on before it returns. Give it only what the playbook lets a helper be given: the ticket ID, this request, word for word with the ID filled in, "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`." (a paraphrase does not make it a helper), and, on a resume, each question with its answer. Never give it anything from earlier tickets.
- **What it returns.** The first ticket, and each next one, come from `python3 scripts/deliver.py next`. Read the `RESULT:` line that ends each subagent's final message, a resumed one's included. The playbook says what each value means, what stops the run (a missing or other line, the same ticket named again, a failing `next`), and the hand-off to define and the closing status; this file does not restate them, except what to do after `RESULT: question`.
- **After `RESULT: question`.** Ask the person what the subagent returned (a question, an approval, or what stopped it) in one AskUserQuestion round, as "Questions" below says; an open decision gets its full decision round from the subagent's brief. Pass each question with its answer back by resuming that same subagent by its ID (SendMessage). If a subagent cannot be started or resumed (the call errors, or the subagent no longer exists), stop `/deliver all` with a report of what was returned. Headless, print what the subagent returned and stop.
- **A step handed back.** In a subagent the guard denies what it would ask the person about, and its reasons end with the line "hand this step back to the main session" (the guard's own fixed line; change it only together with this file and the agent file). The subagent then ends with `RESULT: question`, quoting the exact command or edit, why it was refused, and the guard's reasons. Headless, print that and stop. Otherwise run that step yourself (the guard asks the person here), and resume the subagent with the step and its outcome: done, denied by your own guard, or declined by the person. It does not repeat the step.

## Under `/deliver all hands-free`

The playbook's "Hands-free" section is the process. In Claude Code:

- Never use AskUserQuestion, and never resume a subagent.
- Start each helper, a `ticket-deliverer` subagent, with this request, word for word with the ID filled in: "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`." Wait for each helper's return before starting the next: a subagent may start in the background.
- Never run a step a guard handed back. Before the merge the helper parks that step, ending with `RESULT: question`, its park comment quoting the exact command or edit, why it was refused, and the guard's reasons; after the merge it halts, ending with `RESULT: halt`. The sandbox opt-in `KITCHEN_GUARD_SANDBOX` is not required.
- Set no limit of your own: the caller bounds the run with a budget and a timeout.

## Claude Code mechanics

- **Reviews.** Run the `ticket-reviewer` subagent (`.claude/agents/ticket-reviewer.md`) for each review: a fresh context on the session's model. Give it only the inputs `playbooks/review.md` lists for the mode, never your reasoning or conclusions.
- **Questions.** Ask every open question in one round with AskUserQuestion, one question per decision, your recommendation as the first option marked "(recommended)". Put context the options can't hold (what is already fixed, what each option costs) in your message before the call.
- **Hand-off.** When `deliver.py next` prints `NEXT none`, follow the playbook's hand-off using `/define` (`.claude/skills/define/SKILL.md`): the `DECIDE` list, then the `REFINE` list, then ask what to build next.
- **The guard.** `.claude/hooks/guard.py` checks every shell command and edit. Pushes and merges must be plain commands; the only merge is what `deliver.py merge-command` prints, alone in its call, and the guard runs `deliver.py gate merge` before it. Edits to protected paths ask the person (`docs/decision-log.md` is the one `docs/` file that does not, for appends: an Edit or MultiEdit call or a shell append; a Write call or a command that replaces or removes it asks). A denial is final: fix the cause, never work around it.
- **Model.** This skill, the reviewer, and the deliverer set no model: they run on the model chosen for the session.
- **Headless** (`claude -p "/deliver all"`): AskUserQuestion is unavailable and the guard's asks become refusals. Print the questions or decision briefs and stop, as the playbook says.
