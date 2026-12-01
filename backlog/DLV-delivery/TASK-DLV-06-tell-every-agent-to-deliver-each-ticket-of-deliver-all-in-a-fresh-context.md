---
id: TASK-DLV-06
type: task
title: Tell every agent to deliver each ticket of /deliver all in a fresh context
epic: EP-DLV
source_reqs: [DLV-R31, DLV-R36, DLV-R39, DLV-R52, DLV-R55, DLV-R66, DLV-R67, DLV-R68]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Change the delivery playbook so that `/deliver all` delivers each ticket in a fresh context where the agent can start one, so that a new helper can carry on a ticket another one stopped on, and so that a helper returns a question instead of waiting. Later tickets then stop carrying earlier tickets' context and cost. The Claude Code skill and agent that use this are TASK-DLV-03.

## Acceptance criteria

- AC1: `template/playbooks/deliver.md` tells the agent, under `/deliver all`, to pick each ticket, run the hand-off to define, and print the closing status in the main context, and to deliver each ticket, one at a time, in a fresh context where it can start one (a subagent or a new session), given only the ticket ID and the request to deliver it by following `playbooks/deliver.md` (or, when resuming or replacing a helper after a question, to continue it, with each question and the person's answer), never anything from earlier tickets.
- AC2: `template/playbooks/deliver.md` tells an agent that cannot start a fresh context to deliver the tickets one after another in the same session.
- AC3: `template/playbooks/deliver.md`, in step 1 and in the matching bullet of "Stop and ask", tells an agent that was asked to continue a ticket to carry on from that ticket's own branch (the ticket file's name without `.md`, lowercased) when the checkout is on it, instead of stopping or creating the branch again, starting at the first step the branch does not show done: step 5 shows as a pushed `chore: start <ID>` commit, step 6 as the `test: <ID> failing tests` commit, step 7 as `feat:` or `fix:` commits, step 11 as the `docs: delivery record` commit; the plan and the review reports are read from the draft change request's description, and the checks and reviews that follow the last code commit are run again; a branch with no commits of its own starts again at step 2. An agent that was not asked to continue, on any other branch with unmerged work, or with uncommitted changes on any other branch, still stops.
- AC4: `template/playbooks/deliver.md` tells an agent delivering a ticket in a fresh context that, at a stop-and-ask (a question, an approval when supervised, or any other stop that needs the person, such as a gate that keeps failing or a failed CI run or deploy), it commits and pushes the work it has, if any, and returns the question, or a description of what stopped it, to the context that started it instead of waiting, and that its final message ends with one line: `RESULT: finished` (the ticket is closed as the playbook says for its type), `RESULT: ready to merge` (it stopped there as the autonomy level or the manual host requires), or `RESULT: question` (it stopped for the person).
- AC5: `template/playbooks/deliver.md` tells the agent that, under `/deliver all`, when a ticket stops at "ready to merge" it switches to the up-to-date default branch (its own branch is committed and pushed by then) before the next ticket starts, and that this is the one switch away from unmerged work that the "One checkout" ground rule and the matching line of "Never" allow.

## Notes

- Split from TASK-DLV-03 on 2026-12-01, with the owner's yes (decision log, "How TASK-DLV-03 was refined and split"): this task holds the playbook criteria (TASK-DLV-03's former AC1 and AC2, the step 1 exception a replacement helper needs, the return of a question, and the switch at "ready to merge"), and TASK-DLV-03 holds the Claude Code skill and agent file, and waits on this task. The playbook is the part every agent follows; the skill and the agent file are Claude Code's.
- An untestable task: the final review verifies each criterion by reading the playbook (DLV-R37; decision log, "Review-only work stays in untestable tasks").
- Decided 2026-12-01 by Ianick Noejovich: a helper that cannot be resumed after a question is replaced by a new one that continues the ticket on the branch the checkout is on (DLV-R55 stays as written, DLV-R66 adds the step 1 exception, AC3); that exception applies only to an agent asked to continue, so a plain `/deliver <ID>` on a leftover branch still stops (AC1 and AC3); the switch to the default branch at "ready to merge" goes into the playbook for every agent (DLV-R67, AC5, which adds to DLV-R36: it returns to the default branch after a merge); a helper ends with a `RESULT:` line so the main context can tell the three outcomes apart (DLV-R68, AC4).
- DLV-R66 carves its exception out of the stops DLV-R39 lists for "unmerged work" and out of step 1's first rule; AC3 names both places in the playbook (step 1 and "Stop and ask"), so the playbook does not contradict itself. AC5 names both the "One checkout" rule and the line of "Never" that repeats it.
- What a replacement helper can see: a question that arises before step 5 (the claim) leaves the ticket's branch on disk with no commits, and the plan in a body file outside the repository, so the replacement starts again at step 2 (AC3); after step 5 the draft change request's description holds the plan and, once filled, the review report. A helper resumed by its ID keeps its own plan. A question that is an open DEC is asked like any other (DLV-R62): the helper returns the decision brief and the answer goes back with the others. A DEC ticket itself is never delivered by a helper, since `deliver.py next` never picks one.
- Which stops end `RESULT: question`: every stop for the person, a question or any other (AC4), so that the main context stops `/deliver all` with the reason in hand instead of with a missing or unknown line.
- Related criteria, compatible: US-DLV-31/AC1 and AC3 (stop, ask, and note in the draft change request what is waiting) still hold, since a helper commits and pushes before it returns (AC4); US-DLV-28's step 14 still returns to the default branch after a merge; US-DLV-37/AC1 and US-DLV-23/AC3 are not contradicted (`/deliver all` still repeats until nothing is ready, and tickets waiting for a person's merge still don't block it).
- The root copy (`playbooks/deliver.md`) is an installed release: it changes only through `init.py update`, never by hand.

## Open questions

- None. The decision log records the decisions this task implements.
