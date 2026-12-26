# Delivery record: docs/define-hands-free

- Branch: `docs/define-hands-free`
- Ticket: None
- Change request: #114 https://github.com/iakanoe/TestKitchen/pull/114

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the hands-free deliver mode: `/deliver all hands-free` parks a ticket that needs a person and goes on to the next (DLV-R81 to DLV-R87), with four draft tickets and a draft spike.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define change` on 2026-12-26 (three decision rounds in the decision format, a table of five rows, and a checkpoint that showed every text before it was written, including a correction made while drafting):

- `docs/requirements/DLV-delivery.md`: DLV-R81 (the mode, its request to a helper, what it never does, its closing report), DLV-R82 (a park: branch, draft change request, `PARKED:` comment, an early claim, a `wip` commit), DLV-R83 (the four stops that end the run), DLV-R84 (refuses `host: manual`), DLV-R85 (a person frees a parked ticket; no agent continues it), DLV-R86 (`status` lists parked tickets), DLV-R87 (the texts name the isolation boundary and what is not verified).
- `backlog/DLV-delivery/US-DLV-49-run-deliver-all-hands-free.md`, `US-DLV-50-park-a-ticket-that-needs-a-person.md`, `US-DLV-51-list-parked-tickets-in-status.md`, `TASK-DLV-14-describe-the-hands-free-mode.md` (new, `draft`, `owner: TBD`), and `SPK-DLV-09-run-hands-free-overnight-in-bypass-mode.md` (new, `draft`, `assignee_type: human`).
- `backlog/DLV-delivery/epic.md`: `## Open` lists SPK-DLV-09.
- `docs/decision-log.md`: one entry, listed under Decisions.

Contradicting a done criterion: none. DLV-R82 departs from DLV-R70's "a stop before the freeze commit leaves test files uncommitted" for the hands-free mode only, which the owner confirmed at the checkpoint; DLV-R70 itself is unchanged.

No ADR applies. The requirement wording, the ticket numbers, and the `wip` commit as the way to keep the next ticket's checkout clean are the agent's; the owner confirmed them with a yes to the exact text. Corrected while drafting: the brief had listed "continue a parked branch in a new session" as a follow-up, which contradicts the owner's 2026-12-01 decision (DLV-R66 superseded by DLV-R70), so it was dropped and DLV-R85 says no agent continues a parked ticket.

## Gaps found

- US-DLV-49: new draft; the mode is not built. It needs an owner and its own refinement.
- US-DLV-50: new draft; a park is not built. It needs an owner and its own refinement.
- US-DLV-51: new draft; `status` does not list parked tickets until it is delivered. `hosts.py` reads no change-request comments, so a host-adapter story may have to come first; its open question says so.
- TASK-DLV-14: new draft; the playbook, skill, agent file, `CONTRIBUTING.md` and guides do not describe the mode until it is delivered. It waits on US-DLV-49 and US-DLV-50.
- SPK-DLV-09: new draft; whether the guard's denials hold under bypass permissions, whether the sandbox variable set in `settings.local.json` reaches the hook, and what `--max-turns` counts are not verified. It waits on US-DLV-49 and US-DLV-50 and needs a person's terminal.

## Decisions

- A parked ticket lives on its own branch and draft change request with a `PARKED:` comment, and nothing about it reaches the default branch. Log: The hands-free deliver mode is defined
- Every stop of one ticket parks it, except a failed CI run or broken behavior on the default branch after a merge, an unclean checkout, a failing `next`, and `next` naming the ticket just delivered again, which end the run. Log: The hands-free deliver mode is defined
- The mode is the argument `hands-free` of `/deliver all`, never started by being headless, and it refuses `host: manual`. Log: The hands-free deliver mode is defined
- A park commits what is uncommitted as `wip: <ID> parked` and pushes it, so the next ticket starts on a clean checkout; a person frees a parked ticket and no agent continues it. Log: The hands-free deliver mode is defined

## Platform changes

- None

## Test changes

None

## Review report

No fresh-context review ran. The change writes requirement lines, five draft tickets and one log entry; no code or test file changed, so there is no diff review, and no ticket was refined, so there is no ticket-mode review. The five tickets are drafts and are reviewed in their own refinement. The requirement and ticket texts were shown to the owner in full and written only after a yes.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `python3 scripts/deliver.py check`: PASS (660 passed), run on the working tree of commit 9a3f920.
- By hand: read in full before proposing: `docs/product.md`, `docs/requirements/CONF-configuration.md`, `kitchen.yml`, `playbooks/deliver.md` and `playbooks/define.md` (this session), `guide/agents.md`, `guide/configuration.md`, `guide/workflow.md`, `backlog/DLV-delivery/epic.md`, `backlog/GRD-guard/epic.md`, SPK-DLV-04, SPK-DLV-05, SPK-DLV-06, TASK-DLV-03, the `deliver` skill and the `ticket-deliverer` agent. Facts about Claude Code (bypass mode, subagent inheritance, `--max-budget-usd`, `env` in settings) come from a docs agent's reading of code.claude.com and were not run here; the draft spike holds them. One miss came from that reading and is corrected in the log entry: the owner's 2026-12-01 decision against continuing a stopped ticket.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
