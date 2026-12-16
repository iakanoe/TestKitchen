# Delivery record: docs/define-refine-inst-31

- Branch: `docs/define-refine-inst-31`
- Ticket: None
- Change request: #83 https://github.com/iakanoe/TestKitchen/pull/83

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: refines US-INST-31 and SPK-INST-01 (both stay `draft`), with INST-R45 reworded to match.

## Plan

No ticket, so no criterion rows. Run through `/define refine`: five rounds of the fresh-context ticket review on both tickets, each round's findings settled with the owner before the next edit. The owner chose, each option evaluated for and against: how SPK-INST-01 investigates (documentation plus read-only calls on this repository for GitHub, documentation only for GitLab), a `SKIP` line when `kitchen.yml`'s `host` is missing, invalid, or unreadable, and to apply the last round's fixes and open this change request.

Changes: US-INST-31 (AC2, AC3, AC4 reworded; AC5 crossed out and split into AC6 and AC7; AC7 names what counts as a read; four more open questions and three notes); SPK-INST-01 (method, an exact list of allowed calls, a source mark on every Findings cell, a redaction rule, three more draft DECs to file); INST-R45 reworded in place twice (the cannot-tell list is open-ended, and the manual host or an unusable `host` or `kitchen.yml` reports `SKIP`); one decision-log entry covering every round.

Constrained by: `playbooks/define.md` (refine), `backlog/README.md`. No ADR applies, and no open DEC asks these questions.

## Gaps found

- SPK-INST-01: draft, owner `TBD`, no `refined` date; what the hosts' reads return is not verified. It files the DECs on bypassable rules, on plans without protection, on which repository `doctor` reads, and on any host with no read that answers a rule.
- US-INST-31: draft, blocked by SPK-INST-01, owner `TBD`; AC1 to AC3 may change with the spike's findings, and the story is refined again when the spike delivers.
- Review suggestions not taken, held by SPK-INST-01 and US-INST-31 for their next refinement: a time box or a split by host for the spike, reuse of the `auth status` result, a per-call bound for the timeout, and a note on superseding INST-R45.

## Decisions

- SPK-INST-01 investigates with documentation plus read-only calls on this repository for GitHub; the protection check prints a `SKIP` line when `kitchen.yml`'s `host` is missing, invalid, or unreadable; the review rounds' fixes. Log: Refine US-INST-31 and SPK-INST-01, and how the spike investigates

## Platform changes

- None

## Test changes

None

## Review report

Five rounds of the `ticket` review on each ticket; no CRITICAL in any round.

- Round 1: US-INST-31 had 2 CRITICAL (AC3 could contradict US-INST-20/AC4; AC4 had two readings), 4 WARNING, 2 SUGGESTION; SPK-INST-01 had 1 CRITICAL (the method was undecided), 3 WARNING, 2 SUGGESTION. All settled with the owner and fixed.
- Rounds 2 to 4: US-INST-31 had 2, 3, and 3 WARNINGs, SPK-INST-01 had 3, 3, and 6; each was settled with the owner and fixed. Two were the author's own errors in the spike (a wrong citation, an overclaim), corrected in round 4.
- Round 5, final tally lines quoted exactly: US-INST-31 "CRITICAL: 0, WARNING: 3, SUGGESTION: 3"; SPK-INST-01 "CRITICAL: 0, WARNING: 2, SUGGESTION: 4". Those five WARNINGs were fixed afterwards, with the owner's yes, and no sixth review was run, as the owner chose; the story is reviewed again once the spike delivers.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files.
- `python3 scripts/deliver.py check`: PASS (522 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
