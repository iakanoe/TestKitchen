# Delivery record: US-GRD-23

- Branch: `us-grd-23-let-the-guard-push-a-release-tag-under-autonomy-merge`
- Ticket: US-GRD-23
- Change request: #108 https://github.com/iakanoe/TestKitchen/pull/108

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-23 Let the guard push a release tag under autonomy merge (requirements CONF-R30, GRD-R48, GRD-R42, GRD-R44, GRD-R39, CONF-R06, CONF-R07, CONF-R33, CONF-R34). Status: `done`.

## Plan

Every test runs the guard as Claude Code does (`run_hook`, a subprocess fed the PreToolUse JSON, in a throwaway project with a bare local `origin`), with `remote` unset and with `remote: upstream` where the criterion names the remote. New tests live in `tests/test_guard_release_tag_push.py`, tagged `us_grd_23_acN`; the existing tests tagged `us_grd_20_ac1` and `us_grd_20_ac2` in `tests/test_guard_configured_remote_push.py` are retagged `us_grd_23_ac5` and `us_grd_23_ac6` in the freeze commit (the criteria they proved are replaced; a tag must name a live criterion).

| Criterion | Tests |
| --- | --- |
| US-GRD-23/AC1 | Allowed: `git push <remote> vX.Y.Z` for an annotated tag at a commit on `<remote>/<default>` (`v0.0.0`, `v0.2.0`, `v1.0.0`, `v10.20.30`), the tag at the tip of `<remote>/<default>` and on an older commit it holds, with each of `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, `--verbose` in every position, from the root and from a subfolder, under `autonomy: merge` and with no `autonomy` key, with `remote` unset and `upstream`; a default branch taken from `<remote>/HEAD` (`trunk`) and one that is only `master`; an annotated tag of an annotated tag; a `git fetch <remote> && git push <remote> vX.Y.Z` call. The limit of the form: `v01.2.3`, `v1.02.3`, `v1.2.03`, `v1.2.3.4`, `v1.2`, `V1.2.3`, `v1.2.3-rc1`, a word with non-ASCII digits (`v١.٢.٣`) and a quoted `'v1.2.3<newline>'` are no tag words (each is denied as a branch that does not exist, with the good tag's plain push allowed in the same test as the control). Denied: the good tag from another checkout; `git push <other-remote> vX.Y.Z`, `git push origin vX.Y.Z` under `remote: upstream`, `git push vX.Y.Z` with no remote (a good tag, under `merge`). |
| US-GRD-23/AC2 | Under `autonomy: pr` and `autonomy: supervised`, every `git push <remote> <word>` with a word of the form `vX.Y.Z` is denied and the message names `autonomy` and its value: the plain call, each option of AC1, `-u`, `--set-upstream`, `-f`, `--force`, `--force-with-lease`, `--force-if-includes`, `+vX.Y.Z`, two tags, the same tag twice, a tag with a branch, a good tag, a lightweight tag, and a tag that does not exist; the autonomy denial comes first (a lightweight tag does not say `lightweight`). `v01.2.3` is no tag word, so it gets the branch denial, not the autonomy one. |
| US-GRD-23/AC3 | Under `autonomy: merge`: `-f`, `--force`, `--force-with-lease`, `--force-with-lease=x`, `--force-if-includes`, an abbreviation (`--force-w`), `+vX.Y.Z`, `-u`, `--set-upstream`, two tags, the same tag twice, and a tag with a branch are each denied (the test asserts the decision, `deny`, not a word of the message, which the criterion does not fix; a forced tag push is denied, where a forced branch push asks). Each test is paired with a control: the plain push of the same good tag is allowed in the same test, which fails today (today every tag word is a denied branch), so the test fails for the missing behavior and also catches a guard that denies every tag. |
| US-GRD-23/AC4 | Under `autonomy: merge`, one denial per reason with the tag in the message, in this order and with these words: `no local tag`, `lightweight` (a tag to a commit, and to a tree), `not a commit` (an annotated tag of a tree, and of an annotated tag of a tree), `same name as a local branch`, `fetch` with `<remote>/<default>` (the remote-tracking ref missing, with `origin` and `upstream`), `not on <remote>/<default>` with the real names (`not on origin/main`, `not on upstream/main`, `not on origin/trunk`), and `cannot read` with git's own error text for each step that can fail: a corrupt tag object (reading the tag), a broken remote-tracking ref or one whose object is missing (reading the ref), and a commit whose ancestry cannot be read (`merge-base --is-ancestor` exiting above 1); "ref not found" says `fetch` and "not an ancestor" says `not on …`, never `cannot read`. Each message holds only its own reason's word. The order is tested pair by pair, each against the next reason: `no local tag` with a branch `vX.Y.Z` and no tag; `lightweight` with a same-named branch; `not a commit` with a same-named branch and with the ref missing; `same name as a local branch` with the ref missing and with the commit elsewhere; `fetch` with the commit elsewhere; `cannot read` against each later reason. The ref and the tag are read by full name (`refs/remotes/<remote>/<default>`, `refs/tags/<name>`): a local branch named `<remote>/<default>` with the tracking ref missing says `fetch`, and one at the tag's commit does not let the push through when the real ref lacks the commit. `<default>` follows CONF-R33: `<remote>/HEAD`, else `main`, else `master`, else a missing `main`. A call that creates the tag and pushes it in one command is denied (today by the subcommand rule, since `git tag` is not in the list of a push or merge call; the test asserts the denial, and its message says so). |
| US-GRD-23/AC5 | Moved tests (formerly US-GRD-20/AC1): a local branch, plain, `-u`, `--set-upstream`, each with each option in every position, from the root and a subfolder, for `remote` unset and `upstream`, still goes through. New, which fail today: a local branch named `vX.Y.Z` is denied (under `merge` with a tag reason, under `pr` and `supervised` with the autonomy message), while a branch `v1.2`, `v01.2.3`, `v1.2.3-rc1`, `V1.2.3`, `1.2.3` or `latest` goes through under `merge`, `pr` and `supervised`, also when a local tag has that name, with `-u`, `--set-upstream` and each option in every position under each of the three. |
| US-GRD-23/AC6 | Moved tests (formerly US-GRD-20/AC2): the default branch in any case (also a `trunk` taken from `<remote>/HEAD`, and named in the message), refspecs, wildcards, `HEAD`, the five prefixes, a branch that does not exist, the other remote's shapes, several branches, no branch, the generic options, the help line naming the configured remote, and a dotted remote name. New: a tag-shaped example of each generic form (`:vX.Y.Z`, `refs/tags/vX.Y.Z`, `vX.Y.Z:refs/heads/main`, `--delete`, `--tags`, `--follow-tags`, `--all`, `--mirror`, a wildcard, `HEAD`, `--no-verify`) is denied, each with the same control (the plain push of the good tag is allowed in the same test, which fails today); a word that is not of the form `vX.Y.Z` (`v1.2`, `v01.2.3`, `v1.2.3-rc1`, `V1.2.3`, `1.2.3`, `latest`) that is only a local tag, not a branch, is denied as a branch that does not exist. |

Existing criteria that must keep holding for a tag push, tested with a tag push and tagged with those criteria: US-GRD-20/AC3 (`remote.<remote>.push` or `.mirror` set denies the push), US-GRD-03/AC3 (a push from another checkout is denied), US-GRD-21/AC3 (a tag push with an unloadable `kitchen.yml` is denied with the load error, before the autonomy is read), and US-GRD-21/AC2 (`git fetch <remote> v1.2.3` stays a plain word).

Files to add or change:
- `template/claude/hooks/guard.py`: `guard_push` reads the tag word, applies the autonomy rule, the tag reasons of AC4, and the branch rule (by `refs/heads/<name>`, so a tag of the same name does not hide a branch); a helper for the push-setting check shared by both paths; comments naming US-GRD-23 and the criteria in place of US-GRD-20/AC1 and AC2; the guard's docstring.
- `tests/test_guard_release_tag_push.py` (new); `tests/test_guard_configured_remote_push.py` (retag and docstring); `tests/test_guard_configured_remote_messages.py` (docstring).
- `template/CONTRIBUTING.md` (the guard row of the enforcement table), `guide/agents.md` (its statement of the push rule), `guide/why.md` and the `autonomy` row of `guide/configuration.md` where they describe what an agent may push or merge, `backlog/GRD-guard/epic.md` (the boundary text that says a push is allowed only in one plain shape), `CHANGELOG.md` (an `## Unreleased` entry with a migration note).
- The root copies (`.claude/hooks/guard.py`, `CONTRIBUTING.md`, `kitchen.lock`) refreshed with `python3 init.py update --source . --yes` (the guard asks you), as for earlier guard tickets; the root guard keeps the old rule until then.
- Done tickets, the two edits `replaces:` allows: US-GRD-20/AC1 and AC2 crossed out as `(removed YYYY-MM-DD, replaced by US-GRD-23)`; the reference `US-GRD-20/AC2` in the Notes of US-GRD-21 repointed to `US-GRD-23/AC6` (the one live criterion that holds the shape of a branch word).

