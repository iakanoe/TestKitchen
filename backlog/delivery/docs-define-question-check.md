# Delivery record: docs/define-question-check

- Branch: `docs/define-question-check`
- Ticket: None
- Change request: #113 https://github.com/iakanoe/TestKitchen/pull/113

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines the question check: a hook that denies a decision question without For and Against lines (DEF-R59 to DEF-R61), a `doctor` check that it is registered (INST-R50) and a `gate pr` rule for changed requirements (DLV-R80), with three draft stories, a draft task and a draft decision.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define change` on 2026-12-26 (two decision rounds in the decision format, one of them asked again after a missed rule, a table of five other rules, a table of the agent's five choices, and a checkpoint that showed every text before it was written):

- `docs/requirements/DEF-definition.md`: DEF-R59 (the hook, its registration, what it denies and what it exempts), DEF-R60 (it fails closed), DEF-R61 (the texts that say what it checks).
- `docs/requirements/INST-install.md`: INST-R50 (`doctor` prints PASS, WARN or SKIP for the question check, never FAIL).
- `docs/requirements/DLV-delivery.md`: DLV-R80 (`gate pr` fails when a requirements file changed and `## Decisions` is `None`).
- `backlog/DEF-definition/US-DEF-39-deny-a-decision-question-without-for-and-against.md`, `backlog/INST-install/US-INST-33-doctor-checks-that-the-question-check-is-registered.md`, `backlog/DLV-delivery/US-DLV-48-require-a-decision-when-a-change-request-changes-requirements.md`, `backlog/DEF-definition/TASK-DEF-11-tell-the-skills-and-guides-about-the-question-check.md` (new, `draft`, `owner: TBD`), and `backlog/DEF-definition/DEC-DEF-08-does-a-fix-during-refine-need-a-new-review.md` (new, `draft`, no recommendation).
- `backlog/DEF-definition/epic.md`: `code:` also claims the new hook script, and `## Open` lists DEC-DEF-08.
- `docs/decision-log.md`: one entry, listed under Decisions.

Contradicting a done criterion: none. Of five other rules that only prose enforces, one gets a check here (DLV-R80), one a decision (DEC-DEF-08), and three stay prose, as the log entry says why: a change after the final review, the search of open DECs before recommending, and a claim only a person can verify.

No ADR applies. The requirement wording, the ticket numbers and five choices (where the requirements live, fail closed, the match rule, `doctor` warns, drafts with no owner) are the agent's; the owner confirmed them with "ok, all five" and a yes to the exact text.

## Gaps found

- US-DEF-39: new draft; the hook is not built. It needs an owner and its own refinement; TASK-DEF-11 and US-INST-33 wait on it.
- US-INST-33: new draft; `doctor` does not check the hook until it is delivered. It needs an owner and its own refinement.
- US-DLV-48: new draft; `gate pr` does not check changed requirements until it is delivered. It needs an owner and its own refinement.
- TASK-DEF-11: new draft; the skills, playbook, `CONTRIBUTING.md` and guide do not say what the hook checks until it is delivered. It needs an owner and its own refinement.
- DEC-DEF-08: new draft; whether a fix made during `refine` needs a new review before `refined:` is set. Until it is decided, `playbooks/define.md` stays as it is.

## Decisions

- The question check is a separate hook on `AskUserQuestion`, beside the guard, and only a question with nothing to choose between (header `Checkpoint`) is exempt. Log: The question check is defined
- `gate pr` fails when requirements changed and `## Decisions` is `None` (DLV-R80); `doctor` warns when the hook is not registered (INST-R50). Log: The question check is defined
- Whether a fix during `refine` needs a new review is filed as DEC-DEF-08 and not decided. Log: The question check is defined

## Platform changes

- None

## Test changes

None

## Review report

No fresh-context review ran. The change writes requirement lines, five draft tickets and one log entry; no code or test file changed, so there is no diff review, and no ticket was refined, so there is no ticket-mode review. The five tickets are drafts and are reviewed in their own refinement. The requirement and ticket texts were shown to the owner in full and written only after a yes.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `python3 scripts/deliver.py check`: PASS (660 passed), run on the working tree of commit b031476.
- By hand: read in full before proposing: `playbooks/define.md`, `playbooks/deliver.md`, `backlog/README.md`, `CONTRIBUTING.md`, `guide/define.md`, the DEF, GRD, INST and DLV requirements files, the guard's entry point and `init.py`'s `guard_status`. Two corrections came from that reading and are in the log entry: `deliver.md` says a yes on a drafted change gets its own options and an approval, a location or a credential gets none, and `ticket-deliverer.md` says `AskUserQuestion` is not available to a subagent.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
