# Delivery record: TASK-DLV-11

- Branch: `task-dlv-11-add-the-release-playbook`
- Ticket: TASK-DLV-11
- Change request: #112

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-11 Add the release playbook (requirements DLV-R79, DLV-R38, DLV-R37, GRD-R48, CONF-R06, CONF-R30). Status: `done`.

## Plan

The ticket is an untestable task: the deliverable is a prose playbook, so no test can fail on it and step 6 is skipped, as `deliver.md` "Tasks" allows and the ticket's Notes say. Each row says how its criterion is shown: the final reviewer reads `template/playbooks/release.md` against the criterion, clause by clause, and I run a throwaway scan script (kept outside the repository) over the file at step 8 for the clauses a string can show.

| Criterion | Tests |
| --- | --- |
| TASK-DLV-11/AC1 | No test. Shown by review of the file, clause by clause: it says that running `/release`, or following the playbook by name, is the person's request for the release's own steps (the branch, the commit, the push of the branch, the merge, the push of the tag); it begins with the lookup of the `Releasing` bullet (`**Releasing:**` under `## This project` in `AGENTS.md`) and stops and asks the owner to write it when there is none or it names no release steps, no changelog file, no heading format for a release heading, or no install check; it fetches with tags (a failed fetch stops the run) and checks for a release in flight before the preconditions; for a new release it requires a clean tree on the default branch (`git status --porcelain` prints nothing, untracked files included), a local default branch equal to `<remote>/<default>`, and passing host checks on its head commit (waiting while pending, naming the check that failed, asking the person on the `manual` host or with no CI); it says "nothing to release" when no commit has landed since the highest tag; it stops and asks when the highest tag's commit is not an ancestor of `<remote>/<default>`; it does not require that no ticket is in progress; a section before the steps states the preamble's rules once (the two senses of "the default branch", `<remote>` and `<default>`, the release heading (a heading of the bullet's changelog file matching the bullet's heading format for `X.Y.Z`, with a space or the end of the heading after the number, so `0.2.0-rc1`, `0.2.0.1`, `0.2.01` and `## Unreleased` are not release headings; the newest one is the topmost), the order of a run, that the run never moves or deletes a tag, the wait rule, that `autonomy: merge` includes a project with no `autonomy` key, that "stops and asks" follows `deliver.md` "How to stop"); a general stop clause; AC1's steps never switch branches or fast-forward; the file names no ticket and no DEC (scan for `TASK-`, `US-`, `DEC-`, `SPK-`, `AC<n>` finds none). |
| TASK-DLV-11/AC2 | No test. Shown by review: the file has the agent propose the number by the bullet's rule with the reason and ask once before it prepares anything, in the questions-round format (lettered options with For and Against: (a) the proposal, recommended, (b) another number the person names, and "cancel" stopping the run with nothing changed); with no rule, lettered patch, minor and major options from the highest tag (from `0.0.0` when none), no recommendation beyond "the person decides"; a rule result that is not valid is not offered as (a); "the highest tag" is defined (form `vX.Y.Z`, tags in the repository and `git ls-remote --tags <remote>`, a failed `ls-remote` stops and asks, none means any commit counts and any number is accepted); only an `X.Y.Z` number above the highest tag with no release heading for it is accepted, asking again until valid; an unconfirmed number is never applied; headless it prints the proposal and the question and stops. |
| TASK-DLV-11/AC3 | No test. Shown by review: the file prepares the release on `chore/release-x.y.z` by the bullet's steps and delivers it as the "Other changes" variant of `deliver.md` (description written by hand, title `chore: release X.Y.Z`, `## Ticket` starting `None. …`, `## Plan` with the bullet's steps and the confirmed number with its reason, the other sections as step 11, a committed delivery record, a final diff review when a code or test file changed, and the interim stop at that review that asks for a committed file read whole and passed as the ticket path, for this release only); it writes a decision-log entry with the number and the reason and files every gap as a ticket; under `autonomy: merge` on `github` or `gitlab` it merges only after the checks on the latest commit passed, with the command `deliver.py merge-command` prints, run alone from a checkout of the release branch, and stops and asks when a gate refuses; under `pr` or `supervised`, or on the `manual` host, it switches to the default branch, stops at "ready to merge", and prints what remains for a person (the merge, then `git tag -a vX.Y.Z <merge commit> -m "Release X.Y.Z"` with a placeholder, `git push <remote> vX.Y.Z`, the install check), says a rerun stops and asks, and asks for no plan or test approval under `supervised`. |
| TASK-DLV-11/AC4 | No test. Shown by review: once the run has merged the release (autonomy `merge`, `github` or `gitlab`) the file fetches, switches to the default branch and fast-forwards it with `git switch <default>` then `git pull --ff-only <remote> <default>`; takes as the release's commit the first commit on the default branch's first-parent line, counting from the oldest, whose changelog file has the release heading; waits for green checks on it (asking when there are none); creates the annotated tag `vX.Y.Z` with the message `Release X.Y.Z` in one call and pushes it in a separate call as `git push <remote> vX.Y.Z`, never the `refs/tags/` form; then runs the bullet's install check and the `verify:` of `deliver.md` step 13 (its second part) and reports, a failure after the tag being reported with the fix a new release; it stops and asks when the guard refuses the push, when a tag of that name is on another commit (looked up locally and with `git ls-remote --tags <remote>`), when the checks fail, or when the install check or `verify:` fails; it never deletes or moves a tag. |
| TASK-DLV-11/AC7 | No test. Shown by review: after the fetch and before it asks for a number the file looks for a release in flight (a release heading of the default branch above the highest tag, a tag for the newest release heading's number that exists locally but not on the remote, a branch `chore/release-X.Y.Z` above the highest tag, locally or on the remote, read with `git ls-remote --heads <remote>`), stops and says what it found; asks only when no tag exists and the changelog already has a release heading, where the answer "it is history" goes on as a new release; for every other finding asks nothing, ends the run and recommends finishing by hand; a local-only tag of another number is not a finding but counts for the highest tag. |

Files I will add or change:

- add `template/playbooks/release.md` (the product file);
- add `playbooks/release.md` and update `kitchen.lock`, both only through `python3 init.py update --source . --yes` (root copies of framework files change only that way);
- `backlog/DLV-delivery/TASK-DLV-11-add-the-release-playbook.md` (`status: done`, at capture);
- `docs/decision-log.md` (one entry at capture), and the delivery record `backlog/DLV-delivery/delivery/TASK-DLV-11.md`.

The structure of the playbook (my choice, logged): a title and a short statement of what it is and who runs it; a section "Rules for every step" holding the preamble (the rules of AC1, the highest tag and the headless rule); then numbered steps in the order the criteria fix: 1 the `Releasing` bullet, 2 fetch and a release in flight (AC7), 3 preconditions, 4 the version number (AC2), 5 prepare and merge (AC3), 6 tag, install check and verify (AC4), and a closing "Stop and ask" list. It is agent-neutral (the `/release` command, its Claude Code mechanics and the edits to `deliver.md` and the docs that name it are TASK-DLV-12, and the changelog entry for the playbook is TASK-DLV-12's, per its Notes).

The closing "Stop and ask" list only collects stops the criteria already fix (AC1, AC2, AC3, AC4, AC7); it adds none. The throwaway scan also checks the project's rules for a shipped file: no local path (`/home/`, `/tmp`, `/Users/`), no link, no kitchen metaphor (a scan for the words `kitchen`, `chef`, `cook`, `recipe`, `oven`, `ingredient`, `menu`, `dish`), and the file is English (read by the reviewer).

Guard check (the ticket's Notes ask the plan to check it, and to file a gap when the guard refuses a command): before writing the file I ran the installed `.claude/hooks/guard.py` over the commands the playbook will tell an agent to run (`git status --porcelain`, `git fetch <remote> --tags`, `git ls-remote --tags` and `--heads`, `git for-each-ref`, `git branch --list`, `git rev-list`, `git log --first-parent`, `git show <rev>:<file>`, `git merge-base --is-ancestor`, `git switch`, `git switch -c chore/release-x.y.z`, `git pull --ff-only`, `git tag -a`, `git commit -F`, the `gh pr` and `gh run` reads, `gh pr create --draft`, `gate merge`, `merge-command`): all allowed. In a scratch repository the same guard allowed `git push <remote> chore/release-x.y.z` and `git push <remote> vX.Y.Z` for an annotated tag on a commit on `<remote>/<default>`, and refused the same tag on an unmerged commit, `refs/tags/vX.Y.Z` and `--delete`. No gap to file. I will rerun the probe at step 8 and quote it under Checks.

Data changes: `kitchen.lock` gains the hash of `playbooks/release.md`. Interfaces: none. User-visible parts: the playbook's own stop and question texts (their wording is mine, logged).

Constrained by: no accepted ADR. Related DECs: DEC-DLV-07 (done), DEC-DLV-08 (done), DEC-DLV-09 (draft; AC3's interim stop is followed as written and nothing is decided), DEC-DLV-10 (draft; AC1's stop is followed as written and nothing is decided), DEC-INST-06 (draft; no effect).

## Gaps found

- TASK-DLV-13: a note holds four open items for its refinement and the next edit of the playbook: the narrowing of the "is it history" question (asked only when release headings are the only findings), the wording difference between "a rerun stops and asks" and a stop that asks nothing, an ambiguous "step 4" in step 6, and a tag of the release's name already on the release commit.
- TASK-DLV-12: unchanged; it holds the `/release` command, the edits to `deliver.md`, the docs, README and guides that name the playbook, and the changelog entry for the playbook (its Notes), so none is added here.
- DEC-DLV-09 and DEC-DLV-10: still draft and not decided here; the playbook stops at the final review of a release and when the `Releasing` bullet names no changelog file or heading format, and names neither.

## Decisions

- The playbook's structure (rules for every step, six steps, a closing list of stops) and the wording of its questions and stop texts are the agent's, within the criteria. Log: TASK-DLV-11 the release playbook is built
- Two readings of the criteria are the agent's and are for a person to confirm: the "is it history" question is asked only when release headings are the only findings (AC7), and a rerun after a hand-off stops at step 2 and recommends finishing by hand, where AC3 says "stops and asks" (AC3, AC7). Log: TASK-DLV-11 the release playbook is built
- Smaller built choices: the ancestor check comes before the "nothing to release" count, "cancel" is offered in every case of the version question, the report comes before the switch at "ready to merge", the first-parent walk and the tag lookup are written out, and the change request steps name the branch push and the commit of the delivery record. Log: TASK-DLV-11 the release playbook is built
- No changelog entry and no docs, README or guide edits in this change request; TASK-DLV-12 holds them. Log: TASK-DLV-11 the release playbook is built

## Platform changes

- None

## Test changes

None

## Review report

Plan review (CRITICAL 0, WARNING 2, SUGGESTION 3):

- WARNING, no `Constrained by:` line: the line was already in the plan (it names no accepted ADR and lists the five related DECs with their statuses); no change.
- WARNING, the guard check the ticket's Notes ask for was not planned: added to the plan and run (below); every command allowed, so no gap.
- SUGGESTION, release heading sub-clauses missing from the AC1 row: added.
- SUGGESTION, the scan lacked the project's rules for a shipped file: added (no local path, no link, no kitchen metaphor, ASCII except the ellipsis of `None. …`).
- SUGGESTION, the closing stop list could exceed the criteria: the plan now says it only collects the criteria's stops.

Final diff review, first pass (commit 98faf4f, CRITICAL 0, WARNING 2, SUGGESTION 2):

- WARNING, "that heading is the only finding" was singular and the narrowing was not logged: reworded to "release headings are the only findings" and logged as decision (2) of the log entry.
- WARNING, no decision-log entry, record or `done` status yet: done at step 10 (the entry, `status: done`, and this record).
- SUGGESTION, step 6.2 range undefined with no tag and `--first-parent` not written: fixed.
- SUGGESTION, the report should come before the switch at "ready to merge": fixed.

Final diff review, second pass (commit 923407e, CRITICAL 0, WARNING 2, SUGGESTION 2):

- WARNING, the change request steps opened the draft before pushing the branch and skipped the description update: fixed (branch push first, then the draft, as `deliver.md` step 5 says; the description update and the GitLab order added).
- WARNING, the delivery record was not said to be committed: fixed.
- SUGGESTION, the lookup for an existing tag had no place in the sequence: fixed (just before the tag is created).
- SUGGESTION, the narrowing of the "is it history" question: kept and logged for a person to confirm (decision (2)), and noted on TASK-DLV-13.

Final diff review, third pass (commit 6d1f599, CRITICAL 0, WARNING 0, SUGGESTION 3):

- SUGGESTION, "after the check in step 4" in step 6 reads as step 6's own item 4: not fixed, noted on TASK-DLV-13. It changes no behavior, and an edit to the shipped file now would need another check and review round.
- SUGGESTION, a tag of the release's name already on the release commit is not named: not fixed, noted on TASK-DLV-13; the "anything unexpected" rule stops the run, which is safe.
- SUGGESTION, the decisions the criteria leave open must be logged at capture: done (the log entry lists ten choices).

Reviewed commit: 6d1f5997125801a34dbe6707882308b5325bc165
CRITICAL: 0, WARNING: 0, SUGGESTION: 3

## Checks

- `python3 scripts/deliver.py check`: PASS (660 passed), run on 98faf4f, 923407e and 6d1f599; the capture commits after 6d1f599 change only `backlog/` and `docs/decision-log.md`.
- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam".
- `gate red`: not run. The ticket is an untestable task (a prose playbook, no test tagged), so step 6 was skipped as `deliver.md` "Tasks" and the ticket's Notes say.
- By hand:
  - A throwaway scan of `template/playbooks/release.md` for the clauses of AC1 to AC4 and AC7 that a string can show, and for the shipped-file rules (no ticket, DEC, requirement or criterion ID, no local path, no link, no kitchen metaphor, ASCII except `…`): PASS. It is not committed.
  - The installed guard, run on the 23 commands the playbook names (`git status --porcelain`, `git fetch --tags`, `git ls-remote --tags` and `--heads`, `git tag --list`, `git for-each-ref`, `git branch --list`, `git rev-list`, `git log --first-parent`, `git show`, `git merge-base --is-ancestor`, `git switch`, `git switch -c`, `git pull --ff-only`, `git tag -a`, `git commit -F`, the `gh pr` and `gh run` calls, `gate merge`, `merge-command`): all allowed. In a scratch repository the guard allowed `git push <remote> chore/release-x.y.z` and `git push <remote> vX.Y.Z` for an annotated tag on a commit on `<remote>/<default>`, and refused `refs/tags/vX.Y.Z`, `--delete`, and the same tag on an unmerged commit.
  - `python3 init.py update --source . --dry-run` before the file was added: nothing to change; after, only `playbooks/release.md` and its `kitchen.lock` entry; `playbooks/release.md` is byte-identical to `template/playbooks/release.md`; `doctor` passes.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