Data changes: none. Interfaces: the guard's push rule only; the callers are agents in Claude Code. User-visible parts: the denial messages of AC2 and AC4 (the words the owner confirmed on 2026-12-26) and the wording of the other tag denials (AC3, AC5, AC6), which is mine and which the criteria do not fix; the help line of every denial stays as it is (`git push [-u] <remote> <branch>`).

Constrained by: no accepted ADR. DEC-GRD-09 (done), US-GRD-03 (done), US-GRD-20 (done, replaced in part), US-GRD-21 (done); TASK-DLV-11 and TASK-DLV-12 (draft) depend on this story.

## Gaps found

- TASK-DLV-10: `AGENTS.md`'s `Releasing` bullet still says "(the guard allows branch pushes only)", which stops being true now; its AC4 rewrites the bullet, and that phrase is the one to change.
- TASK-DLV-11: the help line of every denial (`git push [-u] <remote> <branch>`, pinned by US-GRD-22/AC2) does not mention a tag push; the release flow it documents says how a tag is pushed.

## Decisions

- Built behavior the criteria leave open: the wording of the AC3, AC5 and AC6 tag denials is the guard's own (tests pin only the denial); the order of a tag push's checks is autonomy, remote, arity, force and `-u`, checkout, push settings, then the AC4 reasons; git's answers are read strictly (exit 1 with an error on stderr, which git gives for a missing object met during `merge-base --is-ancestor`, is a git failure, `cannot read`, not "not an ancestor"); a tag is followed with `refs/tags/<tag>^{}` and its final object's type read with `cat-file -t`; a branch is looked up by `refs/heads/<name>`, so a tag of the same name no longer hides it. Log: US-GRD-23 the guard allows a release tag push
- Repoint, US-GRD-21 (done), Notes: `US-GRD-20/AC2` becomes `US-GRD-23/AC6`, the one live criterion that holds the replaced behavior. Log: US-GRD-23 the guard allows a release tag push
- DEC-GRD-09 (done) cited `US-GRD-20/AC2` twice, in prose about a contradiction and about what US-GRD-23 replaces; a repoint to AC6 would have made one false and the other read "replaces US-GRD-23/AC6", so the owner chose, when asked at delivery, to reword both in prose ("US-GRD-20's second criterion", "US-GRD-20's first two criteria"), changing nothing else. Log: US-GRD-23 the guard allows a release tag push
- US-GRD-23's own Notes name the replaced criteria in prose, because the backlog check refuses an `<ID>/AC<n>` reference to a crossed-out criterion (as US-GRD-21's Notes do for US-GRD-02). Log: US-GRD-23 the guard allows a release tag push
- Crossed out, US-GRD-20 (done): AC1 and AC2, as `(removed 2026-12-26, replaced by US-GRD-23)`. Log: US-GRD-23 the guard allows a release tag push
- The installed guard, `CONTRIBUTING.md` and `kitchen.lock` are refreshed with `init.py update --source . --yes` in a separate commit, as earlier guard tickets did. The guard is a security boundary: a person reviews this change before it merges. Log: US-GRD-23 the guard allows a release tag push

