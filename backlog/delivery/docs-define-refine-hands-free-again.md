# Delivery record: docs/define-refine-hands-free-again

- Branch: `docs/define-refine-hands-free-again`
- Ticket: None
- Change request: #116 https://github.com/iakanoe/TestKitchen/pull/116

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Reworks the hands-free drafts after two rounds of ticket reviews: a park leaves its change request as it is, `status` lists open change requests, a helper halts at any stop after the merge, and the guard probes become their own spike (DLV-R88, DLV-R90, DLV-R91, HOST-R31).

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define refine` on 2026-12-27 (a second decision round of three decisions and a table of five, then a checkpoint that showed every text before it was written):

- `docs/requirements/DLV-delivery.md`: DLV-R82 superseded by DLV-R90 (a park leaves the change request as it is, a draft when the stop is before step 11 marks it ready, ready after that; `wip` commit; the helper's final message names the ticket and the `PARKED:` line); DLV-R86 superseded by DLV-R91 (`status` lists open change requests, draft or ready, with a `PARKED:` comment; the manual host reads nothing); DLV-R88 edited (a helper halts at any stop after the merge and when a park cannot complete; the main context fast-forwards before its check and ends the run with a report when that fails); DLV-R81, DLV-R85 edited (one reference, one phrase).
- `docs/requirements/HOST-hosts.md`: HOST-R30 superseded by HOST-R31 (open change requests with their comments; GitHub now, GitLab and manual raise NotSupported).
- `backlog/DLV-delivery/`: TASK-DLV-17 (new, the helper's park, halt and freeing rules, split from TASK-DLV-15), SPK-DLV-10 (new, the guard under bypass permissions); TASK-DLV-14, TASK-DLV-15, TASK-DLV-16, US-DLV-51, SPK-DLV-09 rewritten; the epic's `## Open` line.
- `backlog/HOST-hosts/`: SPK-HOST-02 and SPK-HOST-03 (both new); US-HOST-16 renamed "List open change requests with their comments" with its file and rewritten; the epic's `## Open` line.
- `docs/decision-log.md`: the entry "The hands-free drafts are reviewed again", with a second-round section.

Contradicting a done criterion: the same 11 live criteria of TASK-DLV-06, TASK-DLV-03, US-DLV-23 and US-DLV-37 that the previous change request's entry lists, read by the owner as describing `/deliver all` without `hands-free`, with no `replaces:`. This change adds none and every ticket's notes name that reading. No ADR applies. The wording of the requirements and tickets is the agent's, confirmed by the owner with a yes to the exact text.

## Gaps found

- TASK-DLV-14, TASK-DLV-15, TASK-DLV-16, TASK-DLV-17, US-DLV-51, US-HOST-16, SPK-DLV-09, SPK-DLV-10, SPK-HOST-02, SPK-HOST-03: drafts with `owner: TBD`, none refined. Each is reviewed again before it is `refined`, and a person sets the owner when confirming.
- SPK-HOST-02 and SPK-HOST-03: the GitLab calls for listing merge requests with their notes, and how many comments `gh` returns for a long thread, are unchecked; both need a person's account and a throwaway project.
- SPK-DLV-10 and SPK-DLV-09: need a person's terminal in a container or VM.

## Decisions

- A park leaves the change request as it is, and `status` lists open change requests, draft or ready, with a `PARKED:` comment. Log: The hands-free drafts are reviewed again
- The host listing is built for GitHub now; GitLab raises NotSupported until SPK-HOST-02. Log: The hands-free drafts are reviewed again
- With several open change requests on a parked branch, the highest number among those with a marker counts. Log: The hands-free drafts are reviewed again
- A helper halts at any stop after the merge and when a park cannot complete. Log: The hands-free drafts are reviewed again
- The guard and env probes are SPK-DLV-10, which runs before SPK-DLV-09. Log: The hands-free drafts are reviewed again

## Platform changes

- None

## Test changes

None

## Review report

Fourteen ticket-mode reviews ran in fresh contexts on the hands-free drafts since the previous change request: six on the restructured drafts (CRITICAL 12, WARNING 27, SUGGESTION 19) and eight on the drafts rewritten after them (CRITICAL 5, WARNING 31, SUGGESTION 26). This change answers both rounds. The tickets it rewrites or adds are not reviewed again here: each gets a new ticket-mode review in the next refinement round before it is `refined`. No code or test file changed, so there is no diff review.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `--strict` lists no uncovered requirement.
- `python3 scripts/deliver.py check`: PASS (660 passed), run on the working tree of commit 421269f.
- By hand: read in full before proposing: the template playbook `deliver.md`, the skill and the agent file, `hosts.py` up to the GitLab adapter, `cmd_status`, `docs/requirements/HOST-hosts.md`, the DLV requirement lines R70 to R91, and every ticket that changed. The `gh` fields `number`, `headRefName` and `comments` were checked against the installed `gh pr list --help`, and the comment keys `body` and `createdAt` on one real comment of this repository; `glab` is not installed, so the GitLab calls are unchecked.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
