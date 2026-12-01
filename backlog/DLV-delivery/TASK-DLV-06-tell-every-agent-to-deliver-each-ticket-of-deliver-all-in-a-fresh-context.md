---
id: TASK-DLV-06
type: task
title: Tell every agent to deliver each ticket of /deliver all in a fresh context
epic: EP-DLV
source_reqs: [DLV-R31, DLV-R36, DLV-R39, DLV-R52, DLV-R67, DLV-R68, DLV-R70]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Change the delivery playbook so that `/deliver all` delivers each ticket in a fresh context where the agent can start one, so that such a helper returns a stop for the person instead of waiting, and so that the checkout is left on the default branch when a ticket stops at "ready to merge". Later tickets then stop carrying earlier tickets' context and cost. The Claude Code skill and agent that use this are TASK-DLV-03.

## Acceptance criteria

- AC1: `template/playbooks/deliver.md` tells the agent, under `/deliver all`, to pick each ticket, run the hand-off to define, and print the closing status in the main context, and to deliver each ticket, one at a time, in a fresh context where it can start one (a subagent or a new session), given only the ticket ID, the request to deliver it by following `playbooks/deliver.md` as a helper under `/deliver all`, and, when resuming it after a question, each question with the person's answer, never anything from earlier tickets.
- AC2: `template/playbooks/deliver.md` tells an agent that cannot start a fresh context to deliver the tickets one after another in the same session.
- AC3: `template/playbooks/deliver.md` tells an agent that it is a helper only when the request that started it says so (a delivery as a helper under `/deliver all`), and that only a helper returns a stop for the person instead of waiting (AC4); any other agent, including one a person asks to "deliver <ID> following `playbooks/deliver.md`", stops, asks, and waits as the playbook says.
- AC4: `template/playbooks/deliver.md` tells a helper that, at a stop-and-ask (a question, an approval when supervised, or any other stop that needs the person, such as a gate that keeps failing or a failed CI run or deploy), it commits and pushes the work it has, if any (never a second `test: <ID> failing tests` commit: the freeze is one commit), and returns the question, or a description of what stopped it, to the context that started it instead of waiting, and that its final message ends with one line: `RESULT: finished` (the ticket is closed as the playbook says for its type), `RESULT: ready to merge` (it stopped there as the autonomy level or the manual host requires), or `RESULT: question` (it stopped for the person).
- AC5: `template/playbooks/deliver.md` tells the agent that, when a ticket stops at "ready to merge", it switches to the up-to-date default branch before the next ticket starts (a helper does it after it has reported the change request, its head sha, and the gate result, and before it writes its `RESULT:` line), and that this is the one switch away from unmerged work that the "One checkout" ground rule and the matching line of "Never" allow.

## Notes

- Split from TASK-DLV-03 on 2026-12-01, with the owner's yes (decision log, "How TASK-DLV-03 was refined and split"): this task holds the playbook criteria (TASK-DLV-03's former AC1 and AC2, the helper marker, the return of a stop, and the switch at "ready to merge"), and TASK-DLV-03 holds the Claude Code skill and agent file, and waits on this task. The playbook is the part every agent follows; the skill and the agent file are Claude Code's.
- An untestable task: the final review verifies each criterion by reading the playbook (DLV-R37; decision log, "Review-only work stays in untestable tasks"). A criterion that bundles several clauses (AC4, AC5) is checked clause by clause, as TASK-DLV-04's Notes do for its AC5.
- Decided 2026-12-01 by Ianick Noejovich: the switch to the default branch at "ready to merge" goes into the playbook for every agent (DLV-R67, AC5, which adds to DLV-R36: it returns to the default branch after a merge); a helper ends with a `RESULT:` line so the main context can tell the three outcomes apart (DLV-R68, AC4); an agent is a helper only when its request says so, so a person's plain `/deliver <ID>` still stops, asks, and waits (AC1, AC3). After the third ticket-mode review he also dropped the replacement helper that continues a stopped ticket: a helper that cannot be resumed stops `/deliver all` with a report (DLV-R70, which supersedes DLV-R55 and DLV-R66). Continuing another helper's half-done ticket would have needed more rules: the plan and review reports are not stored in the repository before step 11 (and not at all on the manual host), steps 8 to 14 leave no commits, a ticket that skips steps (an untestable task, a hotfix) shows markers that are never there, and half-written code can sit in the tree.
- AC5's switch: `gate merge` runs from a checkout of the change request's head (US-DLV-17/AC1), so the helper reports the gate result before it switches; on `pr` or `supervised` autonomy, and on the manual host, a person merges later from their own checkout.
- Which stops end `RESULT: question`: every stop for the person, a question or any other (AC4), so that the main context can ask the person what to do with the reason in hand (TASK-DLV-03/AC3).
- Related criteria, compatible: US-DLV-31/AC1 and AC3 (stop, ask, and note in the draft change request what is waiting) still hold for any agent that is not a helper, and a helper commits and pushes before it returns (AC4); US-DLV-28's step 14 still returns to the default branch after a merge; US-DLV-37/AC1 and US-DLV-23/AC3 are not contradicted (`/deliver all` still repeats until nothing is ready, and tickets waiting for a person's merge still don't block it).
- The root copy (`playbooks/deliver.md`) is an installed release: it changes only through `init.py update`, never by hand.

## Open questions

- None. The decision log records the decisions this task implements.