## Platform changes

- None

## Test changes

None after the freeze commit. The freeze commit itself (`test: US-GRD-23 failing tests`) retagged the tests of the replaced criteria: `us_grd_20_ac1` and `us_grd_20_ac2` became `us_grd_23_ac5` and `us_grd_23_ac6` in `tests/test_guard_configured_remote_push.py`, and their docstrings and the one in `tests/test_guard_configured_remote_messages.py` follow. No assertion changed, because a tag must name a live criterion and those two are crossed out in this change request.

## Review report

Plan review, round 1 (CRITICAL: 1, WARNING: 5, SUGGESTION: 3):
- CRITICAL, AC3 and AC6 had no test that could fail today (every case was already denied, so `gate red` would refuse): every denial test is now paired with a control, the plain push of the same good tag, which must be allowed in the same test.
- WARNING, AC4 tested a git failure for one case only: a corrupt tag object, a ref naming a missing object, a corrupt `packed-refs`, and a walk that meets a missing commit are tested, with git's text asserted; "not found" and "not an ancestor" are tested as never `cannot read`.
- WARNING, the order of the AC4 reasons was tested for three pairs only: tested pair by pair, each against the next reason, and `cannot read` against the later ones.
- WARNING, AC1's form limit was thinly tested: `v0.0.0`, `v01.2.3`, `v1.02.3`, `v1.2.03`, `v1.2.3.4`, `V1.2.3`, `v1.2.3-rc1`, Arabic-Indic digits, a quoted trailing newline, the tag at the tip, and an older commit were added.
- WARNING, other remotes and a missing remote were untested for a tag push: added, under `merge`, with a good tag.
- WARNING, a local branch named `<remote>/<default>` could shadow the tracking ref: the tag and the ref are read by full name, and two tests cover the branch with the ref missing and with the branch at the tag's commit.
- SUGGESTIONS: `--force-if-includes`, `--force-w` and the same tag twice added; US-GRD-21/AC3 and AC2 tests added; the AC5 row's moved test moved to AC6; stale references listed (the AGENTS.md phrase and the help-line sentence under Gaps found; the prose reference in SPK-DLV-07 is a done ticket's prose and stays).

