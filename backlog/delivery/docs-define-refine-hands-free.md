# Delivery record: docs/define-refine-hands-free

- Branch: `docs/define-refine-hands-free`
- Ticket: None
- Change request: #115 https://github.com/iakanoe/TestKitchen/pull/115

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Restructures the hands-free drafts after five ticket reviews: two stories retired, their criteria moved into tasks, a halt line and a host story added (DLV-R88, DLV-R89, HOST-R30).

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define refine` on 2026-12-27 (three decision rounds in the decision format, a table of four, one warning about done criteria answered with a decision, and a checkpoint that showed every text before it was written):

- `docs/requirements/DLV-delivery.md`: DLV-R88 (a helper's `RESULT: halt`, and the main context's checkout check), DLV-R89 (refuse `autonomy: supervised`); wording edits to DLV-R81, DLV-R82 and DLV-R86 (the `PARKED: <one-line reason>` first line, the closing report lists this run's parks, the argument follows `all` only); one sentence added to DLV-R70 saying it describes `/deliver all` without `hands-free`.
- `docs/requirements/HOST-hosts.md`: HOST-R30 (each adapter lists open draft change requests with their comments).
- `backlog/DLV-delivery/US-DLV-49-run-deliver-all-hands-free.md` and `US-DLV-50-park-a-ticket-that-needs-a-person.md`: deleted; the IDs are retired and never reused.
- `backlog/DLV-delivery/TASK-DLV-15-add-the-hands-free-section-to-the-deliver-playbook.md` and `TASK-DLV-16-tell-the-deliver-skill-and-the-helper-agent-about-hands-free.md` (new, `draft`, `owner: TBD`), and `TASK-DLV-14-describe-the-hands-free-mode.md` (rewritten for the guides, blocked by TASK-DLV-16 and SPK-DLV-09).
- `backlog/DLV-delivery/US-DLV-51-list-parked-tickets-in-status.md` (rewritten, blocked by US-HOST-16), `backlog/HOST-hosts/US-HOST-16-list-open-draft-change-requests-with-their-comments.md` (new, `draft`), and `backlog/DLV-delivery/SPK-DLV-09-run-hands-free-overnight-in-bypass-mode.md` (rewritten).
- `docs/decision-log.md`: one entry, listed under Decisions.

Contradicting a done criterion: yes, 11 live criteria of TASK-DLV-06 (AC1, AC3, AC4, AC5, AC7), TASK-DLV-03 (AC1, AC3, AC5), US-DLV-23 (AC3, AC4) and US-DLV-37 (AC4), which the mode contradicts or narrows. They were shown to the owner before anything was written, and the owner chose a narrowing reading: they describe `/deliver all` without `hands-free`, with no `replaces:`, as on 2026-11-27 for the guard's subagent rule. The record of the previous change request (#114) said "none" for this; that was wrong and the log entry corrects it.

No ADR applies. The requirement wording, the ticket numbers and the `wip` commit stay the agent's, confirmed by the owner with a yes to the exact text.

## Gaps found

- TASK-DLV-15, TASK-DLV-16, TASK-DLV-14, US-DLV-51, US-HOST-16: new or rewritten drafts with `owner: TBD`. Each is reviewed again before it is `refined`, and a person sets the owner when confirming.
- US-HOST-16: the GitLab commands that list draft merge requests and their notes are unchecked (`glab` is not installed here); its open question names SPK-HOST-01.
- SPK-DLV-09: still draft; it needs a person's terminal and waits for TASK-DLV-16.

## Decisions

- The two hands-free stories are retired and their criteria move into tasks, by the pattern of TASK-DLV-06 and TASK-DLV-03. Log: The hands-free drafts are restructured
- A helper ends with `RESULT: halt` for a step-1 stop and a stop after the merge; the main context checks the checkout before each helper. Log: The hands-free drafts are restructured
- `deliver.py status` lists parked tickets through a host-adapter story (HOST-R30, US-HOST-16). Log: The hands-free drafts are restructured
- The 11 done criteria are read as describing `/deliver all` without `hands-free`, with no `replaces:`. Log: The hands-free drafts are restructured

## Platform changes

- None

## Test changes

None

## Review report

Five ticket-mode reviews ran in fresh contexts on the five drafts before this change (US-DLV-49: CRITICAL 4, WARNING 3, SUGGESTION 4; US-DLV-50: 3, 5, 2; US-DLV-51: 3, 5, 2; TASK-DLV-14: 3, 5, 3; SPK-DLV-09: 2, 7, 4). This change answers them. The rewritten and new tickets are not reviewed again here: each gets a new ticket-mode review in the next refinement round before it is `refined`. No code or test file changed, so there is no diff review.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `python3 scripts/deliver.py check`: PASS (660 passed), run on the working tree of commit 5b862ec.
- By hand: read in full before proposing the contradiction warning: the criteria of TASK-DLV-06, and the criteria of US-DLV-23 and US-DLV-37; TASK-DLV-03 from the previous round; `docs/requirements/HOST-hosts.md`, US-HOST-15 and the host epic. The GitHub flag `--draft` and the fields `number`, `headRefName` and `comments` were checked against the installed `gh pr list --help`; `glab` is not installed, so the GitLab calls are unchecked.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
