# Delivery record: docs/define-doctor-branch-protection

- Branch: `docs/define-doctor-branch-protection`
- Ticket: None
- Change request: #82 https://github.com/iakanoe/TestKitchen/pull/82

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines: `doctor` checks the default branch's protection (INST-R45, US-INST-31, SPK-INST-01), and records protecting `main` on GitHub.

## Plan

No ticket, so no criterion rows. Run through `/define change`. The owner chose, each option evaluated for and against: the results are `PASS`, `WARN`, and `SKIP`, never `FAIL`; "protected" means a change request plus the `check` job; and what is filed now is a requirement plus a draft story blocked by a docs-only spike on what each host's read returns.

Changes: new INST-R45; new draft story US-INST-31 (blocked by SPK-INST-01); new draft spike SPK-INST-01, listed in EP-INST's Open; two decision-log entries.

Constrained by: `playbooks/define.md` (change), `backlog/README.md`. No ADR applies, and no open DEC asks this question (searched before recommending).

## Gaps found

- SPK-INST-01: draft; what each host's read returns, and the access it needs, is not verified; needs `/define refine`.
- US-INST-31: draft, blocked by SPK-INST-01; needs an owner and `/define refine`.

## Decisions

- `doctor` reports `PASS`, `WARN`, or `SKIP` for the default branch's protection, never `FAIL`; protected means a change request and the `check` job. Log: doctor checks the default branch's protection

## Platform changes

- Ruleset `Protect main` on `iakanoe/TestKitchen` (id 29511918), applied by the person in the GitHub settings before this change request and read back through the API: a pull request is required with 0 approvals, `check` must pass, deletion and force pushes are blocked, repository admins can bypass. Log: Protect main on GitHub and require the check job

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`).

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam" in existing code and test files; none comes from this change.
- `python3 scripts/deliver.py check`: PASS (522 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