Plan review, round 2 (CRITICAL: 0, WARNING: 1, SUGGESTION: 5):
- WARNING, `guide/agents.md` states the push rule and was not in the plan: `guide/agents.md`, `guide/why.md` and the `autonomy` row of `guide/configuration.md` are updated.
- SUGGESTIONS: the create-and-push test notes that today's denial is the subcommand rule and asserts the tag is not created; AC3's tests assert the decision, not a word of the message, and the guard's own wording is named in Decisions; AC5 is tested under `pr` and `supervised` with each option and flag; the retag is listed under Test changes; TASK-DLV-10's AC4 is named for the `AGENTS.md` phrase.

Tests review (CRITICAL: 0, WARNING: 2, SUGGESTION: 5; `gate red` passed, 613 sub-failures all the missing behavior):
- WARNING, the `cannot read` scenarios did not isolate the ref and the ancestry steps: the scenarios are now relabeled and a new one has the tag's commit exist and the ref resolve while the walk meets a missing commit (git answers exit 1 with an error), which a guard that maps exit 1 to "not on" would fail; the guard reads stderr.
- WARNING, a test pinned `no local tag` for a `-u` push of a branch named like a tag, an order no criterion gives: only the plain form pins the reason, the `-u` and `--set-upstream` forms assert the denial.
- SUGGESTIONS: the cross-reason absence check no longer includes `fetch` and `cannot read`, which hints and git's text can hold; `autonomy: <value>` is the guard's existing format; a branch followed by a tag was added to the AC2 calls; the create-and-push test asserts no tag exists afterwards; the default-branch cases "local only" and "master tracking only" are not separate (low risk, `default_branch` is existing and tested by US-CONF-20).

Final diff review (CRITICAL: 0, WARNING: 0, SUGGESTION: 1):
- SUGGESTION, the CHANGELOG said every other branch word is judged as before, even when a tag has its name: reworded to say the guard now looks a branch up by its full ref, so a tag of the same name no longer counts, where it used to deny an existing branch that a tag shared its name with.

Reviewed commit: d02a329650e9a616ff664710fe68963fdb15ba7d
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py check`: PASS, 660 passed (4m49s), on the head before the capture commit (`d02a329`); the changes since are a CHANGELOG sentence, the decision-log entry, the ticket's `status: done`, and the delivery record.
- `python3 scripts/deliver.py gate red US-GRD-23` before implementing: PASS red, every live criterion has a failing tagged test (25 of the 28 new tests failed; the 3 that passed are the moved branch-shape tests and the regression test that a word not of the form is no tag word).
- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings (each "DEC-… is decided; revisit this seam", unchanged).
- By hand: the guard's tag rule was run against throwaway repositories for each git outcome it reads (missing tag, lightweight tag, tag of a tree, a nested tag, a corrupt tag object, a ref naming a missing object, a corrupt `packed-refs`, a walk meeting a missing commit); `git merge-base --is-ancestor` answers exit 1 with an error on stderr for the last, which is why the guard reads stderr. The installed guard equals the template's.
