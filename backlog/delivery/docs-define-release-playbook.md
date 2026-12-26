# Delivery record: docs/define-release-playbook

- Branch: `docs/define-release-playbook`
- Ticket: None
- Change request: #111

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines TASK-DLV-11 (the release playbook) through ten refinement rounds with the owner: it is now `ready` with five live criteria, the resume design and the tag step after a person's merge moved to a new draft task, TASK-DLV-13, and two open questions became draft decisions, DEC-DLV-09 and DEC-DLV-10. One requirement, DLV-R79, got three clauses.

## Plan

No ticket is delivered, so no criterion rows. This change request writes what the owner decided at `/define refine TASK-DLV-11` on 2026-12-26 (seven fresh-context reviews, each answered in the decision format with For and Against, each text shown before it was written):

- `docs/requirements/DLV-delivery.md`: DLV-R79 says that `/release` can also be followed by name in an agent without slash commands, that a failed precondition says which check failed, and that the agent asks for the number itself when the `Releasing` bullet gives no version rule. The wording is the agent's, confirmed by the owner at readiness.
- `backlog/DLV-delivery/TASK-DLV-11-add-the-release-playbook.md`: refined seven times; live criteria AC1 to AC4 and AC7, `status: ready`, `refined: 2026-12-26`; AC5 and AC6 are removal placeholders because they moved. Added: the version-number question (including cancel and a menu when the bullet has no rule), a hand-written change-request description with the title `chore: release X.Y.Z`, `verify:` after the tag, the interim stop for DEC-DLV-09, a release-in-flight stop, and the tag and push forms the guard allows (checked in a scratch repository).
- `backlog/DLV-delivery/TASK-DLV-13-let-release-resume-a-release-in-flight.md` (new, `draft`, `owner: TBD`): the resume states and the run after a person has merged, with the first review's findings in its Notes; it is refined later.
- `backlog/DLV-delivery/DEC-DLV-09-what-the-final-review-reads-when-a-change-has-no-ticket.md` and `backlog/DLV-delivery/DEC-DLV-10-do-the-releasing-steps-name-the-changelog-heading.md` (new, `draft`, `owner: TBD`, no recommendation).
- `backlog/DLV-delivery/TASK-DLV-10-correct-the-releasing-steps-after-their-first-run.md`: an open question naming DEC-DLV-10.
- `backlog/DLV-delivery/epic.md`: the description mentions `playbooks/release.md`; `## Open` lists the two DECs.
- `docs/decision-log.md`: eight entries, listed under Decisions.

Contradicting a done criterion: none. No criterion is replaced; TASK-DLV-13 lists `replaces: [TASK-DLV-11/AC7]` only after TASK-DLV-11 is `done`, because `backlog_check.py` accepts only criteria of done tickets.

Constrained by: DLV-R79, DLV-R38, DLV-R37, GRD-R48, CONF-R06, CONF-R30, DLV-R41, DLV-R42, DEC-DLV-07, DEC-DLV-08. No ADR applies.

## Gaps found

- TASK-DLV-13: new draft that holds the resume design and the tag step of the run after a person has merged; its first review (CRITICAL 4, WARNING 9, SUGGESTION 2) is recorded in its Notes, and it needs its own refinement and an owner.
- DEC-DLV-09: new draft; what the final review reads for a change with no ticket (`review.md` takes a ticket path and DLV-R41 and DLV-R42 fix its inputs). Until it is decided, TASK-DLV-11 AC3 stops at that review.
- DEC-DLV-10: new draft; whether TASK-DLV-10 AC4 names the changelog file and the release heading format. Until it is decided, TASK-DLV-11 AC1 stops and asks the owner to write them.
- TASK-DLV-10: gets an open question naming DEC-DLV-10; it still waits on TASK-DLV-11, TASK-INST-05 and US-INST-32.
- TASK-DLV-12: unchanged and still `draft`; it adds the `/release` command that runs the playbook.

## Decisions

- Four fixes after the first review: the newest release heading skips `## Unreleased`, three clauses go into DLV-R79, a failed fetch or `ls-remote` stops the run, and the tag step starts after the merge. Log: TASK-DLV-11 is refined a fourth time
- A release heading is defined once by the changelog file and format of the `Releasing` bullet, an empty check result stops and asks, and the agent proposals stay proposals until readiness. Log: TASK-DLV-11 is refined a fifth time
- The final review of a change with no ticket is filed as DEC-DLV-09, the version question uses the questions-round format, and five wording and gap fixes. Log: TASK-DLV-11 is refined a sixth time
- Resuming a release in flight moves to TASK-DLV-13, AC3 stops at the final review until DEC-DLV-09 is decided, and with no version rule the question offers patch, minor and major. Log: TASK-DLV-11 is refined a seventh time
- TASK-DLV-11 is a new release run from start to end, the tag step after a person's merge moves to TASK-DLV-13, and nine fixes. Log: TASK-DLV-11 is refined an eighth time
- `verify:` runs after the tag, the DEC-DLV-09 interim names a file as the ticket path, and nine more fixes. Log: TASK-DLV-11 is refined a ninth time
- The file named at that stop is any committed file read whole, the ticket goes to readiness with no further review, and ten more fixes. Log: TASK-DLV-11 is refined a tenth time
- The five live criteria, the agent's five proposals and the five items beyond DLV-R79 are confirmed; the ticket is `ready`. Log: TASK-DLV-11 is confirmed ready

## Platform changes

- None

## Test changes

None

## Review report

Fresh-context `ticket` reviews only; no code or test file changes, so no diff review. Round tallies (CRITICAL, WARNING, SUGGESTION) for TASK-DLV-11: 1, 2, 3; 0, 4, 6; 0, 6, 3; 1, 6, 4; 1, 8, 4; 0, 6, 6; 0, 4, 7. TASK-DLV-13, one review: 4, 9, 2. Each critical was fixed in the ticket or resolved by the owner's answers (the last two by moving criteria to TASK-DLV-13); every warning was fixed or settled with the owner; the suggestions were applied where they fit and the rest dropped. The fixes of the last round were not reviewed again, by the owner's decision (log entry "TASK-DLV-11 is refined a tenth time"), and TASK-DLV-13's findings are recorded in its Notes and not fixed, because it is refined later. The refinement did not converge: every round found new warnings in the previous round's wording.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `python3 scripts/deliver.py check`: PASS (660 passed).
- By hand: the installed guard, run on the commands a release needs in a scratch repository, allows `git tag -a`, `git switch -c`, `git fetch --tags`, `git ls-remote --tags` and `--heads`, the push of the release branch and the push of a tag on a commit that is on `origin/main`, and refuses the push of a tag on an unmerged commit, `refs/tags/…` and `--delete`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
