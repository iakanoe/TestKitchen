---
id: TASK-DLV-15
type: task
title: Add the hands-free section to the deliver playbook
epic: EP-DLV
source_reqs: [DLV-R81, DLV-R92, DLV-R84, DLV-R95, DLV-R89]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-27
---

Change `template/playbooks/deliver.md` so that a person who is away can run `/deliver all hands-free`: a stop that needs the person parks the ticket and the run goes on. This task is the main context's half. The helper's half (parking, halting, freeing a parked ticket) is TASK-DLV-17, the skill and agent half is TASK-DLV-16, and the guides are TASK-DLV-14.

## Acceptance criteria

- AC1: `template/playbooks/deliver.md` has a "Hands-free" section, under "Under `/deliver all`", and a row for `/deliver all hands-free` in its Commands table (other agents are asked to follow the section by name). The section says that it wins wherever it differs from the rest of the playbook, and names what it overrides:
  - an agent that cannot start a fresh context does not deliver in its own session;
  - the main context asks the person after `RESULT: question`, and a helper that cannot be resumed ends the run;
  - a helper that stops for a question stays on its ticket's branch to be resumed ("One checkout", "A helper's stop"), and a helper's stop is returned for the person to answer ("Stop and ask");
  - a run with nothing ready asks what to build next, or prints briefs and stops when headless, and the run ends when a question needs a person.

  It gives the helper's request "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`." and says that this request starts a helper, to which everything the playbook says of a helper applies except what the section overrides; that only an agent started by it parks (a helper started by the plain request returns its stop and awaits its resume, and any other agent stops, asks, and waits, as the rest of the playbook says); that `hands-free` follows `all` only; and that being headless alone does not start the mode.
- AC2: The section tells the main context to:
  - refuse to start on `host: manual` (a park needs a change request to hold its comment) and under `autonomy: supervised` (every ticket would stop for approval and be parked), saying each reason that applies;
  - never decide, refine, mark a ticket ready, or run the hand-off to define;
  - say that the caller bounds the run with a budget and a timeout, that the mode's own end is `NEXT none`, and that a run the caller cuts off is not handled specially;
  - before each `deliver.py next` call, the first included, check that the checkout is on the default branch with nothing uncommitted, then run `git pull --ff-only <remote> <default>` (the remote from `kitchen.yml`), and end the run with a report when the check or the pull fails;
  - after `RESULT: finished` or `RESULT: ready to merge`, or after `RESULT: question` (asking no one), take the next ticket from `deliver.py next`;
  - after `RESULT: halt`, a missing or other line, or a helper that cannot be started (an agent that cannot start a fresh context included), or when `next` fails or names the ticket just delivered again, end the run with a report naming the ticket, when there is one, and what stopped the run, including what the helper returned; that report prints no `deliver.py status`;
  - when nothing is ready, print, in this order, `deliver.py status`, the `DECIDE` and `REFINE` lines `next` printed (none, when `next` printed none), the tickets this run parked (from the helpers' returns) and any `RELEASE` line `next` printed, and never start `/release`.
- AC3: The root `playbooks/deliver.md` equals the template and `kitchen.lock` is current, after `python3 init.py update --source . --yes`, and `python3 init.py doctor` passes.

## Notes

- Defined 2026-12-26 and restructured 2026-12-27 (decision log, "The hands-free deliver mode is defined", "The hands-free drafts are restructured", "The hands-free drafts are reviewed again" and "The hands-free drafts are reviewed a third time"). An untestable task: the final review verifies each criterion by reading the file (decision log, "Review-only work stays in untestable tasks"). The text cites no ticket or requirement ID of this repository, since the playbook is installed into other projects. AC1 and AC2 are compound and are checked clause by clause, as TASK-DLV-06 does.
- By the owner's reading of 2026-12-27, TASK-DLV-06 AC1, AC3, AC4, AC5 and AC7, TASK-DLV-03 AC1, AC3 and AC5, US-DLV-23 AC3 and AC4, and US-DLV-37 AC4 describe `/deliver all` without `hands-free`; none is crossed out and no `replaces:` is listed. AC1 makes the section say so.
- One choice that no requirement states is made here, and the owner saw it: a run that ends early prints no `deliver.py status`. The order (check, pull, then `next`) is DLV-R95's.
- The `RELEASE` line is stated as "any `RELEASE` line `next` printed", since `next` prints one only once US-DLV-47 or TASK-DLV-12 ship.
- Until TASK-DLV-17 is delivered the section has no park or halt rules, and nothing in the skill, the agent or the guides points to it (they follow TASK-DLV-17); only a person asking an agent by name could reach it.
- TASK-DLV-17 edits the same file and follows this task.
- The root copy changes only through `init.py update`, never by hand.

## Open questions

- None. The owner is named in the front matter.
