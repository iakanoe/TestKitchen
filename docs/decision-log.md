# Decision log

Every decision about Test Kitchen, newest first. Each entry is a level-3 heading with the date, an em dash, and a short unique title, and says what was decided, why, who decided, and where it is recorded. Change requests cite entries by title ("Log: <title>"), so a title is never renamed; a replaced decision gets a "Superseded by: <new title>" line. Entries before the first release come from the planning conversation that produced `docs/spec-v0.1.md`; the project owner decided each one.

### 2026-12-24 — Releases run in the same flow as define and deliver

- Decision: (1) The guard lets the agent push a release tag: `git push <remote> vX.Y.Z` for an annotated local tag whose commit is on `<remote>/<default>`, never forced, only when `autonomy` is `merge`; every other tag push, and every tag push under `pr` or `supervised`, stays denied (GRD-R48, which supersedes GRD-R46). Closes DEC-GRD-09, option (a). (2) A release is a separate command, `/release` (a playbook, `playbooks/release.md`, and a skill), and `/deliver all` proposes running it when a release looks due, and never starts it: a release slice is complete or, with no slices, nothing is ready and done tickets exist since the last tag (DLV-R76, DLV-R77, DLV-R78). Closes DEC-DLV-07, option (a). (3) The agent proposes the version number from the changelog and its migration notes, and the person confirms or changes it once, before anything is prepared (DLV-R76). Closes DEC-DLV-08, option (a).
- Why: the owner wants a release to run in the same automated process as define and deliver ("I want releases to be able to be released in the same automated process of vibecoding as define/decide/etc"), with the number staying a human commitment. The guard allowed branch pushes only, so (1) loosens a security boundary; the owner decided it after being told that `autonomy` defaults to `merge` (CONF-R06), so the rule is on by default for every project that does not set `pr` or `supervised`. Contradicts a done criterion: US-GRD-20/AC2 (a push naming a branch that does not exist locally is denied) no longer holds for a tag; the owner agreed to list it under `replaces:` of US-GRD-23, which restates it in full when delivered.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R48 (GRD-R46 superseded), DLV-R76, DLV-R77, DLV-R78, DEC-GRD-09, DEC-DLV-07, DEC-DLV-08 (all done), US-GRD-23, TASK-DLV-11, US-DLV-47 (drafts), TASK-DLV-10 (a Note). The agent's proposals, to settle at refinement and not decided: the exact cases and wording of the `RELEASE` line, the version rule (a minor bump for a breaking change while the major is 0), and that the project-specific steps stay in its "Releasing" bullet of `AGENTS.md`.
- Platform changes: none.

### 2026-12-24 — Install lines follow a moving latest tag

- Decision: the install commands (the one-liner, the clone-then-run commands, and the agent prompt) in `README.md`, `AGENT-INSTALL.md`, and `guide/install.md` name the tag `latest`, not a version number; every other link in the shipped files, the `kitchen.yml` comment of an installed project, and the `init.py` docstring and update hints stay pinned to the version. A workflow in this repository points `latest` at each new `vX.Y.Z` tag when it is pushed, and can be run by hand for a named tag, which is how `latest` is first created. `guide/install.md` also documents installing a fixed release (`--version vX.Y.Z`, or the one-liner with the version in its URL). `init.py` still installs the exact tag of its own `VERSION` and has no "latest" lookup. Closes DEC-INST-05. INST-R28 is superseded by INST-R46; INST-R01's wording "the pinned URL" is fixed; INST-R47 is new.
- Why: the owner asked that the README's install instructions follow a `latest` tag, so that a release no longer means editing three documents and a requirement, and so that the pinned lines of 0.2.0 stop going stale. Cost accepted: a moved tag is a mutable ref (what `curl | python3` fetches can change without a commit on `main`), which the documented pinned form offsets. Checked on 2026-12-24: GitHub serves raw files with `max-age=300`, so a moved tag can take up to five minutes to show; the repository's ruleset "Protect main" targets branches only. Not confirmed in GitHub's documentation: that a workflow can force-move an existing tag and that a tag moved by `GITHUB_TOKEN` starts no other workflow; TASK-INST-05 treats its first run as that check and stops to ask if the token cannot do it.
- Decided by: Ianick Noejovich (option (d) of DEC-INST-05; install lines only; a workflow moves the tag; the pinned form stays documented).
- Reported by the owner on 2026-12-24, recorded as said and not decided: (1) shields.io badges in `README.md`, for TASK-INST-04 (proposed AC2) and not for this change. (2) The agent should be able to push the release tag, so a release runs in the same automated flow as define and deliver; `/release` should be a separate command, and `/deliver all` should propose running it when it deems fit (for example when every ticket of a release slice is done). The guard allows branch pushes only today (GRD-R39 and the push rule it implements), so (2) needs decision rounds for a narrow tag-push rule, the `/release` command and the `/deliver` proposal, and who chooses the version number; they follow this change. (3) A later major version that puts every script behind one `kitchen` command, filed as DEC-INST-06 (draft).
- Recorded in: INST-R46, INST-R47, INST-R28 (superseded), INST-R01 (wording), US-INST-32 (draft; replaces US-INST-23/AC1 and AC3), TASK-INST-05 (draft), DEC-INST-05 (done), DEC-INST-06 (draft), TASK-INST-04 (proposed AC2 and an open question), TASK-DLV-10 (a Note), `backlog/INST-install/epic.md` (`## Open`).
- Platform changes: none yet. The workflow of TASK-INST-05 is one, and needs the owner's yes at its delivery.

### 2026-12-24 — Release 0.2.0 is prepared

- Decision: release 0.2.0 is prepared on the branch `release-0.2.0`, following the "Releasing" bullet of `AGENTS.md`: `## Unreleased` in `CHANGELOG.md` is renamed `## 0.2.0 — 2026-12-24` (its entries were read first; the ones about the `remote` setting being unread were already fixed by TASK-CONF-04 and US-GRD-22, and `### Migration notes` is present); `VERSION` in `init.py` is `0.2.0`; every link pinned to `v0.1.0` in `README.md`, `AGENT-INSTALL.md`, `guide/`, `template/`, the `init.py` docstring, and the comment on line 2 of the root `kitchen.yml` is `v0.2.0`, with `"version"` and "For v0.1.0:" in `guide/install.md`, which the release test does not catch, bumped too; `python3 init.py update --source . --yes` refreshed the root copies and `kitchen.lock`. Tagging `v0.2.0` and publishing it are left to a person, because the guard allows branch pushes only and the procedure says a person tags.
- The number: the agent chose 0.2.0 on the owner's instruction on 2026-12-24 to make the release while away. The procedure says a person chooses the number, so the owner confirms 0.2.0 or says another before the tag is made. Reason for a minor bump: `host` in `kitchen.yml` is now required, so a project installed before this release stops until it adds the key (in the migration notes).
- What the first run of the procedure showed (the bullet in `AGENTS.md` is unchanged here, because edits to it need a person's yes; the corrections are proposed in the change request): (1) `update --source .` works and prints the migration notes of the new section, so the section's heading and its `### Migration notes` are what it reads. (2) Two version mentions are not found by `tests/test_release.py`: the `kitchen.yml` comment, which the procedure already names, and `"version": "0.1.0"` and "For v0.1.0:" in `guide/install.md`; a grep for `v0.1.0` and `0.1.0` finds them. (3) A requirement and two done criteria name the version: INST-R28 and US-INST-23's AC1 and AC3 say v0.1.0, so after the release they no longer match the documents; filed as DEC-INST-05 (draft), not decided. (4) The merge gate wants the merge made from a clean checkout of the pull request's head, so the merge step switches to the branch first. (5) Reading `## Unreleased` "for stale statements" is not enough: the final review found that the section named about two thirds of what shipped since `v0.1.0` and left out the changes to the configuration loader, `backlog_check.py`, `gate pr`, `release-notes`, `pr-body`, and the playbook wording, some of which can stop a project after `update` and need a migration note. The release adds the missing entries and three migration notes (a leading `/` in a glob, `replaces:` validation, the `gate pr` rule for replaced criteria), found by listing every `feat` and `fix` commit that touches `template/` or `init.py` since the tag and checking each ticket ID against the section; and drops a sentence of the US-GRD-20 entry that pointed to entries that do not exist. The check belongs in the procedure; it is part of TASK-DLV-10.
- Filed: DEC-INST-05 (draft: INST-R28 and two criteria of US-INST-23 name the version) and TASK-DLV-10 (draft: the three procedure corrections above, the bare-version grep, the merge from the branch's checkout and the commit-list check, and a release test for the three places the test misses). Left on purpose, to a person: the `v0.1.0` link in the approved historical spec `docs/spec-v0.1.md` (line 344), and "v0.1" in `guide/hosts.md` and `template/gitlab/gitlab-ci.yml` names the first version's behavior, and whether it becomes "this release" depends on SPK-HOST-01.
- Decided by: the agent, under the owner's instruction (the number to be confirmed by the owner); nothing here decides a DEC.
- Recorded in: `CHANGELOG.md`, `init.py`, `kitchen.yml`, `kitchen.lock`, `README.md`, `AGENT-INSTALL.md`, `guide/`, `template/playbooks/deliver.md` and the root `playbooks/deliver.md`, DEC-INST-05, TASK-DLV-10, `backlog/INST-install/epic.md` and `backlog/DLV-delivery/epic.md` (`## Open`).
- Platform changes: none.

### 2026-12-24 — US-GRD-22 delivered: the guard's other messages and comments name the configured remote

- Decision: the guard's remaining texts that named `origin` as the remote to push to name the configured remote (CONF-R30). (1) The force-push ask says `rewrites the branch on <remote>` (AC1). (2) The `glab mr create --push` and `--fill` denials, the `gh repo sync` denial, and the host-API denial (a merge endpoint without a standalone `merge` word such as `/merges`, a ref or its deletion, a commit to a branch) name `git push [-u] <remote> <branch>`, and no other remote (AC2); with no `remote` key each reads exactly as before, with `origin` (AC3). (3) A module function `push_remote()` in `template/claude/hooks/guard.py` gives the remote at the time a message is made: the configured remote, or `origin` when the project does not load (the help line's rule, US-GRD-20/AC2, US-GRD-21/AC3), which is what the person chose on 2026-12-23 for AC4; `help_line()` is now built on it, with no change of behavior. (4) The comment on `TIMEOUT` says the merge gate fetches "the configured remote", the docstring of `guard_glab_create` says a push is only `git push [-u] <remote> <branch>` where `<remote>` is the configured remote, and the `CHANGELOG.md` sentence of the US-GRD-20 entry now reads "A forced push still asks, and its ask names `<remote>` as the remote whose branch is rewritten (US-GRD-22)"; no new `## Unreleased` entry, as the ticket says (AC5). (5) The root `.claude/hooks/guard.py` and `kitchen.lock` are refreshed with `init.py update --source .` (AC6).
- Wording decided here, as the criteria name no text: the new `CHANGELOG.md` sentence, the `TIMEOUT` comment, the docstring clause, and the comments of `push_remote()` and at the force-push ask. The messages keep their words; only the remote changes.
- Tests (`tests/test_guard_configured_remote_messages.py`, 10): the exact text of each message with `remote` unset and `remote: upstream` (so no other remote can appear), each force-push shape, an invalid `kitchen.yml` and a missing script for the project that does not load, the comments and the sentence, and the root copy (byte equality, and its behavior in a throwaway project). AC3 and AC4 state defaults, which a hard-coded `origin` satisfies before the work, and `gate red` wants a failing test for each criterion, so those tests also set `remote` (AC3), or repair the load failure (AC4), and expect the message to follow. The host-API calls tested are the ones that reach the message itself: a call whose text holds a standalone `merge` or `push` word (`pulls/1/merge`) is denied by the plain-command rule first, with the load error when the project does not load (US-GRD-21/AC3). No test changes after the freeze.
- Why: SPK-DLV-07 found that under `remote: upstream` these messages told an agent to push to `origin`, which the guard denies (GRD-R46).
- Decided by: Ianick Noejovich settled the criteria at refinement (2026-12-23 and 2026-12-24), including that the messages name `origin` when the guard cannot know the remote (AC4); the agent chose the wording above. The plan review (one WARNING: no merge endpoint in AC2's tests, fixed; three SUGGESTIONs, handled), the tests review (three SUGGESTIONs: one fixed, two kept as deliberate wording of the tests), and the final review (no findings) passed with `CRITICAL: 0`. No gaps found.
- Recorded in: US-GRD-22, `CHANGELOG.md`, `template/claude/hooks/guard.py`, `.claude/hooks/guard.py`, `kitchen.lock`, `tests/test_guard_configured_remote_messages.py`.
- Platform changes: none.

### 2026-12-24 — TASK-DLV-09 delivered: the playbooks and the contributing guide use the configured remote

- Decision: the text an agent follows names the configured remote where it named `origin`, with no change to a script or the guard. (1) `template/playbooks/deliver.md` says once, in the prose at the start of "Picking" before the first command that uses it, that `<remote>` is the `remote` of `kitchen.yml` and `origin` when the key is not set (CONF-R30); the fetch in "Picking", the pulls in steps 1, 12, and 14, the pushes in steps 5 and 11, and the fetch and merge in step 8 name `<remote>`, and so does the diff range in "Reviews", `<remote>/<default>...HEAD` (AC1, AC2, AC6, AC7). (2) `template/playbooks/review.md` names the same range in the `diff` row, followed by "(`<remote>` is the configured remote)", because that file is read without `deliver.md` (AC2). (3) `template/playbooks/define.md` says `--refine` lists an `in-progress` ticket "with no branch on the configured remote", and the guard row of `template/CONTRIBUTING.md` says a push is `git push [-u] <remote> <branch>`, where `<remote>` is the `remote` of `kitchen.yml` (`origin` when it is not set), while `remote.<remote>.push` and `remote.<remote>.mirror` are unset (AC3). (4) The root copies and `kitchen.lock` are refreshed with `init.py update --source .` (AC8). With no `remote` key every changed line reads as before, apart from those clauses (AC4, checked by a script that put `origin` back and removed the clauses, then compared each file with `origin/main`).
- Replaced criteria: US-DLV-01 AC4, US-DLV-23 AC2, US-DLV-26 AC2, and US-DLV-33 AC1 are crossed out as `(removed 2026-12-24, replaced by TASK-DLV-09)`, each restated in full by one criterion of this ticket (AC5, AC6, AC7, AC2). Their references were repointed with no other change to the text: US-DLV-46's Note cited the first three, which now read TASK-DLV-09/AC5, TASK-DLV-09/AC6, and TASK-DLV-09/AC7, and SPK-DLV-07's Context cited all four, which now read TASK-DLV-09/AC5, TASK-DLV-09/AC6, TASK-DLV-09/AC7, and TASK-DLV-09/AC2. AC5 (the reasons `deliver.py next` waits on a ticket) describes behavior the script already had, so it is shown by the output of `next` in a throwaway project with `remote: upstream`, as DEC-DLV-06 (option (a)) accepted, not by a test that fails first: a ticket assigned to a person, one with an unfinished blocker, one whose branch an open change request holds, and one whose branch is pushed only to `upstream` each printed their `WAIT` line; one pushed only to `origin` was offered; an in-progress ticket with no branch on `upstream` printed `in-progress with no branch: ask who holds it`.
- Wording decided here, as the criteria require wording and name no text: the sentence that defines `<remote>` ("`<remote>` in the commands below and in the steps is the `remote` of `kitchen.yml`, and `origin` when the key is not set (CONF-R30)."), the clause in `review.md` (the criterion's own words), the `--refine` clause ("on the configured remote"), and the clause in the CONTRIBUTING row ("where `<remote>` is the `remote` of `kitchen.yml` (`origin` when it is not set),"). The `CHANGELOG.md` entry under `## Unreleased` is new.
- Why: SPK-DLV-07 found that under `remote: upstream` the playbook told an agent to run `git push -u origin <branch>`, which the guard denies (GRD-R46), and four live criteria of done tickets named `origin`.
- Decided by: Ianick Noejovich settled the criteria at refinement (2026-12-23 and 2026-12-24), including where the playbook says `<remote>` comes from and keeping eight criteria in one task; the agent chose the wording above. No test changes (an untestable task: step 6 skipped, no tagged test); no gaps found. The plan review and the final review passed with `CRITICAL: 0`.
- Recorded in: TASK-DLV-09, US-DLV-01, US-DLV-23, US-DLV-26, US-DLV-33, US-DLV-46, SPK-DLV-07, `CHANGELOG.md`, `template/playbooks/`, `template/CONTRIBUTING.md`.
- Platform changes: none.

### 2026-12-24 — TASK-CONF-04 delivered: the remote setting is described as every reader uses it

- Decision: the `remote` setting is described as the code now reads it, in four places, with no behavior change. (1) The comment on `Config.remote` in `template/scripts/kitchen_lib.py` lists the readers (the default-branch lookup, the pushed branches, the delivery gates and `status`, `--refine`, and the guard's push, fetch, and pull rules) and says `doctor` accepts and checks the setting but reads no git remote to choose the host (AC1). (2) The `remote` row of `guide/configuration.md` says the same, edited in place (AC3). (3) In `CHANGELOG.md` under `## Unreleased`, the `remote` entry under Added no longer says nothing reads the setting yet, and the guard's fetch and pull entry loses the sentence "the other denials keep `origin` in theirs until US-GRD-20 ships, and a push still needs `origin` until then"; what the guard's other messages name is left to US-GRD-22 (AC4). (4) The root `scripts/kitchen_lib.py` and `kitchen.lock` are refreshed with `init.py update --source .` (AC5). The new wording of the `CHANGELOG.md` `remote` entry (it lists the same readers and points to the entries below) was chosen here because AC4 says only what the entry must stop saying; the guide row also names `deliver.py next` and `status` as the readers of the pushed branches, the way the host-adapter entry does.
- Why: the stories that read the setting (US-CONF-20, US-HOST-15, US-GRD-20, US-GRD-21, US-DLV-46, US-DEF-36) shipped, and the texts that said "later" or "as their stories ship" had become false (found by SPK-DLV-07).
- Decided by: Ianick Noejovich settled the criteria at refinement (2026-12-23 and 2026-12-24); the agent chose the replacement wording above. No test changes (an untestable task: no tagged test, step 6 skipped); no gaps found. The final review passed with `CRITICAL: 0`; its one WARNING (this entry and the record were not yet written) is closed by this entry.
- Recorded in: TASK-CONF-04, `CHANGELOG.md`, `guide/configuration.md`, `template/scripts/kitchen_lib.py`.
- Platform changes: none.

### 2026-12-24 — The three remote-text tickets are refined and ready

- Decision: TASK-CONF-04, TASK-DLV-09, and US-GRD-22 passed refinement and are `ready`, `refined: 2026-12-24`, owner Ianick Noejovich, so the `remote` setting is consistent before the next release. (1) TASK-CONF-04: its second criterion is crossed out because US-DEF-36 already fixed the `Host.remote` docstring; AC1 and AC3 name the readers the code has now (the default-branch lookup, the pushed branches, the delivery gates and `status`, `--refine`, and the guard's push, fetch, and pull rules); a new AC4 removes the two stale `CHANGELOG.md` clauses (nothing reads the setting yet; the other denials keep `origin` until US-GRD-20 ships, and a push still needs `origin`), leaving what the guard's other messages name to US-GRD-22; a new AC5 checks the root copy. (2) US-GRD-22: its open question is settled, the guard's other messages name `origin` when it cannot know the remote, as the help line of US-GRD-20 does (AC4, covering each message of AC2); `gh repo sync --force` is named; AC1 and AC2 say the messages name `<remote>` and no other remote; a new AC5 covers the comments, the docstring, and the `CHANGELOG.md` force-push sentence, and a new AC6 the root copy. (3) TASK-DLV-09: it lists four criteria of done tickets under `replaces:` (US-DLV-01 AC4, US-DLV-23 AC2, US-DLV-26 AC2, and US-DLV-33 AC1), each restated in full by one criterion here (AC5, AC6, AC7, and AC2) so the delivery can repoint every reference to it; `<remote>` is defined once, in `deliver.md`, as the `remote` key of `kitchen.yml`, without the `kitchen_lib.py --config` command; the task is renamed to name `next`'s wait reasons, which AC5 closes (DEC-DLV-06); it keeps eight criteria in one task, with a Note.
- Why: the first reviews found that TASK-CONF-04's AC2 was already true, that its `CHANGELOG.md` sentence had no owner, that TASK-DLV-09 would have left the other parts of three replaced criteria with no live criterion (and made the delivery stop on US-DLV-46's references), and that US-GRD-22's open question was bare. The second reviews found no CRITICAL in two tickets and one in TASK-DLV-09 (its AC4 contradicted AC3); the third review of TASK-DLV-09 found none. The fixes after the second round (wording, citations, a corrected note, Given/when/then form for US-GRD-22's AC5 and AC6) were not reviewed again for TASK-CONF-04 and US-GRD-22.
- Decided by: Ianick Noejovich, choosing the recommended option in every round (2026-12-23 and 2026-12-24).
- Recorded in: TASK-CONF-04, TASK-DLV-09, US-GRD-22.
- Platform changes: none.

### 2026-12-23 — A spike for parallel tests and a draft task for the README

- Decision: two drafts are filed, nothing else. SPK-DLV-08 (EP-DLV, `source_reqs: []`) asks whether the test suite passes when run in parallel and how much time that saves; it is a spike, not a task, because its answer decides what a task would say. TASK-INST-04 (EP-INST, `source_reqs: []`) is a draft task to show the define, deliver, and review loop in `README.md` with a diagram, asked for by the owner; its one criterion is a proposal and what the README shows, and for whom, is an open question for refinement. Neither is `ready`, and both have `owner: TBD`.
- Why: the checks take 5 to 8 minutes per pull request, and a local run measured 622 tests in 185 seconds with no few tests dominating, so parallel runs are the lever, but nobody has checked that the tests are safe to run in parallel (not verified). The README idea was said in conversation and, as `AGENTS.md` says, nothing lives only in chat. The options of dropping the duplicate Python job and skipping the full suite on description edits are named in the spike's follow-ups, not decided; the second changes a framework file.
- Decided by: Ianick Noejovich (a spike in EP-DLV, the README task in EP-INST, both as drafts).
- Recorded in: SPK-DLV-08, TASK-INST-04, `backlog/DLV-delivery/epic.md` (`## Open`).

### 2026-12-23 — The release procedure is written in AGENTS.md

- Decision: the steps for cutting a release of Test Kitchen are a "Releasing" bullet under `## This project` in `AGENTS.md`, as a plain documentation change: no requirement, no ticket, no DEC. A person chooses the version number and tags the merge commit; an agent or a person prepares the release change request. The steps were reconstructed from the header of `CHANGELOG.md` and from `tests/test_release.py`, not from a written procedure (none existed), and they are not yet run end to end: the release that first follows them confirms or corrects them.
- Why: before this, a release depended on someone remembering the steps. `AGENTS.md` is read by every agent and maintainer here and is project-specific; `CONTRIBUTING.md` ships to every installed project, and `docs/requirements/` holds what the product must do. The placement and who tags were decided at a checkpoint, so no DEC is open. A DEC, a task with criteria, or a story that scripts the version bump were offered and not chosen; the last stays an idea until the person wants the bump automated.
- Decided by: Ianick Noejovich (the placement, who tags, and "plain docs change" over a DEC or a task).
- Recorded in: `AGENTS.md` (`## This project`, "Releasing").

### 2026-12-23 — How US-DLV-01 AC4 is closed

- Decision: US-DLV-01 AC4 ("pushed to origin") is closed by replacement, not by an edit in place and not by a new story. TASK-DLV-09 proposes it under `replaces:` with a new criterion, AC5, that restates all four reasons `next` waits on with "the configured remote". The behavior already follows the configured remote, so AC5 is shown by the output of `next` with `remote: upstream`, not by a test that fails first. Closes DEC-DLV-06.
- Why: it is the replacement path the repository already uses; (b) would add a WAIT-line change no requirement asks for, (c) would rewrite a done ticket outside the two allowed edits, and (d) would leave a live criterion that contradicts CONF-R34.
- Decided by: Ianick Noejovich, option (a), the recommended one.
- Recorded in: DEC-DLV-06 (Outcome), TASK-DLV-09 (AC5, Notes), `backlog/DLV-delivery/epic.md`.

### 2026-12-22 — US-INST-30 doctor reads the host only from kitchen.yml and accepts remote

- Delivered: `init.py doctor` takes the host only from `kitchen.yml`'s `host` and reads no git remote to choose it (INST-R42, INST-R43; AC1, AC2). The mismatch warning reads `kitchen.yml says host <x>, but the CI files installed are for <y>`, with the same two-direction fix, and the host CLI checked is `<x>`'s. With no readable `kitchen.yml` (missing, not valid YAML, not a mapping, not UTF-8 text), or a `host` that is absent, empty, not one of the three hosts, or not a single string (a list, a mapping, a number, `false`, `0`), there is no warning and the CLI of the lock's host is checked. `doctor` accepts `remote` as a known key, passes it absent, empty, or valid (trimmed), and fails an invalid one with an error naming `remote` and showing the value as parsed in its Python `repr` (INST-R44, CONF-R30; AC3). A new install's `kitchen.yml` lists `# remote: origin   # optional: ...` commented out (INST-R13; AC4). Files: `init.py`, `template/kitchen.yml.tmpl`, `guide/install.md`, `guide/configuration.md`, `CHANGELOG.md`.
- Built behavior the ticket left open, decided here: (1) The failure text for an invalid `remote` is `remote must be a git remote name (ASCII letters, digits, `.`, `_`, `-`; not starting with `-` or `.`), got <repr>`, in the style of the neighboring `host must be one of ...` message and with the loader's pattern and `repr`; `init.py` keeps its own copy of the pattern, as it does of the known keys. (2) A `kitchen.yml` that is not UTF-8 text is reported as `kitchen.yml is not UTF-8 text` in the failed configuration check (it made `doctor` raise). (3) Usability of `host` is decided by type and value (a string in the three), not by truth value, so `host: false` and `host: 0` are unusable like a list; a list as `host` raised before (`HOST_CLI.get` of an unhashable value). (4) A valid `host` is compared even when the configuration fails for another reason (an unknown key, say), as before. (5) A `kitchen.yml` that exists but cannot be read (permissions) is left as it is and still makes `doctor` raise: no criterion lists it, and a test for it could not fail when the tests run as root (the tests review rejected a test that skips itself), so the plan's `OSError` handling was dropped rather than shipped untested; it is not filed as a gap.
- Test changes: one, after the freeze. `tests/test_init_doctor_host_remote.py` (new; tagged `us_inst_30_ac1` to `ac4`): the helper `DoctorCase.lines` returned each checklist line with its `WARN  `/`FAIL  ` status while the assertions compared titles, so the assertions of the AC1 wording and the `FAIL  kitchen.yml:` checks could never pass; the helper now returns the title without the status. No assertion was weakened or removed. Before the change, 10 of its 12 tests failed for the missing behavior (checked on the freeze commit) and two passed as regression guards (a matching host warns nothing; a `host: gitlab` against a GitHub lock checks `glab`). An unreadable-file test the plan had was dropped before the freeze (see (5)); the tests review's other warnings were taken (a date, a tab and a newline around a `remote`, more unusable `host` values, and a manual lock). `tests/test_init_host_switch.py`: `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` keeps its name and tag and now sets `host: gitlab` against the GitHub lock (with a GitLab `origin` that decides nothing) and asserts the new wording, as the ticket's Notes say.
- Replaced criteria: US-INST-20/AC1 is crossed out as `(removed 2026-12-22, replaced by US-INST-30)`. The references to it in done tickets are repointed to US-INST-30/AC1, the one live criterion that holds the replaced behavior as the person decided (the host `doctor` compares comes from `kitchen.yml` only; the suggestion of `update --host <that host>` stays): US-INST-25 (its AC4 and a Note) and TASK-DLV-08 (a sentence in its description that names US-INST-25's citation).
- Gaps filed: none. Noted instead, as the diff review's two SUGGESTIONs (no criterion or requirement is unmet by either): (a) `init.py` copies `CONFIG_KEYS` and `REMOTE_PATTERN` from `scripts/kitchen_lib.py` on purpose, and nothing compares the copies; a drift test would turn the "keep the two equal" comment into a guard. (b) `load_config` sorts the unknown keys, so a `kitchen.yml` with keys of mixed types (`1: a` beside `foo: b`) makes `doctor` raise a `TypeError`; no criterion covers it. Both belong to whoever next changes `doctor`'s configuration check or the known keys, and neither blocks this ticket.
- Decided by: the ticket, INST-R42 to INST-R44, CONF-R30, and DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) fixed the behavior, with the person's choices of 2026-12-10 (the entry "Doctor reads the host only from kitchen.yml"); the agent decided the items above, none of which answers an open DEC (the open DEC, DEC-DLV-06, is about `deliver.py next`).
- Recorded in: `init.py`, `template/kitchen.yml.tmpl`, `tests/test_init_doctor_host_remote.py`, `tests/test_init_host_switch.py`, `guide/install.md`, `guide/configuration.md`, `CHANGELOG.md`, US-INST-30, US-INST-20 (criterion crossed out), US-INST-25 and TASK-DLV-08 (references repointed).
- Platform changes: none.

### 2026-12-22 — US-DLV-46 the gates and status use the configured remote

- Delivered: `deliver.py gate pr` without `--base`, `gate merge`, and `status` (`template/scripts/deliver.py`) use the configured remote (`remote` of `kitchen.yml`, CONF-R30; `origin` when unset) where they named `origin` (DLV-R72, DLV-R73, DLV-R74, CONF-R34; AC1 to AC6). The base is `<remote>/<default>`, else the local default branch with `NOTE <remote>/<default> does not exist: measuring from the local <default> branch`, else a failure naming `<remote>/<default>` and asking for `--base=<rev>` (AC1); `gate merge` fetches `<remote>` and names it in its behind failure (AC2), its fetch failure, now ending `up to date with <remote>/<default>` (AC3), and the advice for a change request the host cannot merge (AC4); `status` prints `on <remote>` / `not on <remote>` for in-progress branches as of the last fetch (AC5) and reads the last fetch of the configured remote when the host cannot be read, under the same `NOTE claimed branches read from the last fetch` (AC6). The usage text and docstrings of `deliver.py` that named `origin`, `guide/hosts.md` line 42, and `CHANGELOG.md` say so (the entries that said the gates and `status` "still name `origin`" are updated). The root copies `scripts/deliver.py` and `scripts/kitchen_lib.py` (a docstring only) and `kitchen.lock` are refreshed through `init.py update`. The five criteria the ticket replaces are crossed out as `(removed 2026-12-22, replaced by US-DLV-46)`: US-DLV-15/AC3, US-DLV-17/AC2, US-DLV-17/AC6, US-DLV-20/AC2, US-DLV-20/AC3.
- Built behavior the ticket left open, decided here: (1) The gates read the `remote` of the checkout's `kitchen.yml`, not of the `--head` revision. The base is chosen before the revision is read, `gate merge` requires a clean checkout of the head (so the two are the same there), and `kitchen_lib.default_branch` already reads the checkout; the criteria say "the configured remote" and do not say whose configuration. The docstrings of `default_base` and `default_branch` say so, and a test pins it (an uncommitted `remote: upstream` in the checkout, none in the committed `kitchen.yml`). (2) `gate merge` takes its base from `default_base`, as AC1 says ("or runs it on the live description"), so after a fetch that failed it can fall back to the local default branch with the NOTE, and with no base at all reports one more failure instead of a traceback. (3) `merge_failures` takes the remote as an optional fifth argument whose default is `origin`, so the three-argument calls of the frozen `tests/test_deliver.py` keep working; the one real caller passes the configured remote. The final review suggested making it required once those tests are updated through a ticket of their own: noted here, not filed. (4) The fetch failure text is "could not fetch `<remote>/<default>`, so cannot tell whether the branch is up to date with `<remote>/<default>`": the old sentence ended at "up to date", and AC3 names the remote at the end. (5) The in-progress line is built as `on <remote>` / `not on <remote>`; the fallback NOTE keeps its text.
- Test changes: none after the freeze. `tests/test_dlv_configured_remote.py` (27 tests, tagged `us_dlv_46_ac1` to `ac6`) is new; each runs with `remote: upstream` beside a different `origin`, and the default case runs beside it. Nine of them (seven default-case tests, the explicit `--base` test, and the host-readable READY list) pass before the change and guard behavior that already held, and 18 fail for the missing behavior; `gate red` needed, and found, a failing test for every criterion. The file builds its fixture tickets' tags and decision ID from parts so that it carries no tag or `DEC-` mention of a ticket that is not in this backlog (the `no-trace` header would have hidden its own tags). The existing tests in `tests/test_deliver.py` that pin `origin` text with no `remote` key pass unchanged. The plan review (0 critical, 2 warnings, 2 suggestions) led to decision (1) and its test, the `gate merge` fallback test, and the "never existed" tests; the tests review (0 critical, 3 suggestions) to two comments and a `gate merge` "neither exists" test.
- Gaps filed: a note on US-CONF-21 (draft): its Notes said US-DLV-46 would make the gates read the revision's `remote`, but no criterion of US-DLV-46 asks for it and decision (1) reads the checkout's; whether a gate judging `--head=<rev>` should read `<rev>`'s `remote` is for a person to settle there. The playbooks' command text and US-DLV-01/AC4, US-DLV-23/AC2, and US-DLV-26/AC2, which also name `origin`, stay with SPK-DLV-07 as the ticket says. Repointed references: US-HOST-13 and TASK-DLV-08 cited US-DLV-20/AC2; each now cites US-DLV-46/AC6, the one live criterion that restates the whole replaced criterion, with no other change to either ticket.
- Decided by: DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) and DLV-R72 to R74 fixed the behavior; the agent decided the items above, none of which answers an open DEC (the open DEC, DEC-DLV-06, is about `deliver.py next`, which this change does not touch).
- Recorded in: `template/scripts/deliver.py`, `template/scripts/kitchen_lib.py`, their installed copies, `tests/test_dlv_configured_remote.py`, `guide/hosts.md`, `CHANGELOG.md`, US-DLV-46, US-DLV-15, US-DLV-17, US-DLV-20 (criteria crossed out), US-HOST-13 and TASK-DLV-08 (reference repointed), US-CONF-21 (note).
- Platform changes: none.

### 2026-12-22 — TASK-DLV-08 is delivered

- Delivered: `template/backlog/README.md` (the `replaces` field bullet and the rule that a `done` ticket is never rewritten), `template/playbooks/define.md` (item 2 of the apply checklist, the "Done tickets are never rewritten" bullet, step 4 of mode `change`), `template/playbooks/deliver.md` (the "Replaced criteria" bullet of step 10 and a new "Stop and ask" bullet), `guide/define.md`, and `guide/why.md` now name the two edits a `done` ticket allows when the ticket that lists a criterion under `replaces:` is delivered: crossing the criterion out, and repointing each reference `<ID>/AC<n>` to it in the body of a `done` ticket to the live criterion of the delivered ticket that holds the replaced behavior (AC1 to AC6; DLV-R75, DEF-R57, DEF-R58). The root copies of the README and the two playbooks and `kitchen.lock` were refreshed with `init.py update --source . --yes` in a separate `chore:` commit (AC7). The five criteria this task replaces are crossed out as `(removed 2026-12-22, replaced by TASK-DLV-08)`: TASK-DLV-02/AC1, TASK-DEF-04/AC2 and AC3, TASK-DEF-10/AC1 and AC2. A search of the repository for those five found no reference to them in a `done` ticket (or anywhere outside this ticket's `replaces:` line and the `delivery/` records, which are history), so no reference was repointed.
- Built behavior the ticket left open, decided here: (1) Where the criteria say a repoint goes to the live criterion that "holds all of the replaced behavior" and stops when "no single" one does, the texts say "the one live criterion", and that the delivery stops and asks when none does or more than one does, the reading of the ticket's Notes (more than one is a person's choice, not the agent's); the README, `define.md` (item 2 and the bullet), and `deliver.md` (step 10 and the stop) carry both cases, and the guides and the checkpoint sentence in step 4 of mode `change` use the criteria's short form. (2) Step 10 gives a search to find the references, `grep -rnE '<replaced ID>/AC<n>([^0-9]|$)' backlog` (an `AC1` pattern does not take `AC10`), and says the records under `delivery/` are history and are not edited. (3) Each repoint is listed in the change request as a `## Decisions` bullet naming the ticket, the old and the new reference, ending `Log: <entry title>`, because that is the section whose bullets the checker ties to a log entry. (4) Each sentence sits where the old one sat and extends it; the `replaces` bullet of the README points to "Rules" for "same change request" and "no other change to the ticket's text". (5) `CHANGELOG.md` has an entry under `### Changed` (no criterion asks for it; the installed playbooks and README change, and `init.py update` brings them), citing the requirements and the ticket, with `Migration: none.`
- Test changes: none; an untestable task, so no step 6, no `gate red`, and no freeze commit. Each criterion was shown by the plan's reading of the named text, and the final review read each against its criterion: AC1 to AC6 by reading, AC7 by `init.py update --source . --dry-run` (nothing to add or update) and `init.py doctor` (all checks passed). The plan review (0 critical, 2 warnings, 3 suggestions) led to the "more than one" reading above, the stale-docstring gap below, an AC1 check that shows the change, and the CHANGELOG wording; the diff review (0 critical, 2 warnings that were the capture steps then not yet done, 2 suggestions: the step 4 checkpoint sentence in `define.md` and the README bullet use a shorter form than their neighbors, which the criteria allow and the neighboring places state in full) led to no change.
- Gaps filed: the docstring of `_replaces` in `template/scripts/backlog_check.py` still calls crossing out "the one allowed edit of a done ticket". No criterion of this task lets it touch a code file, so it is a note on US-DEF-38 (draft, changes the same function). US-INST-30 and US-DLV-46, which waited for this task, and TASK-DLV-09 are unblocked.
- Decided by: the person decided the rule on 2026-12-10 and 2026-12-22 (the entries "A delivery may repoint a reference to a replaced criterion" and "How a delivery repoints a reference to a replaced criterion"); the agent decided the items above, none of which answers an open DEC.
- Recorded in: TASK-DLV-08; `template/backlog/README.md`, `template/playbooks/define.md`, `template/playbooks/deliver.md`, and their installed copies; `guide/define.md`; `guide/why.md`; `CHANGELOG.md`; TASK-DLV-02, TASK-DEF-04, TASK-DEF-10 (criteria crossed out); US-DEF-38 (note).
- Platform changes: none.

### 2026-12-22 — How a delivery repoints a reference to a replaced criterion

- Decision: TASK-DLV-08 is rewritten and the rule of the 2026-12-10 entry "A delivery may repoint a reference to a replaced criterion" is settled. A delivery repoints a reference `<ID>/AC<n>` to a criterion it replaces, anywhere in the body of a `done` ticket, to the one live criterion of the delivered ticket that holds all of the replaced behavior, in the same change request and with no other change to the ticket's text, and lists each repoint in the change request. It needs no further yes: like crossing out, it is an exception to asking before editing a ticket's criteria. When no single live criterion holds all of the behavior (a split criterion, or only a part held), or the reference is in a `fixes:` list, the delivery stops and asks. The two edits (crossing out and repointing) replace "the one edit" a `done` ticket allowed. This extends the 2026-12-10 entry, which allowed the repoint in "a criterion or a Note" and left open whether it needs a yes.
- Requirements: DLV-R75, DEF-R57, and DEF-R58 supersede DLV-R51, DEF-R46, and DEF-R54 (a change of meaning, so a supersession and not a wording fix). The wider reach ("anywhere in the body", beyond the 2026-12-10 "a criterion or a Note") follows from the checker, which scans a ticket's whole body.
- Tickets: TASK-DLV-08 has seven criteria (the README, `define.md`, the "Replaced criteria" step and the "Stop and ask" list of `deliver.md`, `guide/define.md`, `guide/why.md`, and the root copies). It lists under `replaces:` the five criteria of done tickets that call crossing out "the one" allowed edit: the only criterion of TASK-DLV-02, the second and third of TASK-DEF-04, and the first and second of TASK-DEF-10. The person approved listing them (warned and shown first). The fixture clause and `CONTRIBUTING.md` of the first draft are dropped (no test can fail first; no sentence to change).
- Why: the first ticket review of TASK-DLV-08 (2026-12-10) and the second (2026-12-22: 1 CRITICAL, 3 WARNING, 2 SUGGESTION) found that the rule left open whether a repoint needs the person's yes, where a reference may be, and that five live criteria of done tickets say "the one" edit. The person chose no further yes with a stop (over asking each time), and the whole body with `fixes:` stopping (over keeping a criterion or a Note). The third review (2026-12-22: 0 CRITICAL, 4 WARNING, 4 SUGGESTION) led to three more choices, each the recommended one: "holds the replaced behavior" means all of it, else stop (over the facet the citing text relies on); the ticket keeps its seven criteria, with a Note, as one rule across seven texts (over splitting the guides into a second task); and small fixes were applied (AC1 restores the README's frontmatter example and field list from the first of the replaced criteria, AC5 and AC6 carry the crossing-out form, its timing, and the history purpose, two Notes, and one wording).
- Decided by: Ianick Noejovich (2026-12-22, in the decision rounds, choosing the recommended option each time).
- Recorded in: DLV-R75, DEF-R57, DEF-R58, TASK-DLV-08.
- Platform changes: none.

### 2026-12-21 — US-DEF-36 refine checks branches on the configured remote

- Delivered: `backlog_check.py --refine` (`template/scripts/backlog_check.py`) lists an `in-progress` story, task, or spike whose branch (its file name without `.md`, lowercased) is not on the configured remote (`remote` of `kitchen.yml`, CONF-R30; `origin` when unset) as ``in-progress, but branch `x` is not on <remote>`` and stops listing it once the branch is pushed there (DEF-R55, CONF-R34; AC1, AC2, AC4). When the configured remote exists but its branches cannot be listed, the warning that replaces the check is labeled with that remote and the other findings are still listed (AC3); a remote that does not exist, or a folder that is not a git repository, lists every `in-progress` ticket with no warning (AC5). US-DEF-16/AC6, the criterion this story replaces, is crossed out as `(removed 2026-12-21, replaced by US-DEF-36)`. The root copies `scripts/backlog_check.py` and `scripts/hosts.py` and `kitchen.lock` were refreshed with `init.py update --source . --yes` in a separate `chore:` commit.
- Built behavior the ticket left open, decided here: (1) the lister `origin_branches(root)` is renamed `remote_branches(root, cfg)` and builds `hosts.Host(root, cfg)` from the loaded configuration, since `Host(root)` alone reads `origin`; the parameter of `refine` is renamed the same way, and the line and the warning label read `cfg.remote`. (2) The warning keeps its text after the label (`branches not checked: <git's reason>`), which already names the remote through `git ls-remote --heads <remote> failed` (US-HOST-15); only the label changed from the fixed `origin`. (3) No script builds a `Host` with no configuration now, so the docstring of `Host.remote` in `template/scripts/hosts.py` says so (a comment change only; the `cfg=None` default stays, US-HOST-15/AC6 and its tests). (4) The script's self-test, which has no git, calls `refine(bl, set())` on a configuration with `remote: upstream` and an `in-progress` ticket and expects the line to name `upstream`. (5) The existing `--refine` test in `tests/test_backlog_check.py` was not changed: its project has no `remote` key, so its line (`is not on origin`) is the same. (6) The CHANGELOG entry of US-HOST-15, which said `--refine` still builds a host with no configuration and that US-DEF-36 moves the check, now says no script builds one; the new entry is under `### Changed`. (7) `docs/decision-log.md`'s older entry for US-HOST-15 that says the same is history and is not edited.
- Test changes: none after the freeze. `tests/test_def_refine_configured_remote.py` (14 tests, tagged `us_def_36_ac1` to `ac5`) is new. AC4 holds behavior the code already had (the default `origin`), so `gate red` needs a failing test: one AC4 test also flips the same repository to `remote: upstream` and expects the other branch placement, the pattern of "Unchanged-behavior criteria get a boundary test"; the other AC4 tests and the no-key AC3 and AC5 tests pass before the change and stay as regression guards. The tests review's two suggestions were taken (the warning is pinned by its label and remote name only, and AC4 is split in three tests).
- Left alone, owned by other stories: `deliver.py status`'s fetched-branch lines (`on origin` / `not on origin`) and the delivery gates (US-DLV-46); `playbooks/define.md`'s `--refine` sentence and `CONTRIBUTING.md` (TASK-DLV-09); the sentence of `guide/configuration.md` that says the scripts do not read `remote` yet (TASK-CONF-04, which this story unblocks).
- Gaps filed: none.
- Decided by: the ticket, DEF-R55, CONF-R34, and DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) fixed the behavior; the agent decided the items above.
- Recorded in: `template/scripts/backlog_check.py`, `template/scripts/hosts.py`, `tests/test_def_refine_configured_remote.py`, `CHANGELOG.md`, US-DEF-36, US-DEF-16.
- Platform changes: none.

### 2026-12-21 — US-GRD-20 the guard pushes only through the configured remote

- Delivered: the guard (`template/claude/hooks/guard.py`) lets `git push [-u|--set-upstream] <remote> <branch>` through, with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, and `--verbose` in any position, from the project root or a subfolder, where `<remote>` is the `remote` of `kitchen.yml` (CONF-R30; `origin` when unset), and denies every other remote (`origin` while `remote: upstream` too), a branch word with the prefixes `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/`, and every other shape the criteria list (GRD-R39, GRD-R46). Every push is denied while `remote.<remote>.push` or `remote.<remote>.mirror` is set, for the configured remote only (GRD-R42). The push denial and the help line of every denial name `<remote>` (AC2). US-GRD-03/AC1, AC2, and AC4 and US-GRD-02/AC4, the four criteria this story replaces, are crossed out as replaced by US-GRD-20; US-GRD-03/AC3 and AC5 stay live. The root copy `.claude/hooks/guard.py` and `kitchen.lock` were refreshed with `init.py update --source . --yes` in `chore:` commits.
- Built behavior the ticket left open, decided here: (1) the help line is built when a denial is made, by `help_line()` from the loaded configuration (`Kitchen.remote_name()`, reached through a module-level `KITCHEN` that `main()` sets), so every denial names the configured remote, including a denial of a call that names no push or merge (a git alias that pushes), which loads the project for it; when the project does not load the line names `origin`, because the guard cannot know the remote (the ticket's note); the old constant `PLAIN_HELP` is gone. (2) One `branch_pattern(remote)` (the former `fetch_branch_pattern`, with the old push pattern `BRANCH` removed) serves the push, fetch, and pull rules, matched with `fullmatch`: a push word that ends in a newline is now refused by the pattern, where `git rev-parse` refused it before; `origin/` stays a refused prefix when the remote has another name, because `origin/main` still reaches a remote-tracking branch. (3) The push-setting check reads `git config -z --get-regexp` for every `remote.*.push` and `remote.*.mirror` and compares git's key with `remote.<remote>.push` and `remote.<remote>.mirror` in Python, so no regular expression is built from the remote's name (a `.` or `-` is never special) and a value with a newline cannot pass for another key. (4) `k.require("this push")` runs before the shape of the push is judged, so a project that does not load is denied with the load error first, as US-GRD-21/AC3 says for every push. (5) The denial text: "Push one branch to `<remote>` by name: `git push [-u] <remote> <branch>` (not a bare push, HEAD, another remote, or several branches)."; the settings denial "remote.`<remote>`.push or remote.`<remote>`.mirror is set, so a push can land somewhere other than its branch. Remove the setting (a person approves git config changes)." (the same text as before when the remote is `origin`); and the denial of a branch that is not a local branch other than the default branch now ends with "Push a local branch as `git push [-u] <remote> <branch>`." (6) The guard's docstring (the push rule, the settings it reads), the `Kitchen` docstring, and `guide/agents.md` line 22 were updated here, although SPK-DLV-07 and US-GRD-22's Notes list the first and the last for US-GRD-22: this story changes the rule they state, and leaving them would state a false rule; US-GRD-22's Notes now say what is left for it. The force-push ask (it still says `origin`), the `glab mr create --push` and `--fill`, `gh repo sync`, and host-API-merge messages, and the comments at lines 128 and 1291 stay with US-GRD-22; `CONTRIBUTING.md` and the playbooks stay with TASK-DLV-09.
- Known limit, not filed as a gap: if the `git config` call that lists the push settings fails (an unreadable configuration), its output is empty and the push is not denied on the setting; it was the same before, and git itself reports such a configuration.
- Test changes: none after the freeze. `tests/test_guard_configured_remote_push.py` (17 tests) is new; one test is tagged `us_grd_03_ac5` (a forced push through the configured remote still asks, and a forced push of the default branch is still denied): US-GRD-20 has no criterion for the force ask, and the guard's push rule is rewritten around the remote, so it guards a live criterion of a done ticket (the tests review noted it as a warning and the plan lists it). The frozen `tests/test_guard.py` tests for `origin` still pass unchanged, because with no `remote` key the texts are the same.
- Gaps filed: none new. US-GRD-22 (draft) keeps the other guard messages and comments, with a note of what this delivery already updated; TASK-DLV-09 keeps the playbooks and the contributing guide.
- Decided by: the ticket and DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) fixed the behavior; the agent decided the items above.
- Recorded in: `template/claude/hooks/guard.py`, `tests/test_guard_configured_remote_push.py`, `guide/agents.md`, `CHANGELOG.md`, US-GRD-20, US-GRD-03, US-GRD-02, US-GRD-22.
- Platform changes: none.

### 2026-12-21 — SPK-DLV-07 every place the workflow text names origin

- Delivered: the spike's search (`grep -rniw origin` over the listed trees: 754 lines in 119 files) is recorded in SPK-DLV-07's Findings, with every hit in `template/`, `guide/`, `init.py`, and the root files as a file and line with its group and owner, the `tests/` and `backlog/` hits per file with a count and what they pin, and "none" for the skills, agents, CI templates, change-request templates, and `AGENTS.md.tmpl`. Of the 25 live criteria of done tickets that name `origin`, 10 are replaced by a story's `replaces:` (US-DEF-36, US-DLV-46, US-GRD-20, US-INST-30), 11 are kept (the installer's detection from `origin`, a statement that `host` is never read from the URL, fixtures that contrast `origin` with the configured remote, and the stated default), and 4 are uncovered (US-DLV-01 AC4, US-DLV-23 AC2, US-DLV-26 AC2, US-DLV-33 AC1). No requirement change is needed in `docs/`; CONF-R34's first sentence covers the playbooks' commands and the review's diff range, and a person may choose to name them in its list through `/define change`.
- Gaps filed, all `draft`, none decided: TASK-DLV-09 (the playbooks' commands and diff range, `define.md`'s `--refine` sentence, and `CONTRIBUTING.md`'s guard row; route `template/` plus `init.py update`; proposes `replaces:` for US-DLV-23 AC2, US-DLV-26 AC2, and US-DLV-33 AC1); US-GRD-22 (the guard's force-push ask, `glab mr create --push` and `--fill`, `gh repo sync`, and host-API-merge messages, its stale comments, and `guide/agents.md` line 22; route `template/claude/hooks/guard.py` plus `init.py update`, and `guide/` in place); TASK-CONF-04 (the three texts that call the setting unread: `kitchen_lib.py`, `hosts.py`, `guide/configuration.md`); DEC-DLV-06 (how to close US-DLV-01 AC4, whose behavior already follows the configured remote: a throwaway project with `remote: upstream` still offered a ticket pushed only to `origin` and held one pushed to `upstream`). EP-DLV's `## Open` line drops SPK-DLV-07 and adds DEC-DLV-06.
- Frozen tests that pin `origin` text: all belong to stories that already exist (`tests/test_guard.py` line 1002 to US-GRD-20, `tests/test_deliver.py` lines 851, 984, and 1040 to US-DLV-46, `tests/test_backlog_check.py` line 469 to US-DEF-36, `tests/test_init_host_switch.py` to US-INST-30); no frozen test pins the text the new follow-ups change.
- Built behavior the ticket left open, decided here: (1) US-CONF-19 AC1 (it states the default `origin`) is listed as kept, a reading beyond the three kept reasons the ticket lists, and the Findings say a person confirms it; (2) the Findings cite criteria as `<ID> AC<n>` with a space, so that a later delivery that crosses one out does not break this done spike (TASK-DLV-08 is not delivered; the spike's own Context still cites four criteria in the slash form, and TASK-DLV-09 waits for TASK-DLV-08 for that reason); (3) the drafts carry proposed criteria labeled as the agent's proposal, the way US-CONF-21 does, and proposed `replaces:` appears in notes only, for a person to confirm at refinement; (4) the guard's comments at `guard.py` lines 412, 466, and 1009 are listed as kept, because the guard keeps refusing an `origin/` prefix (GRD-R47).
- Test changes: none (a spike writes no test).
- Decided by: the ticket fixed what to search and record; the agent decided the items above. Nothing was chosen that a person must decide: the four follow-ups are drafts, and DEC-DLV-06 states its options with a proposal only.
- Recorded in: SPK-DLV-07 (Findings), TASK-DLV-09, US-GRD-22, TASK-CONF-04, DEC-DLV-06, `backlog/DLV-delivery/epic.md`.
- Platform changes: none.

### 2026-12-21 — US-GRD-21 the guard fetches and pulls only through the configured remote

- Delivered: in a call that names a push or a merge, the guard (`template/claude/hooks/guard.py`) lets `git fetch` and `git pull` run only as `git fetch|pull <remote> [<branch>...]`, with `<remote>` the `remote` of the loaded `kitchen.yml` (CONF-R30; `origin` when unset), `-q`, `--quiet`, `-p`, `--prune`, `--tags`, `--ff-only`, and `--no-rebase` in any position, and branch words checked by the new `fetch_branch_pattern(remote)` (GRD-R46, GRD-R47, CONF-R34); a bare fetch or pull, another remote, or a refused branch word is denied. Every push, merge, fetch, and pull is now denied with the load error while the project's scripts or `kitchen.yml` do not load, before any other rule can deny the call (GRD-R43, GRD-R44). US-GRD-02/AC3 and US-GRD-01/AC5, the two criteria this story replaces, are crossed out as replaced by US-GRD-21; US-GRD-02/AC4 and US-GRD-01's other criteria stay live. The root copy `.claude/hooks/guard.py` and `kitchen.lock` were refreshed with `init.py update --source .` in a separate `chore:` commit.
- Built behavior the ticket left open, decided here: (1) the load check moves to the start of the guard's path for a call that names a push or a merge, and a new `names_fetch` triggers it for a fetch or pull; it reads the lexed commands (after git's global options, through wrappers and assignments, in `$(…)`, backticks, `-c` scripts, `eval`, `xargs`, `find -exec`, groups, subshells, function bodies of both forms, after shell keywords, the dashed `git-fetch` and `git-pull`) and the text a shell or interpreter runs, also as an argument list (`["git", "fetch"]`), so `echo git fetch` and `git log --grep=fetch` stay data; GRD-R43 says "every fetch and pull", and the wrapper, keyword, and `function` shapes are read as fetches because the lexer reads a push there too. (2) A branch word is matched with `fullmatch`, so a word that ends in a newline (plain shell accepts a quoted newline) is refused; the push rule's `BRANCH` (`.match` with `$`) is untouched and is US-GRD-20's, where `git rev-parse` already refuses such a word. (3) Branch prefixes (`refs/`, `origin/`, `<remote>/`, …) are compared case-sensitively, as `BRANCH` compares them today; only the default branch is compared without case (GRD-R46). (4) The fetch and pull denial's help line names the configured remote (`git push [-u] <remote> <branch>`, AC2) for the bare, other-remote, and refused-branch denials only; the option denials (AC1) and every other denial keep `origin` in their help line, which US-GRD-20/AC2 owns for all denials. Until US-GRD-20 ships, with `remote: upstream` that help line names a push the guard still refuses (`guard_push` demands `origin`). (5) The load-failure message now says "Pushes, merges, fetches, and pulls are refused until they do." and names "this push or merge" or "this fetch or pull". (6) With no `remote` key, a bare `git fetch` or `git pull` in such a call and a branch word that ends in a newline are the only newly denied shapes; the changelog says so, with a migration note. (7) `guide/agents.md` lists the fetch and pull rule and the load failure.
- Known limit, not filed as a gap: a fetch started by another program (`su -c 'git fetch'`, `script -c`) is not found by the load check; US-GRD-02/AC6 does not list those places either, and `CONTRIBUTING.md` says the guard reads commands literally and is no sandbox. The `names_fetch` docstring says so.
- Test changes: the frozen file `tests/test_guard_configured_remote_fetch.py` did not change. After the freeze, `tests/test_guard_configured_remote_fetch_shapes.py` was added (two tests tagged US-GRD-21/AC3): the final review found a fetch in a `function f { … }` body and in an interpreter argument list that the load check did not find, which a push in the same places does not escape; the tests fail on the guard before the fix. The tests review's second warning (that `git fe$()tch` and the wrapper, keyword, and run-time shapes were readings the ticket does not state) was settled by dropping `git fe$()tch` from the "load error first" list and keeping the wrapper and keyword shapes under GRD-R43's "every fetch and pull".
- Gaps filed: none. The two remaining suggestions of the final review (give the option denial the configured help line; record the `su -c` limit) are settled above: the first stays with US-GRD-20/AC2, the second is the known limit.
- Decided by: the ticket and DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) fixed the behavior; the person chose the stricter fetch and pull rule on 2026-12-10 (decision log, "A broken kitchen.yml also denies fetch and pull"); the agent decided the items above.
- Recorded in: `template/claude/hooks/guard.py`, `tests/test_guard_configured_remote_fetch.py`, `tests/test_guard_configured_remote_fetch_shapes.py`, `guide/agents.md`, `CHANGELOG.md`, US-GRD-21, US-GRD-02, US-GRD-01.
- Platform changes: none.

### 2026-12-21 — US-HOST-15 the host adapters list the configured remote's branches

- Delivered: `Host.pushed_branches()` in `template/scripts/hosts.py` lists `git ls-remote --heads <remote>` for the configured remote (HOST-R28, HOST-R29, CONF-R34), so the open branches of the GitHub, GitLab, and manual adapters are their change request branches (none on manual) plus that remote's branches. With no remote of that name the set is empty (an `origin` does not stand in for a configured `upstream`), and a configured remote that cannot be listed raises a HostError. With no `remote` key nothing changes. US-HOST-02/AC1, AC2, AC4, AC5, and AC6 are crossed out as replaced by US-HOST-15; AC3 (the 50-page limit) stays live.
- Built behavior the ticket left open, decided here: the error text names the configured remote (`git ls-remote --heads <remote> failed: …`; HOST-R29 says only that a HostError is raised, and the ticket's note asks for error text that names `origin` to be updated), and the tests check only that it names the remote; the rule "the loaded configuration's `remote`, else `origin`" lives in one property, `Host.remote`, so the default for a host built with no configuration (AC6) and the setting share one place; the root copy `scripts/hosts.py` and `kitchen.lock` were refreshed with `init.py update --source .` in a separate `chore:` commit.
- Left as it was, by the ticket: `backlog_check.py --refine` builds `hosts.Host(root)` with no configuration, so its in-progress branch check still reads `origin` until US-DEF-36 (blocked by this ticket) moves it; the gates and `status`'s fetched-branch lines (US-DLV-46) and the guard's push, fetch, and pull rules (US-GRD-20, US-GRD-21) still name `origin`; `guide/hosts.md` line 42 belongs to US-DLV-46. The changelog entry says so.
- Test changes: none after the freeze; one boundary test (a page of 99 entries) was added before it, after the tests review.
- Gaps filed: none. HOST-R05 stays `(observed in code)`, held for SPK-HOST-01.
- Decided by: the ticket and DEC-CONF-04 (option (b), Ianick Noejovich, 2026-12-04) fixed the behavior; the agent decided the items above.
- Recorded in: `template/scripts/hosts.py`, `tests/test_host_configured_remote.py`, `guide/hosts.md`, `CHANGELOG.md`, US-HOST-02.
- Platform changes: none.

### 2026-12-15 — Refine US-INST-31 and SPK-INST-01, and how the spike investigates

- Decision: SPK-INST-01 investigates with the hosts' official documentation plus read-only calls (GET only) on this repository for GitHub; GitLab is documentation only, and what cannot be verified is recorded as "not verified". The fresh-context ticket review of both tickets (US-INST-31: 2 CRITICAL, 4 WARNING, 2 SUGGESTION; SPK-INST-01: 1 CRITICAL, 3 WARNING, 2 SUGGESTION) led to these edits, approved by the person: US-INST-31 AC2, AC3, and AC4 reworded (both rules missing named; an unreadable or error answer is a `SKIP`, with no `WARN` from this check; the manual host prints a `SKIP` line), AC5 crossed out and split into AC6 and AC7, two open questions added; INST-R45 reworded in place to match (the cannot-tell list is now open-ended and the manual host reports `SKIP`; the person approved these as wording fixes); SPK-INST-01's "Done when" asks for the combined read across rule kinds, the four response cases, how a check under another name or a pipeline-wide setting reads, and how `gh` and `glab` choose the repository.
- Second round: the re-review of both edited tickets found no CRITICAL and five WARNINGs, settled by the person (2026-12-15) as proposed: the spike files a DEC when the repository `gh` or `glab` choose can differ from the configured `remote`, maps the two rules to host fields and reports whether a bypass is visible, must tell "no access" from "unprotected" or file a DEC, and may make one unauthenticated GET on this public repository (`--method GET`, no field flags); US-INST-31 AC6 and AC7 keep only what is new and cite US-INST-17/AC1 and AC2, and gains an open question on whether a bypassable rule counts as "required" (to be decided with the spike's findings, as a DEC), plus the plan-without-protection case and the no-git-remote constraint (INST-R42, CONF-R34) in its open questions.
- Third round: the third review found no CRITICAL and three WARNINGs on each ticket (one shared), settled by the person (2026-12-15) as proposed, with one choice of the person's: when `kitchen.yml`'s `host` is missing or invalid, the protection check prints a `SKIP` line (the agent had recommended no line, since `doctor` already fails that host); AC4 and INST-R45 say so. The host the criteria mean is `kitchen.yml`'s `host`; each criterion says the check prints exactly one line; AC7 names what counts as a read (`gh api` or `glab api` with GET and no field or input flag, or a CLI subcommand that only reads); the spike runs no `gh api graphql` call, makes its one unauthenticated call with `curl` for the "not signed in" case only (the signed-in non-admin case stays "not verified"), may use a branch without rules for "unprotected and readable", asks for a table with ruleset enforcement state and GitLab access levels, lists what could not be read, and files two draft DECs whatever the reads show: whether a rule that can be bypassed counts as "required", and what a plan without protection reports. The edits to AC2, AC3, and AC4 (and to INST-R45) were judged wording fixes, not changes of meaning, because both tickets are drafts with no tagged tests and nothing else cites those criteria; AC4 now also covers a missing or invalid `host`.
- Fourth round: the fourth review found no CRITICAL, three WARNINGs on US-INST-31 and six on SPK-INST-01. The person (2026-12-16) chose to apply all nine fixes and four suggestions and then review once more. Two were the agent's own mistakes in the spike: it cited US-INST-20/AC4 for a `SKIP` (that criterion is a `WARN`; the `SKIP` is US-INST-31/AC3) and it called a bypass "certain to be visible" (now "visible in at least one read"). The spike also gets a redaction rule (no tokens, `auth status` output, or numeric ids), a source mark on every Findings cell, an unconditional draft DEC on which repository `doctor` reads, and an exact list of allowed `gh` calls (`gh api --method GET`, `gh repo view`, `gh auth status`; read-only means no state change, not the HTTP verb). US-INST-31 AC4 names a missing, empty, or unknown `host` (an unreadable `kitchen.yml` is out of scope, since INST-R44 already fails it), AC7 means this check's calls and leaves `auth status` to US-INST-20/AC4, AC3's timeout bound is chosen at delivery and logged, AC2 names the rules "change request" and "`check`", and a note says the story is refined again when the spike delivers. Both tickets stay `draft` with owner `TBD` and no `refined` date.
- Fifth round: the fifth review found no CRITICAL, three WARNINGs on US-INST-31 and two on SPK-INST-01. The person (2026-12-16) chose to apply the fixes and open the change request, and chose a `SKIP` line when `kitchen.yml` cannot be read (the same as a missing or invalid `host`): AC4 and INST-R45 say so, the latter reworded in place again. US-INST-31 gets an open question on an answer built from several reads of which only some succeed (candidate, not decided: `WARN` only when every read needed succeeded, otherwise `SKIP`) and a corrected citation (CONF-R34, not INST-R42, bars reading a git remote for the repository). SPK-INST-01 adds a GitLab row for group-level protected branches (DEC-GRD-08), names the one `curl` endpoint (`rules/branches/main`) and records its result under the case it shows, allows "not applicable" as a fourth mark, writes ruleset addresses with `{id}`, and names the GitHub rows as reads. Not taken: a time box or a split by host for the spike, reuse of the `auth status` result, a per-call timeout bound, and a note on superseding INST-R45 (the rewording was approved as a wording fix). Both tickets stay `draft` with owner `TBD` and no `refined` date; the story is refined again when the spike delivers.
- Why: the review found AC3 could be read as contradicting US-INST-20/AC4 (a missing CLI already warns), AC4 had two readings, and the spike's method was never decided by a person. Documentation alone rarely says what a read returns without access, which is the question the spike exists for.
- Gap, not closed: a non-admin account's response and a plan without protection stay "not verified" under this method; the GitLab read stays documentation only until SPK-HOST-01's kind of access exists. Both tickets stay `draft` with owner `TBD`; neither is `ready` or `refined` until the person names owners and a second review passes.
- Decided by: Ianick Noejovich (chose documentation plus read-only calls and approved the edits as shown, 2026-12-15; settled the later review rounds on 2026-12-15 and 2026-12-16, as each round above says).
- Recorded in: US-INST-31, SPK-INST-01, INST-R45.
- Platform changes: none.

### 2026-12-14 — doctor checks the default branch's protection

- Decision: `doctor` gets a check (INST-R45): for host `github` or `gitlab` it reads the default branch's rules and reports `PASS` when a change request and the `check` job are both required, `WARN` when either is missing, and `SKIP` when it cannot tell; never `FAIL`.
- Why: `CONTRIBUTING.md` and `guide/hosts.md` advise protecting the default branch, the only rule that holds against a merge made outside the workflow, but nothing checked it (US-HOST-12 notes). `FAIL` is out because protection depends on host and plan, and a signed-out CLI is already only a warning.
- Gap, filed: what each host's read returns, and the access it needs, is not verified: SPK-INST-01 (draft); US-INST-31 (draft) waits on it.
- Decided by: Ianick Noejovich (chose PASS/WARN/SKIP, change request plus `check`, requirement plus story plus spike, 2026-12-14).
- Recorded in: INST-R45, US-INST-31, SPK-INST-01.
- Platform changes: none.

### 2026-12-14 — Protect main on GitHub and require the check job

- Decision: `main` is protected by the repository ruleset `Protect main` (id 29511918): a pull request is required (0 approvals), the `check` job must pass, and deletion and force pushes are blocked. Repository admins can bypass it. Branches need not be up to date.
- Why: `CONTRIBUTING.md` says the host's branch protection is what holds when the guard cannot see a command, and this repository had none (the API returned "Branch not protected" and no rulesets). Approvals are not required because the reviewer is the fresh-context agent plus the gates and a sole maintainer cannot approve their own pull requests; the admin bypass keeps a broken `check` job from locking the repository.
- Applied by: Ianick Noejovich in the GitHub settings; read back through the API on 2026-12-14. Agents cannot write it (GRD-R35).
- Not tested: a blocked push or merge, because the bypass lets an admin's push through.
- Gap, filed: nothing checks protection in an installed project: SPK-INST-01, US-INST-31 (both draft).
- Recorded in: the ruleset is a host setting, not in the repository.
- Platform changes: ruleset `Protect main` on `iakanoe/TestKitchen`.

### 2026-12-14 — US-CONF-20 the default-branch lookup reads the configured remote

- Delivered: `kitchen_lib.default_branch(root)` looks up the default branch on the `remote` of `kitchen.yml` (CONF-R33, CONF-R34): the branch `<remote>/HEAD` points to, else `main`, else `master` (as a remote-tracking branch of that remote or a local branch), else `main`. Refs of any other remote are ignored. With no `remote` key nothing changes. US-CONF-06/AC1 to AC4 are crossed out as replaced by US-CONF-20.
- Built behavior the ticket left open, decided here: the lookup reads the remote itself (its signature is unchanged, so `deliver.py` and the guard get the setting without edits; a plan review dropped a proposed `remote` argument as beyond the criteria); with no `kitchen.yml` it uses `origin` (the ticket's note); with an invalid `kitchen.yml` it raises `ConfigError` instead of guessing `origin` (fail closed: a wrong remote could point the gates at the wrong branch); the gates that judge a revision read the checkout's `remote` here, not the revision's, which US-DLV-46 owns.
- Gap, filed: US-CONF-21 (draft, proposed criteria, one open question) because no criterion says what the lookup does with a missing or invalid `kitchen.yml`; the invalid case is covered only by the loader's self-test.
- Not changed, on purpose: fetches, pushes, `refs/remotes/origin/<default>` in `deliver.py`, and the guard's rules still name `origin` until US-HOST-15, US-GRD-20, US-GRD-21, and US-DLV-46 ship; the changelog and the guide say so.
- Test changes: none after the freeze. New file `tests/test_conf_default_branch_remote.py` (16 tests, tagged `us_conf_20_ac1` to `ac6`; AC1 to AC4 each run with `remote` unset and with `remote: upstream`).
- Platform changes: none.

### 2026-12-14 — US-DEF-37 the readiness check accepts a fully replaced done story

- Delivered: `backlog_check.py` no longer reports "needs at least one live acceptance criterion" for a `done` story or task that has criteria and whose every criterion is crossed out as `(removed YYYY-MM-DD, replaced by <ticket ID>)` (DEF-R56). A `ready` or `in-progress` ticket, a `done` one with no criterion, and any criterion removed for another reason or in another form of the placeholder are still errors. US-DEF-06/AC2 is crossed out as replaced by US-DEF-37. This unblocks US-CONF-20, which crosses out all of US-CONF-06.
- Built behavior the ticket left open, decided here: the ID after `replaced by` is whatever `kitchen_lib.TICKET_ID` accepts (so an epic ID is accepted too; an epic holds no criteria, but excluding it was a rule no criterion states, and US-DEF-38 is where the named ticket gets checked); the placeholder is matched literally, with one space after the comma and after `replaced by`, so a looser spelling fails closed (an error, not a pass); the field `Ticket.removed` keeps the text of each crossed-out criterion.
- Test changes: none after the freeze. New file `tests/test_def_replaced_story_readiness.py` (16 tests, tagged `us_def_37_ac1` to `ac3`). Every AC2 and AC3 test is a pair (the denied ticket is an error, and its all-replaced `done` twin passes) because those errors already held before this change and `gate red` needs a failing test; the twin half is the one that fails without the exception.
- Gap, filed: US-DEF-38 (draft) for checking from a placeholder that the named ticket exists, is done, and lists the criterion.
- Platform changes: none.

### 2026-12-14 — A fully replaced done story passes the readiness check

- Decision: DEF-R09 is replaced by DEF-R56, which adds one exception to "a story or task has at least one live criterion": a `done` story or task whose criteria are all crossed out as `(removed YYYY-MM-DD, replaced by <ID>)` is not an error. A new story, US-DEF-37, carries the rule and replaces US-DEF-06/AC2. US-CONF-20 (`blocked_by` now includes US-DEF-37) waits for it, and its change request stays a draft until US-DEF-37 is delivered.
- Why: delivering US-CONF-20 must cross out all four criteria of the done story US-CONF-06 (`backlog/README.md`), and the check then rejected US-CONF-06 as a done story with no live criterion. The two rules cannot both hold without an exception, and the exception is a change to a requirement and to a done criterion, so it is its own story with its own criteria, tests, and reviews, not a change inside US-CONF-20.
- Criteria: the reviewer's first round found the proposed four criteria overlapped and left the empty and mixed cases open, so the person approved three (2026-12-14): `done` with every criterion replaced passes; `done` with none, or any other form, fails; `ready` and `in-progress` always fail.
- Gap: a `replaced by <ID>` placeholder is matched by its text only; nothing checks from the placeholder that the ticket it names exists, is done, and lists the criterion (US-DEF-33 checks only from the replacing ticket's side). Filed as the draft story US-DEF-38 (no requirement yet; the person settles its criteria) and named in US-DEF-37's Notes.
- Options considered (the person chose the first): file a story first; relax the check inside US-CONF-20 (rejected: a framework rule changes in a ticket scoped to one file, with no criteria or review of its own); mark US-CONF-06 `deferred` (rejected: a done ticket is never rewritten and `deferred` means postponed).
- Decided by: Ianick Noejovich (chose "file a task first" and said yes to the proposed requirement, story, and block, 2026-12-14).
- Recorded in: DEF-R56, US-DEF-37, US-DEF-38, US-CONF-20.

### 2026-12-11 — US-CONF-19 the loader reads and validates the remote setting

- Delivered: `kitchen.yml` takes an optional `remote` key (CONF-R30). The loader (`template/scripts/kitchen_lib.py`) holds it in `Config.remote` (default `origin`), accepts it as a known key after `host` (CONF-R31), and prints it in `--config` as `remote: 'origin'` (CONF-R23). Nothing reads the setting yet; the stories that cite CONF-R34 do.
- Confirmed by the person before delivery: the rule itself (DEC-CONF-04 option (b), 2026-12-04), ASCII letters only and the error showing the value as parsed (2026-12-10 and the refinement of 2026-12-11).
- Built behavior the ticket left open, decided here: the pattern is a module constant `REMOTE_PATTERN`, written as ASCII classes (not `\w`) and used with `fullmatch`, next to `HOSTS` and `AUTONOMY`; the default is a constant `DEFAULT_REMOTE`; a bad `remote` is one error line, like the sibling settings, and loading continues so the other problems are reported at once; a hand-built `Config` defaults `remote` to `origin`.
- New user-visible text: ``kitchen.yml: `remote` must be a git remote name (ASCII letters, digits, `.`, `_`, `-`; not starting with `-` or `.`), got <repr>``.
- Test changes: none after the freeze. New file `tests/test_conf_remote_setting.py` (16 tests, tagged `us_conf_19_ac1` to `ac4`). Two tests pin the position of `remote` right after `host` (in `--config` and in `KNOWN_KEYS`); no criterion names an order, and the position follows CONF-R31's listing.
- Filed: nothing new; the remaining work is in US-CONF-20, US-GRD-20, US-GRD-21, US-HOST-15, US-DLV-46, US-DEF-36, and US-INST-30 (the installer's own copy of the known keys).
- Platform changes: none.

### 2026-12-11 — Four requirement edits from the remote-story refinement

- Decision: four requirement lines are replaced, each by a new line with the old one marked superseded: GRD-R41 by GRD-R46 (the push options `--quiet` and `--verbose` the guard already accepts), GRD-R45 by GRD-R47 (the shape of a branch word after the remote in a fetch or pull, and that it need not exist), INST-R23 by INST-R44 (`doctor` also fails on an invalid `remote`), and CONF-R32 by CONF-R34 (without "`doctor`'s remote check", which INST-R42 contradicted).
- Why: the ticket reviews found each gap: a criterion that held a rule its cited requirement lacked, or a requirement that contradicted another.
- Decided by: Ianick Noejovich (yes at the refinement checkpoint, 2026-12-11).
- Recorded in: GRD-R46, GRD-R47, INST-R44, CONF-R34, and the seven stories that cite them.

### 2026-12-11 — Split the guard story

- Decision: US-GRD-20 keeps the push rules (four criteria) and a new draft, US-GRD-21, holds the fetch and pull rules and the broken-`kitchen.yml` rule (three criteria). US-GRD-21 also replaces US-GRD-02's third criterion (programs, git subcommands and options, and a fetch or pull from another source or with another option) and restates its non-remote parts, so the clause "another source" no longer lives in two stories.
- Why: the fourth ticket review of US-GRD-20 found the same rule in US-GRD-20/AC4 and in the done criterion US-GRD-02/AC3, which `backlog/README.md` forbids (each criterion lives in exactly one story); replacing it and splitting keeps each story under the size limit.
- Decided by: Ianick Noejovich (chose replace-and-split over keeping one story, or accepting the overlap).
- Recorded in: US-GRD-20, US-GRD-21.

### 2026-12-10 — A delivery may repoint a reference to a replaced criterion

- Decision: when a delivered ticket crosses out a criterion it replaces, the same change request may repoint a reference to that criterion in a `done` ticket (a criterion or a Note that cites `<ID>/AC<n>`) to the live criterion that replaces it, with no other change to the ticket's text. This is a second allowed edit to a `done` ticket, next to crossing out (DLV-R51, DEF-R54).
- Why: the third ticket review of US-INST-30 found that `backlog_check.py` refuses a body that cites a crossed-out criterion, and that US-INST-25 (cites US-INST-20/AC1) and US-HOST-13 (cites US-DLV-20/AC2) are done tickets that could not be edited, so the replacing stories could not go green.
- Decided by: Ianick Noejovich (chose repointing over keeping the old criteria live, or a decision of its own).
- Also, from the same refinement: the criteria the seven stories replace differ from the 2026-12-04 list. US-GRD-02/AC3 is not replaced (it names no remote); US-HOST-02/AC2 and US-DLV-20/AC2 are replaced; US-CONF-18/AC2 and AC4 and US-DLV-33/AC1 are left to SPK-DLV-07.
- Recorded in: TASK-DLV-08 (draft; the requirement change in DLV-R51 and DEF-R54 awaits the person's yes), US-INST-30, US-DLV-46.

### 2026-12-10 — A broken kitchen.yml also denies fetch and pull

- Decision: when the guard cannot load `kitchen.yml` or the project's scripts, or `remote` is invalid, it denies every push, merge, fetch, and pull with the load error, whether or not the call names a push or a merge; other commands and edits outside protected paths go on (GRD-R43 supersedes GRD-R03; GRD-R44 supersedes GRD-R38). In a call that names a push or a merge, `git fetch` and `git pull` run only as `git fetch|pull <remote> [<branch>...]` with the configured remote first; a bare form, another source, or a non-branch word is denied (GRD-R45 supersedes GRD-R40). US-GRD-20 is changed to match: it replaces US-GRD-01/AC5 and no longer replaces US-GRD-02/AC3.
- Why: the ticket review of US-GRD-20 found that a bare `git pull` takes its source from the branch's upstream, which can be another remote, and that a standalone fetch or pull was never checked against a broken configuration. The person chose the stricter of the two options over keeping today's behavior (recommended), accepting a new guard rule beyond what DEC-CONF-04 listed and a second supersession of lines merged on 2026-12-04.
- Decided by: Ianick Noejovich.
- Also, confirmed at the second ticket review (2026-12-10): the words after the remote in `git fetch|pull <remote> <word>` follow a push's branch shape rules (no `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix; existence not required), so both the `origin/` and the `<remote>/` prefix are refused. The person chose this over also requiring the branch to exist. The ban on a broken `kitchen.yml` covers a git command whose subcommand, after git's global options, is `fetch` or `pull`, found as the guard finds a push or merge (inside `sh -c`, subshells, chains); harmless text such as `echo git fetch` is not affected. The person chose this over any call containing the word.
- Recorded in: GRD-R43, GRD-R44, GRD-R45, US-GRD-21, US-GRD-01/AC5 (to be crossed out when US-GRD-21 is delivered).

### 2026-12-10 — Doctor reads the host only from kitchen.yml

- Decision: `doctor` takes the host only from `kitchen.yml`'s `host` and never reads a git remote to choose it; the fallback to detection when `host` is missing is dropped (INST-R42 supersedes INST-R40; INST-R43 supersedes INST-R41). A missing `host` is already a failed configuration check (INST-R23, CONF-R29). `doctor` accepts a valid `remote` key and fails an invalid one. The installer's detection from `origin` at install is unchanged (INST-R38). US-INST-30 is rewritten to three criteria and renamed "Doctor reads the host only from kitchen.yml and accepts remote".
- Why: found at the ticket review of US-INST-30: with `host` required, the remote was read only for a `kitchen.yml` that already fails, so a test for "reads only the configured remote" could not fail first. The person chose to drop the fallback over keeping it on the configured remote (recommended).
- Decided by: Ianick Noejovich.
- The warning changes with it: US-INST-30/AC1 requires `kitchen.yml says host <x>, but the CI files installed are for <y>` (today it says "kitchen.yml or the origin remote says host …"). The person chose the reword over moving the unchanged clause to an adopted story.
- Also: SPK-DLV-07's follow-ups are filed as draft tickets in the same change request as the spike, not only described in its Findings (the person's choice).
- Also: CONF-R30 says ASCII letters (`a` to `z`, `A` to `Z`) (the person chose it over any Unicode letter, since the name enters the guard's rules); SPK-DLV-07 is filed for the playbooks, guide, and criteria that still name `origin`; US-HOST-15, US-DLV-46, US-DEF-36, US-CONF-19, US-CONF-20 got the fixes their reviews asked for.
- Recorded in: INST-R42, INST-R43, CONF-R30, US-INST-30, US-CONF-19, SPK-DLV-07.

### 2026-12-04 — The git remote name is a kitchen.yml setting

- Superseded in part by: "A broken kitchen.yml also denies fetch and pull" (the guard's load-failure and fetch/pull rules, GRD-R38 and GRD-R40) and "Doctor reads the host only from kitchen.yml" (`doctor` no longer reads a remote, INST-R40 and INST-R41).
- Decision: `kitchen.yml` gets an optional `remote` key naming the git remote the workflow uses, default `origin` (CONF-R30). The loader, the default-branch lookup, the pushed-branch listing, the delivery gates, `status`, `--refine`, `doctor`, and the guard's push, fetch, and pull rules use the configured remote (CONF-R32). The guard fails closed when `kitchen.yml` cannot be read or `remote` is invalid (GRD-R38). The installer keeps detecting the host from `origin` at install (INST-R38 unchanged; `--host` covers another remote name). Closes DEC-CONF-04.
- Why: any remote name works, and the default leaves every existing project unchanged. The person chose option (b) over the recommended (a), keep `origin` fixed, whose workaround was `git remote rename <name> origin`; the cost accepted is the change across the guard, the scripts, and the adapters.
- Decided by: Ianick Noejovich, who chose (b), approved the requirement text, and chose to keep `origin` in the installer.
- Recorded in: CONF-R30 to R33 (CONF-R31 supersedes CONF-R04, CONF-R33 supersedes CONF-R10; CONF-R06 and R07 got a pointer sentence, no change of meaning), GRD-R38 to R42 (GRD-R40, R41, R42 supersede GRD-R05, R06, R07), HOST-R28 and R29 (supersede HOST-R02 and R03), DEF-R55 (supersedes DEF-R22), DLV-R72 to R74 (supersede DLV-R21, R23, R26; the new lines carry no `(observed in code)` marker, as this decision confirms the behavior), INST-R40 and R41 (supersede INST-R25 and R31), DEC-CONF-04's Outcome, EP-CONF's `## Open`.
- Stories: seven drafts, written after the person's yes at a second checkpoint: US-CONF-19 (the setting), US-CONF-20 (default branch), US-GRD-20 (guard), US-HOST-15 (pushed branches), US-DLV-46 (gates and `status`), US-DEF-36 (`--refine`), and US-INST-30 (`doctor`). All but US-CONF-19 are blocked by it. Each lists under `replaces:` the done criteria that name `origin` as the fixed remote: US-CONF-06/AC1 to AC4, US-GRD-03/AC1, AC2, AC4, US-GRD-02/AC3, AC4, US-HOST-02/AC1, AC4, AC5, AC6, US-DLV-15/AC3, US-DLV-17/AC2, AC6, US-DLV-20/AC3, US-DEF-16/AC6, and US-INST-20/AC1; they are crossed out when each story is delivered. Left live because they name no remote: US-CONF-01/AC5 ("the known set"), US-INST-25/AC4, and the other criteria of those tickets.
- Not done: no code or test changes yet, and the stories are `draft` (no `refined:` date, not `ready`). Until they are delivered the code still uses `origin` only.

### 2026-12-04 — Take the host only from kitchen.yml (US-CONF-18)

- Decision: the configuration loader (`kitchen_lib.py`) requires `host` and never reads the `origin` remote. A `kitchen.yml` with no `host` key, or `host:` left without a value (YAML null), fails with `` kitchen.yml: `host` is required: one of github, gitlab, manual ``, worded like the existing `` `tests` is required `` and `` `host` must be one of … `` lines. `host: ""` and other values keep US-CONF-05/AC2's "must be one of" error. The loaded configuration has no `host_detected`, and `detect_host` is removed from `kitchen_lib.py`; `kitchen_lib.py --config` no longer prints the `host_detected` line.
- Why: DEC-CONF-03 option (d) (decided 2026-12-03, recorded in CONF-R29): nothing is guessed from the URL, so a missing host is an error and never a silent, possibly wrong, host. The installer writes `host:` on every install (US-INST-29), which is what lets the loader require it.
- Decided by: Ianick Noejovich for the behavior (DEC-CONF-03). The error text, the new comment on the repository's own `host:` line (`# required: github | gitlab | manual; given with --host`, the value stays `github`; approved before the delivery), and keeping `parse_config`'s `root` argument (unused now, so no caller breaks) are the delivery's choices under the criteria, which leave them open.
- Also: US-CONF-05's AC1, AC3, AC4, and AC5 are crossed out as replaced by US-CONF-18 (the one edit a done ticket allows); AC2 stays live. The `epic.md` description says "the required host" where it said "host detection" (a wording fix). `guide/configuration.md`, `guide/hosts.md`, and `CHANGELOG.md` (a Changed entry and a migration note: a `kitchen.yml` with no `host` no longer loads) are updated. The root copies `scripts/kitchen_lib.py`, `scripts/hosts.py`, and `kitchen.lock` are refreshed through `init.py update` in a separate `chore:` commit.
- Comments only, found at the diff review: the docstring of the installer's `detect_host` in `init.py` no longer says it applies "the same rule as scripts/kitchen_lib.py" (the library has no such rule now), and `Config.host`'s `"manual"` default has a comment saying the loader never uses it.
- Left as they are: `docs/spec-v0.1.md` (the approved v0.1 spec still shows `host_detected` and `detect_host`), the Note in US-HOST-01 (it says the host comes from `kitchen.yml` or the origin URL), the Note in US-INST-06 (it says detection follows the same rule as `scripts/kitchen_lib.py`; the installer's rule is unchanged, only the library no longer has it), and the done tickets' own text beyond US-CONF-05's crossed-out criteria. The README rule on done-ticket edits allows only crossing out a replaced criterion. The installer's own `detect_host` and `doctor`'s fallback to detection when `host` is absent (INST-R20) are unchanged.
- Test notes: the tests for AC2 and AC4 are in `tests/test_conf_host_only_from_kitchen_yml.py`. One untagged boundary test covers `host: ""` and `host: bitbucket`, which US-CONF-05/AC2 already covers. `tests/test_kitchen_lib.py`, `tests/test_conf_rooted_globs.py`, and `tests/test_backlog_check.py` gained `host: manual` in their configurations, and `test_detect_host_from_origin` was removed with `detect_host`.
- Recorded in: US-CONF-18, US-CONF-05, CONF-R29, `template/scripts/kitchen_lib.py`, `template/scripts/hosts.py`, `guide/configuration.md`, `guide/hosts.md`, `CHANGELOG.md`.

### 2026-12-04 — Merge US-CONF-18's AC1 and AC3 into AC4

- Decision: in US-CONF-18, AC1 (a given `host` is used, whatever `origin` is) and AC3 (the configuration holds no setting that says the host was detected) become removed placeholders, merged into a new AC4 that says both. AC2 is unchanged. CONF-R20 loses "host detection" from the users of the shared git helper, because the loader no longer detects the host (CONF-R29); its other text is unchanged.
- Why: found at the plan review of US-CONF-18's delivery. The loader already used a given `host` whatever `origin` is, so AC1 had no test that could fail first, and `deliver.py gate red` refuses a criterion whose tests all pass. Merged, the criterion has a part that fails before the change (the detection setting) and keeps the explicit statement. Options considered: keep AC1 with a structural test (a name-based test of the code's shape), or remove AC1 as already true.
- Decided by: Ianick Noejovich, who chose the merge and approved the CONF-R20 wording.
- Also: the two Notes of the done ticket US-INST-29 that point at `US-CONF-18/AC1` (the loader's criterion) now point at `US-CONF-18/AC4`, because `backlog_check.py` refuses a reference to a criterion that is no longer live. Only those two pointers changed; no criterion of the done ticket was touched.
- Recorded in: US-CONF-18 (AC1, AC3, AC4, Notes), CONF-R20, US-INST-29 (two Notes). The ticket is reviewed again (`refined: 2026-12-04` stays, the review is the same day).

### 2026-12-04 — Write the host into kitchen.yml on every install (US-INST-29)

- Decision: the installer writes an uncommented `host: <host>` line into the `kitchen.yml` it writes (the `kitchen.yml.kitchen-new` copy when a `kitchen.yml` exists), with a comment on the same line: `given with --host`, or `detected from the origin remote (<the plan's reason>)`. `init.py doctor` fails the configuration check of a `kitchen.yml` with no `host` key. US-INST-06/AC2 (a commented `# host:` line) is crossed out as replaced by US-INST-29.
- Left open by the criteria and decided here: the comment says `required:` where it said `optional:`, because the host is required (CONF-R29); the `doctor` message is `host is required; it must be one of github, gitlab, manual`; the `--host` help text now says the host is written to `kitchen.yml`. A `host:` left without a value keeps the older `host must be one of github, gitlab, manual` message (INST-R23).
- New user-visible texts: the two comments above (`# required: github | gitlab | manual; given with --host` and `# required: github | gitlab | manual; detected from the origin remote (<reason>)`), the `doctor` message, and the `--host` help text; `guide/install.md`, `AGENT-INSTALL.md`, and `CHANGELOG.md` (a Changed entry and a migration note: a project installed before this change has no `host` key, so `doctor` fails until `host:` is added) say so.
- Test changes: the default-install test and `test_host_is_detected_from_origin` in `tests/test_init.py` now expect `host`; the US-INST-25/AC4 remote test in `tests/test_init_host_switch.py` deletes the `host:` line first and the `set_host` docstring is corrected. The Notes of US-INST-29 allowed them: they asserted the commented line.
- Not edited, left for US-CONF-18 (its Notes list them): `docs/spec-v0.1.md` (the approved spec shows the commented `# host:` line and `host_detected`), `guide/configuration.md` and `guide/hosts.md` (they say `host` is optional and detected when absent, which stays true of the loader until US-CONF-18), and the loader files. `doctor`'s host-and-CI check still falls back to detection (INST-R20).
- Why: INST-R38 and INST-R39 (decided 2026-12-03, "The installer always writes host:" and "Doctor fails on a missing host"), so a default install gives a `kitchen.yml` that US-CONF-18's loader will accept.
- Decided by: Ianick Noejovich for the same-line comment and the criteria (see "Refine US-INST-29 and US-CONF-18"); the wording above by the delivery, logged here.
- Recorded in: US-INST-29, US-INST-06 (AC2 crossed out), INST-R38, INST-R39.

### 2026-12-04 — Refine US-INST-29 and US-CONF-18

- Decision: the two draft tickets passed refinement (`refined: 2026-12-04`), with these changes. US-INST-29: AC1 names the file the install writes (the `kitchen.yml.kitchen-new` copy when a `kitchen.yml` exists) and says the comment is on the same line as `host:` with `detected from the origin remote` and the plan's reason; AC2 is removed (it could not fail before the change) and replaced by AC5 (after an install, changing `origin` leaves `--config` printing `host: '<host>'` with the installed host), which cites CONF-R29; AC4 is new (with `--host`, the same-line comment contains `given with --host`). AC1 was reworded in place because the ticket is a draft with no tests yet. Notes were added to both tickets: the empty `host: ""` reading, the meaning of "setting", the files and tests that still describe or assume detection, detection edge cases, and how `doctor` treats a missing and an empty `host`. Both tickets are set to `ready`, owned by Ianick Noejovich.
- Why: the ticket reviews found AC2 could not fail first and went beyond INST-R38 and INST-R39 (CRITICAL), and that the `--host` comment and the comment's place and wording were unstated. The person chose to rewrite AC2 instead of dropping it, to add AC4, to keep the comment on the same line, to treat `host: ""` as a wrong value under US-CONF-05/AC2, and to add the Notes.
- Decided by: Ianick Noejovich.
- Recorded in: US-INST-29 (AC1, AC2, AC4, AC5, Notes), US-CONF-18 (Notes); INST-R38 and CONF-R29 are unchanged.

### 2026-12-04 — DEF-R34 to R38 confirmed

- Decision: DEF-R34, R35, R36, R37, and R38 are confirmed as written, and their `(observed in code)` markers are removed. Their text is unchanged. With this entry no DEF requirement is marked `(observed in code)`: DEF-R01 to R06, R07 to R12, R13 to R16, R19 to R23, R24 to R28, R29 to R33, and R34 to R38 were confirmed on 2026-12-04, in the entries of those names.
- Why: they state the `sweep`, `refine`, `adopt`, `slice`, `bug`, `hotfix`, and `ask` modes, and each matches the "Modes" section of `playbooks/define.md` as it stands. They describe playbook wording, so confirming says that wording is the intended behavior; no test can prove it. DEF-R35's "walk the person through confirming each observed requirement" step is the one this sweep followed.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R34, DEF-R35, DEF-R36, DEF-R37, DEF-R38.

### 2026-12-04 — DEF-R29 to R33 confirmed

- Decision: DEF-R29, R30, R31, R32, and R33 are confirmed as written, and their `(observed in code)` markers are removed. Their text is unchanged.
- Why: they state the decision format, the checkpoint rules, the order in which a decision is applied, the layers and how requirements are split, and the `new` and `change` modes, and each matches the corresponding section of `playbooks/define.md` as it stands. They describe playbook wording, so confirming says that wording is the intended behavior; no test can prove it. DEF-R29 predates the For/Against format of DEF-R50, which refines it, and DEF-R30 leaves the done-criterion warning to DEF-R46.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R29, DEF-R30, DEF-R31, DEF-R32, DEF-R33.

### 2026-12-04 — DEF-R24 to R28 confirmed

- Decision: DEF-R24, R25, R26, R27, and R28 are confirmed as written, and their `(observed in code)` markers are removed. Their text is unchanged.
- Why: they state what an installed project starts with (the skeleton files under `template/`), what the guides cover, how `/define` starts and picks a mode, what the `define` skill does in Claude Code, and that the agent never invents. The skeleton files, the three guides, and the skill's "(recommended)" and headless rules were checked to exist; DEF-R27 and R28 describe agent behavior, so confirming them says the skill and playbook wording is the intended behavior, and no test can prove it.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R24, DEF-R25, DEF-R26, DEF-R27, DEF-R28.

### 2026-12-04 — DEF-R19 to R23 confirmed

- Decision: DEF-R19, R20, R21, R22, and R23 are confirmed as written, and their `(observed in code)` markers are removed (DEF-R17 and R18 were already unmarked). Their text is unchanged.
- Why: they state what `--pr-body`, `--gaps`, `--refine`, and `--self-test` do, and the argument rules. DEF-R23 was spot-checked by running the modes: an unknown argument and `--gaps --refine` exit 2, `--self-test` prints `PASS self-test` and exits 0, and `--refine` exits 0. The others were confirmed from their text, not by re-reading the script. DEF-R22's origin-branch check depends on git state; the requirement already says it warns and skips when origin's branches cannot be listed.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R19, DEF-R20, DEF-R21, DEF-R22, DEF-R23.

### 2026-12-04 — DEF-R13 to R16 confirmed

- Decision: DEF-R13, R14, R15, and R16 are confirmed as written, and their `(observed in code)` markers are removed. Their text is unchanged.
- Why: they state what `backlog_check.py` enforces for test tags, done stories and test debt, to-do markers and DEC mentions, and the files the scans skip. DEF-R14 stands as the live rule: the `(review)` marker (DEF-R47, R48) was reversed on 2026-11-27 under DEC-DEF-05, so those lines stay superseded and US-DEF-34 stays deferred. DEF-R16's references to CONF-R13, R14, and R18 were checked and exist. Confirmed from their text, not by re-reading the scan code.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R13, DEF-R14, DEF-R15, DEF-R16.

### 2026-12-04 — DEF-R07 to R12 confirmed

- Decision: DEF-R07, R08, R10, R11, and R12 are confirmed as written, and their `(observed in code)` markers are removed (DEF-R09 was already unmarked). Their text is unchanged.
- Why: they state what `backlog_check.py` enforces for references and blockers, acceptance criteria, open questions, release slices, and self-contained tickets, and they match `backlog/README.md`. They were confirmed from their text and the README, not by re-reading the script. DEF-R12 applies only when `self_contained_tickets: true`, which this repository leaves off.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R07, DEF-R08, DEF-R10, DEF-R11, DEF-R12.

### 2026-12-04 — DEF-R01 to R06 confirmed

- Decision: DEF-R01, R02, R04, R05, and R06 are confirmed as written, and their `(observed in code)` markers are removed (DEF-R03 was already unmarked). The person asked for each requirement to be explained first; nothing was changed in its text.
- Why: they state what `backlog_check.py` enforces for requirements files and ticket structure. DEF-R05 was spot-checked against the script's field constants (`REQUIRED`, `REQUIRED_NON_EPIC`, `ASSIGNEE`, `PRIORITY`, the unknown-field warning) and matches; the others were confirmed from their text and `backlog/README.md`.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R01, DEF-R02, DEF-R04, DEF-R05, DEF-R06.

### 2026-12-04 — HOST-R20 to R25 confirmed

- Decision: HOST-R20, R23, R24, and R25 are confirmed as written, and their `(observed in code)` markers are removed. HOST-R21 and R22 (the GitLab CI template) stay held for SPK-HOST-01. With the earlier entries, eight HOST requirements remain marked `(observed in code)`: R05, R10, R11, R12, R13, R16, R21, and R22, all held for SPK-HOST-01.
- Why: HOST-R24 is outside the spike on purpose (SPK-HOST-01's Context), and confirming it says `guide/hosts.md` states the settings, not that GitLab honors them. HOST-R25 says the guide documents how the host is chosen, which stays true when the guide's `host` row is updated with US-CONF-18's delivery.
- Decided by: Ianick Noejovich.
- Recorded in: HOST-R20, HOST-R23, HOST-R24, HOST-R25.

### 2026-12-04 — HOST-R09 to R19 confirmed

- Decision: HOST-R09, R15, R17, R18, and R19 are confirmed as written, and their `(observed in code)` markers are removed. HOST-R10 to R13, R16, R21, and R22 stay held for SPK-HOST-01 (see "HOST-R01 to R08 confirmed").
- Why: HOST-R15 is the one place the exact merge command lives (GRD-R09 points to the adapter, not to a copy), so it keeps the command as written. HOST-R19 states only what both CI templates contain (Python with PyYAML, the toolchain marker, the placeholder, `deliver.py check`); it claims nothing about the GitLab template running, which SPK-HOST-01 covers.
- Decided by: Ianick Noejovich.
- Recorded in: HOST-R09, HOST-R15, HOST-R17, HOST-R18, HOST-R19.

### 2026-12-04 — HOST-R01 to R08 confirmed

- Decision: HOST-R01, R02, R03, R07, and R08 are confirmed as written, and their `(observed in code)` markers are removed. HOST-R05, R10, R11, R12, R13, R16, R21, and R22 stay marked `(observed in code)`, held for SPK-HOST-01, as DEC-HOST-01 and the spike's last "Done when" already say; the person chose to leave them. DEC-CONF-04 is opened, with its options as proposals and nothing decided, for the question whether the git remote name should be a `kitchen.yml` setting.
- Why: the `glab` commands and the GitLab CI template were checked against documentation and never run, and the tests prove the parsing, not the real output shape (SPK-HOST-01). The remote-name question was raised during the HOST sweep; it touches the guard, the delivery scripts, the installer, and the adapters, so it is its own decision and not part of the HOST confirmations.
- Decided by: Ianick Noejovich.
- Recorded in: HOST-R01, HOST-R02, HOST-R03, HOST-R07, HOST-R08; DEC-CONF-04; EP-CONF `## Open`.

### 2026-12-03 — Doctor fails on a missing host

- Decision: `doctor` fails when `kitchen.yml` has no `host` key, saying that `host` is required and listing `github`, `gitlab`, and `manual`, as the configuration does under CONF-R29. INST-R39 states it; the draft story US-INST-29 gets AC3 and cites INST-R39. `doctor` already fails on a `host` left without a value.
- Why: INST-R23, confirmed as written, passes a `kitchen.yml` with no `host`, which every script rejects once US-CONF-18 is delivered; the person asked for the recommendation (a new requirement) to be applied.
- Decided by: Ianick Noejovich.
- Recorded in: INST-R39; US-INST-29 (AC3, `source_reqs`).

### 2026-12-03 — INST-R21 to R28 confirmed

- Decision: INST-R21, R22, R23, R24, R26, and R28 are confirmed as written, and their `(observed in code)` markers are removed. With the earlier entries today, no INST requirement is marked `(observed in code)` any more.
- Why: the person asked for the recommendations to be applied. INST-R23 is confirmed for what `doctor` does today (it fails on an invalid `host`); that `doctor` should also fail on a missing `host`, which CONF-R29 makes a configuration error, is a new requirement, proposed separately.
- Decided by: Ianick Noejovich.
- Recorded in: INST-R21, INST-R22, INST-R23, INST-R24, INST-R26, INST-R28.

### 2026-12-03 — INST-R14 to R19 confirmed

- Decision: INST-R14, R16, R18, and R19 are confirmed as written, and their `(observed in code)` markers are removed. INST-R15 is confirmed after rewording the stack file rules into the rule (the step is filled for the stacks the installer recognizes with certainty, Node with npm and Python with pip; anything else is left alone with a note; the file rules are fixed in `init.py` and pinned by its tests); the meaning is unchanged, so it is a wording edit and not a supersede. INST-R17 was already confirmed.
- Why: the person asked for the same treatment as INST-R06: the copied list comes out of the requirement and stays in the code and its tests.
- Decided by: Ianick Noejovich.
- Recorded in: INST-R14, INST-R15, INST-R16, INST-R18, INST-R19.

### 2026-12-03 — INST-R09 to R13 confirmed

- Decision: INST-R09, R10, R11, and R12 are confirmed as written, and their `(observed in code)` markers are removed. INST-R13 is confirmed after a wording fix: it now says the installed `kitchen.yml` holds the uncommented host line (INST-R38) and every other optional key commented out.
- Why: INST-R13's "every optional key commented out" would have read as including `host` once INST-R38 makes the host line always uncommented. INST-R09's path mapping stays in the text because it is the product's layout, which a person reads to know where each file lands.
- Decided by: Ianick Noejovich.
- Recorded in: INST-R09, INST-R10, INST-R11, INST-R12, INST-R13.

### 2026-12-03 — INST-R01 to R06 confirmed

- Decision: INST-R01, R02, R04, and R05 are confirmed as written, and their `(observed in code)` markers are removed. INST-R06 is confirmed after rewording the lists of stacks, folders, and file names into the rule (the answers are guessed from the project's files, each guess records its reason, and what is recognized is fixed in `init.py` and pinned by its tests); the meaning is unchanged, so it is a wording edit and not a supersede. INST-R03 and INST-R07 were already confirmed, and INST-R08 is superseded by INST-R38 (decision log, "The installer always writes host:").
- Why: the person asked for the copied lists to come out of the requirement, as for GRD-R04, R05, R09, and R15. Not checked: whether `guide/install.md` lists the recognized stacks.
- Decided by: Ianick Noejovich.
- Recorded in: INST-R01, INST-R02, INST-R04, INST-R05, INST-R06.

### 2026-12-03 — The installer always writes host:

- Decision: the installer always writes an uncommented `host:` line into `kitchen.yml`, whether `--host` was given or the host was detected from the `origin` remote, with a comment that says which and why. INST-R38 states it and supersedes INST-R08; the installer's own substring detection is unchanged and confirmed through INST-R38. The draft story US-INST-29 replaces US-INST-06's AC2 (its AC1, AC3, and AC4 stay live), and US-CONF-18 is blocked by US-INST-29, so the configuration cannot start requiring `host` before installs write it.
- Why: the entry "The host comes only from kitchen.yml" and DEC-CONF-03 said the installer writes `host:` at install. That was wrong: without `--host` it wrote only a commented `# host:` line (`init.py`, `config_values`; INST-R08; US-INST-06 AC2), so a default install would stop loading once CONF-R29 is delivered. The person chose this fix over reopening the CONF decision or deferring it.
- Decided by: Ianick Noejovich.
- Not changed: existing installs without a `host:` line; whether `doctor` should fail on a missing `host` (raised when INST-R23 is confirmed).
- Recorded in: INST-R08 (superseded), INST-R38; US-INST-29 (draft, owner Ianick Noejovich); US-CONF-18 (`blocked_by`, Notes); DEC-CONF-03 (Outcome correction).

### 2026-12-03 — CONF-R25 confirmed

- Decision: CONF-R25 is confirmed as written, and its `(observed in code)` marker is removed. With CONF-R02 to R08, R10 to R24 confirmed earlier today and CONF-R09 superseded by CONF-R29, no CONF requirement is marked `(observed in code)` any more.
- Why: it states observable rules for reading markdown the same with Windows line endings, and the two record markers are fixed strings that `deliver.py record` writes itself.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R25.

### 2026-12-03 — CONF-R20 to R24 confirmed

- Decision: CONF-R20, R21, R22, R23, and R24 are confirmed as written, and their `(observed in code)` markers are removed.
- Why: they state internal conventions (how git is called, the repository root, the project's file list, the library's command line, PyYAML only for `kitchen.yml` and frontmatter) with nothing copied that could drift. CONF-R20 still names host detection among the git helper's users; after US-CONF-18 is delivered (CONF-R29), that item is stale and is fixed as a wording edit then.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R20, CONF-R21, CONF-R22, CONF-R23, CONF-R24.

### 2026-12-03 — CONF-R15 to R19 confirmed

- Decision: CONF-R15, R16, R17, R18, and R19 are confirmed as written, and their `(observed in code)` markers are removed. The draft story US-CONF-18 (the host only from `kitchen.yml`) gets Ianick Noejovich as its owner; it stays `draft` until it is refined.
- Why: the tag forms, ID formats, no-trace marker, and `test_command` placeholders are fixed conventions by EP-CONF's own boundary (no configuration of IDs, tag forms, or paths), so their text describes the format and does not copy a list that could drift; a shorter, principle-style wording for R16 and R17 was offered and not chosen.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R15, CONF-R16, CONF-R17, CONF-R18, CONF-R19; US-CONF-18 (owner).

### 2026-12-03 — The host comes only from kitchen.yml

- Decision: the configuration loader no longer detects the host from the `origin` URL. The host is one of `github`, `gitlab`, `manual` as `kitchen.yml` says, and an absent `host` or one left without a value is a configuration error that says `host` is required and lists the three values (not the manual host: the person asked for the error after the first draft of this entry said `manual`). CONF-R29 states it and supersedes CONF-R09; the draft story US-CONF-18 lists US-CONF-05's AC1, AC3, AC4, and AC5 under `replaces:`, to be crossed out when it is delivered. Closes DEC-CONF-03.
- Why: the substring match could read a GitLab remote whose path names `github.com` as `github`, and nothing should be guessed from a URL. The person chose this over keeping the match (the recommended option) after asking what a project without `host` loses: with the manual host the scripts cannot see change requests, a person opens and merges them, and the guard denies agent merges (`playbooks/deliver.md`, "Manual host"; GRD-R11). They then asked for an error instead of that fallback, so a missing host is never silent. The installer still detects the host once at install and writes `host:`, so a normal install keeps it.
- Decided by: Ianick Noejovich.
- Cost accepted: a `kitchen.yml` with no `host` (hand-written, or an older one) no longer loads until `host:` is added, and every script that reads the configuration stops with the error. How many projects in use lack `host`, and which tests and fixtures write a `kitchen.yml` without one, was not checked; US-CONF-18's delivery has to find them.
- Recorded in: CONF-R09 (superseded), CONF-R29; US-CONF-18 (draft, owner not yet set); DEC-CONF-03; EP-CONF `## Open`. Not changed: INST-R08 and INST-R20 (the installer's own detection and the doctor's fallback), and `guide/configuration.md`, updated when US-CONF-18 is delivered.
- Corrected in part by: The installer always writes host:

### 2026-12-03 — CONF-R08 to R14 confirmed

- Decision: CONF-R08, R10, R13, and R14 are confirmed as written, and their `(observed in code)` markers are removed. CONF-R09 stays marked `(observed in code)`: the person asked for a DEC on whether its substring host detection is intended, and DEC-CONF-03 is opened with its options as proposals, nothing decided.
- Why: R09 detects the host by looking for `github.com`, then `gitlab`, anywhere in the `origin` URL, so a URL naming both reads as `github`; US-CONF-05's Notes already record this, but nobody had said it is intended. The person also asked whether CONF-R13's test/code classification works for a product whose class names contain "test"; it does, because files are classified by path globs, never by names inside them, so R13 needed no change.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R08, CONF-R10, CONF-R13, CONF-R14; DEC-CONF-03; EP-CONF `## Open`.

### 2026-12-03 — CONF-R02 to R07 confirmed

- Decision: CONF-R02, R03, R04, R06, and R07 are confirmed as written, and their `(observed in code)` markers are removed.
- Why: the person confirmed each at a checkpoint that explained it. CONF-R04's list of known keys and CONF-R06's defaults stay in the requirement text, unlike the lists reworded in GRD-R04 and R05: they are what a person editing `kitchen.yml` reads to know which keys exist and what the defaults are, so the text is the documentation. Rewording R04 so the key list lives only in code (`KNOWN_KEYS` in `template/scripts/kitchen_lib.py`) was offered and not chosen.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R02, CONF-R03, CONF-R04, CONF-R06, CONF-R07.

### 2026-12-03 — GRD-R18 to R25 confirmed

- Decision: GRD-R18, R19, R21, R23, R24, and R25 are confirmed as written, and their `(observed in code)` markers are removed. With GRD-R01 to R17 confirmed earlier today, no GRD requirement is marked `(observed in code)` any more.
- Why: GRD-R19's list of protected paths is the policy itself (which files need a person), not a copy of something the guard reads elsewhere, so it stays in the requirement to be reviewable; a version grouped by purpose, with the exact paths left to the guard, was offered and not chosen.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R18, GRD-R19, GRD-R21, GRD-R23, GRD-R24, GRD-R25.

### 2026-12-03 — GRD-R11 to R17 confirmed

- Decision: GRD-R11, R12, R13, and R17 are confirmed as written, and their `(observed in code)` markers are removed. GRD-R15 is confirmed after rewording it by effect (a `glab mr create` that publishes a branch or defers a merge is denied; one that can create a branch on the host asks; `glab mr accept` is denied) instead of by option names; the meaning is unchanged, so it is a wording edit and not a supersede.
- Why: the person asked for the requirements to name fewer CLI strings, as for GRD-R04, R05, and R09; the exact options stay in US-GRD-06 AC6, where the tests pin them.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R11, GRD-R12, GRD-R13, GRD-R15, GRD-R17. US-GRD-06 is unchanged.

### 2026-12-03 — GRD-R06 to R10 confirmed

- Decision: GRD-R06, R07, R08, and R10 are confirmed as written, and their `(observed in code)` markers are removed. GRD-R09 is confirmed after dropping the literal GitHub and GitLab merge commands from its text, since the guard already takes the command from the host adapter's `merge_argv` and keeps no copy; the meaning is unchanged, so it is a wording edit and not a supersede.
- Why: the person asked for the exact option strings to come out of the requirement, because a host CLI change would otherwise need a requirements change. The adapter stays the one place that says what the merge command is.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R06 to GRD-R10. US-GRD-04 is unchanged and keeps the exact commands in its AC1 and AC2, where the tests pin them.

### 2026-12-03 — GRD-R01 to R05 confirmed

- Decision: GRD-R01, R02, and R03 are confirmed as written, and their `(observed in code)` markers are removed. GRD-R04 and R05 are confirmed after rewording them to state the rule and name the guard's fixed lists (`WORD_CHAR`, `SEPARATORS`, `COMMENT`, `GIT_SUBCOMMANDS`, `GIT_OPTIONS`, `FETCH_OPTIONS`, `CLI_SUBCOMMANDS`, `WORKFLOW_SCRIPTS`, `READ_ONLY` in `template/claude/hooks/guard.py`) instead of copying them into the requirement; the meaning is unchanged, so it is a wording edit and not a supersede.
- Why: the person asked for the two requirements to be less hardcoded. The lists belong in code and tests, so a new workflow subcommand does not make the requirement drift. Reading the lists from the host adapter and the scripts, and letting a project extend the read-only programs in `kitchen.yml`, were offered as proposals and not chosen; the guard's lists stay fixed on purpose, since the guard reads commands literally and is a guardrail, not a sandbox.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R01 to GRD-R05. US-GRD-01 and US-GRD-02, which cite them, are unchanged: their criteria already carry the details and US-GRD-02 is done.

### 2026-12-03 — TASK-DLV-07 is delivered

- Decision: the unattended bullet of `template/CONTRIBUTING.md` and the TASK-DLV-03 migration note under Unreleased in `CHANGELOG.md` now say what SPK-DLV-04's one headless run showed: with Claude Code 2.1.332, a `host: manual` project, and `--allowedTools` listing only `Bash(git *)` and `Bash(python3 scripts/*)`, the subagent started. Both list what is not verified (host CLI calls in the subagent, test tools with the denied test command, a ticket that needs a question, resuming a subagent) and keep one sentence that a run that cannot start a subagent stops with a report that says so. The old "may need an allow for the subagent tool" guess and the "not verified" sentence are gone. The root `CONTRIBUTING.md` and `kitchen.lock` were refreshed with `init.py update --source .`; `init.py doctor` passes.
- Built where no criterion settles it: the wording of both texts, including "no other `--allowedTools` entry was given" (it says what the run's allow list held, not that nothing else is needed); the `CHANGELOG.md` note cites SPK-DLV-04, SPK-DLV-05 (resuming), and SPK-DLV-06 (host calls, test tools), while `template/CONTRIBUTING.md` carries no ticket IDs because it is installed into other projects; the bullet still advises allowing the host CLI and test tools, now followed by the unverified list.
- Supersedes in part: the wording "may need an allow (unverified)" recorded as built in "TASK-DLV-03 is delivered".
- Test changes: none; an untestable task, checked by the final review reading both texts and searching them for the removed phrases.
- Filed: nothing new; SPK-DLV-05 and SPK-DLV-06 still hold the unverified items. Decided by: Ianick Noejovich approved the criteria when refining; the agent worded the texts.
- Recorded in: TASK-DLV-07; `template/CONTRIBUTING.md`; `CHANGELOG.md`.

### 2026-12-03 — TASK-DLV-07 and SPK-DLV-06 are refined

- Decision: TASK-DLV-07 has four criteria (AC1 to AC3: say in `template/CONTRIBUTING.md` and the TASK-DLV-03 `CHANGELOG.md` note what SPK-DLV-04's single run showed, in plain words, with the unverified list; AC4: the root `CONTRIBUTING.md` equals the template through `init.py update --source .`); it is `ready`, refined. SPK-DLV-06 has a written "Done when" and is `ready`, refined, `assignee_type: human`: the host is a fake `gh` on `PATH` that answers `pr view` from the live state (so the merge gate can pass), the autonomy is `merge`, the run is bounded by `timeout 900` and `--max-budget-usd 3`, and a real host is out of scope. Both owners are Ianick Noejovich.
- Why: the first ticket reviews found criteria two builders could write differently (TASK-DLV-07) and a spike with a placeholder "Done when" (SPK-DLV-06). The second review of SPK-DLV-06 found its first fake could not satisfy the merge gate; the host choice (fake `gh`) and the `merge` autonomy were the person's answers, the live-state wrapper is how they are made workable.
- Decided by: Ianick Noejovich (host, autonomy, and the TASK-DLV-07 text); the agent settled reviewer wording fixes that keep the meaning.
- Recorded in: TASK-DLV-07; SPK-DLV-06.

### 2026-12-03 — SPK-DLV-04 is delivered

- Decision: SPK-DLV-04 is done. In a headless `claude -p "/deliver all" --permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(python3 scripts/*)"` run (Claude Code 2.1.332, a throwaway project installed from the current `template/`, `host: manual`), the `ticket-deliverer` subagent started through the subagent tool (`Agent`, listed as `Task`), with no further allow, and delivered the throwaway ticket to "ready to merge"; the subagent started three `ticket-reviewer` subagents too. The worry that every unattended run would stop at "a subagent cannot be started" did not occur. Findings are in the spike.
- Why: the spike's question was whether the unattended command can start the subagent; the run answered it. The run was made by the person in their own terminal, because the agent's session had no login.
- Built where no criterion settles it: the ticket was claimed as `either` (it was `human`) at the person's request so an agent could run it, and the run's `--max-turns 14` did not bound it (it counts the main agent's turns: 9), so the whole delivery ran against the local bare origin only.
- Filed: TASK-DLV-07 (draft; update the two texts that say this was not verified, as the spike's "Done when" requires) and SPK-DLV-06 (draft; the subagent's own host and test-tool calls under `--allowedTools`, and the 8 denials seen). Decided by: Ianick Noejovich, who asked for the run and ran it.
- Recorded in: SPK-DLV-04 (Findings); TASK-DLV-07; SPK-DLV-06; the Open line of EP-DLV.

### 2026-12-02 — US-GRD-19 is delivered

- Decision: the guard denies, sandbox mode included, a `gh api` call that may write to `orgs/{org}/rulesets` or a path under it, and a `glab api` call that may write to `groups/:id/protected_branches` or a path under it, in the spellings of GRD-R35's addresses (leading `/`, full URL on a GitHub or GitLab host, GitHub Enterprise `/api/v3`, query string, trailing `/`, URL-encoded segment, numeric group id, URL-encoded or subgroup group path); a read stays allowed. GitLab GraphQL branch-rule mutations and addresses under a GitLab relative URL root still ask (GRD-R37, DEC-GRD-07 option (a), DEC-GRD-08 option (b), US-GRD-19/AC1 to AC6).
- Built where no criterion settles it: both patterns are compiled with `re.I` and `groups/.+` takes any group path, so an odd address such as `groups/12/x/protected_branches` is denied too, the fail-closed side and as `projects/.+` already does; the relative-root case asks only because the existing `api_addresses` strips the host and `api/v3|v4/` and the patterns match from the start, so no new code handles it; the denial text now cites GRD-R35 and GRD-R37; the guard's docstring and comment no longer say organization rulesets and groups are "not matched"; `template/CONTRIBUTING.md` (and the root copy, through `init.py update --source .`, which also refreshed `kitchen.lock`) names the organization and group addresses; the `CHANGELOG.md` entry sits under Unreleased, Changed.
- Tests: `tests/test_guard_org_rules.py`, one test per criterion. AC5 and AC6 pass on the old guard for their own assertions, so each also asserts the contrast that fails before the fix (the write to the same address, or to the plain address without the relative root, is denied), which `gate red` needs.
- Gaps: none.

### 2026-12-02 — US-GRD-19 and SPK-DLV-05 are refined

- Decision: US-GRD-19 AC4 names the full-URL and URL-encoded spellings (both API hosts, the org name, the group path, the branch name), AC5 is only the GET case, and a new AC6 holds the GraphQL and relative-URL-root asks; it is `ready`, refined. SPK-DLV-05 gets a written Done when (setup in default permission mode, a resume probe, a hand-back probe, what Findings record, follow-ups to file) and owner Ianick Noejovich; it is `ready`, refined. Both passed a fresh-context ticket review (US-GRD-19: no CRITICAL, 3 WARNING settled; SPK-DLV-05: 4 CRITICAL, 2 WARNING settled).
- Why: the reviewer found criteria with two readings (AC4, AC5) and a spike whose Done when was a placeholder.
- Decided by: Ianick Noejovich.
- Recorded in: US-GRD-19; SPK-DLV-05.

### 2026-12-02 — DEC-GRD-07 and DEC-GRD-08 are decided

- Decision: DEC-GRD-07 option (a): the guard denies a `gh api` write to `orgs/{org}/rulesets` or a path under it, sandbox mode included. DEC-GRD-08 option (b): the guard denies a `glab api` write to `groups/:id/protected_branches` or a path under it, sandbox mode included; GitLab GraphQL branch-rule mutations and addresses under a GitLab relative URL root stay an ask. Both widen GRD-R35 as the new GRD-R37 (GRD-R35 stays, since US-GRD-15 cites it). Closes DEC-GRD-07 and DEC-GRD-08.
- Why: an organization or group ruleset reaches many repositories, and these are plain, fully documented addresses like those GRD-R35 already denies. The GraphQL mutations are a list that grows and reaches beyond protection (approval rules, status checks, squash options), so asking stays the safer default there.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R37; US-GRD-19 (draft, to be refined and delivered); DEC-GRD-07; DEC-GRD-08; the Open line of EP-GRD.

### 2026-12-02 — US-DLV-45 is delivered

- Decision: `deliver.py context <ID>` lists each ticket named in the ticket's `replaces:` among the related tickets, as `- <T> (<title>): <status>; replaces AC2, AC4`: one line per ticket, the criteria in ascending number order (`AC2` before `AC10`) and each once, whatever the order or repetition in `replaces:`; a ticket also named in the body, in `blocked_by`, or in `fixes` stays one line, now with the suffix; a ticket with no file is `- <T>: does not exist; replaces AC<n>`; a criterion the replaced ticket lacks is still named (AC1 to AC5; DLV-R71, DLV-R05, DEC-DLV-04 option (a)). A malformed `replaces:` entry is skipped, as a malformed `fixes:` entry is; `backlog_check.py` rejects it. Tickets keep the existing order (`ticket_sort_key`). A ticket with no `replaces:` prints as before.
- Built where no criterion settles it: the clause in `template/playbooks/deliver.md` step 1 (`a ticket named in replaces: is listed with the criteria it replaces`; the root copy came through `init.py update --source .`, which also refreshed `kitchen.lock`) and the `CHANGELOG.md` entry under `Changed`, both so the text follows the command; the comment in `cmd_context` cites US-DLV-45 and DLV-R71 but not DEC-DLV-04, because the checks scan the installed scripts for `DEC-…` mentions in a fixture project where that DEC does not exist.
- Gaps: none.
- Test changes: none after the freeze. The tests review (0 critical, 2 warnings, 2 suggestions) led to a neighbor that sorts after the replaced ticket, a test with criteria of two tickets, and a corrected comment on the untagged malformed-entry test; the DEC mention in the test file's docstring gives the "DEC is decided; revisit" warning, left as it is. The plan review (0 critical, 1 warning, 4 suggestions) led to the CHANGELOG entry and a justified playbook clause; the diff review had no finding.
- Why: DLV-R71 and DEC-DLV-04 fix the line format and what is listed; the rest was plumbing and wording the agent chose, touching no open DEC.
- Decided by: the delivering agent, under DLV-R71 and DEC-DLV-04 as decided by Ianick Noejovich.
- Recorded in: US-DLV-45; `template/scripts/deliver.py` and `scripts/deliver.py`; `template/playbooks/deliver.md` and `playbooks/deliver.md`; `CHANGELOG.md`; `tests/test_dlv_context_replaces.py`.

### 2026-12-02 — TASK-DEF-10 is delivered

- Decision: `guide/define.md` ("Checkpoints") and `guide/why.md` (the bullet "Done tickets are never rewritten.") now say that the one allowed edit to a `done` ticket is crossing out a replaced criterion as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` when the ticket that lists it under `replaces:` is delivered, so the old line stays visible as history (AC1, AC2; DEF-R46, DEF-R54, DEC-DEF-07 option (a)). The guides are not installed, so no installed file, `kitchen.lock`, or CHANGELOG entry changes.
- Built where no criterion settles it: where each sentence goes. In `guide/define.md` it follows the sentence the criterion quotes, in the same paragraph; in `guide/why.md` it is added to the same bullet after its two sentences.
- Gaps: none.
- Test changes: none; an untestable task, checked by the final review reading the two guides (and `grep -n "replaced by <ID>"`). The plan review (0 critical, 0 warnings, 2 suggestions) led to naming this entry in the plan and stating the open DECs' status; the diff review had one suggestion, that "so history stays true" and "so the old line stays visible as history" repeat each other, left as is because the wording is the criterion's own.
- Why: DEF-R54 and DEC-DEF-07 fix the wording; the placement was the agent's choice, touching no open DEC.
- Decided by: the delivering agent, under DEF-R54 and DEC-DEF-07 as decided by Ianick Noejovich.
- Recorded in: TASK-DEF-10; `guide/define.md`; `guide/why.md`.

### 2026-12-02 — TASK-DEF-09 is delivered

- Decision: five texts now say "ready or in-progress" where they said "ready" about a ticket without `refined:`: the "Done" paragraph and the sweep table row of `template/playbooks/define.md`, `guide/define.md` ("Done means no gaps"), the `refined` bullet of `template/backlog/README.md`, and the `--gaps` sentence of `guide/workflow.md` (AC1 to AC5; DEF-R20, DEF-R53). The root copies `playbooks/define.md` and `backlog/README.md` came through `init.py update`. This closes the item TASK-DEF-03 left open (DEC-DEF-06). `--gaps` and `docs/spec-v0.1.md` do not change.
- Built where no criterion settles it: the `CHANGELOG.md` entry under `Changed` and a migration note saying the change is wording only and nothing needs doing; each edit changes only the phrase its criterion names.
- Gaps: none.
- Test changes: none; an untestable task, checked by the final review reading the five texts. The plan review (0 critical, 2 warnings) fixed the plan's file list and decision wording and added a check that each old phrase is gone; the diff review had no finding.
- Why: DEF-R53 and DEC-DEF-06 fix the wording; the CHANGELOG text was the agent's wording choice, touching no open DEC.
- Decided by: the delivering agent, under DEF-R53 and DEC-DEF-06 as decided by Ianick Noejovich.
- Recorded in: TASK-DEF-09; `template/playbooks/define.md`; `template/backlog/README.md`; `guide/define.md`; `guide/workflow.md`; `CHANGELOG.md`.

### 2026-12-02 — SPK-GRD-01 found two documented branch-protection write addresses the guard does not deny

- Decision: SPK-GRD-01 is `done`. Reading the hosts' documentation only (no API call), it found documented writes at two addresses the guard asks about instead of denying: GitHub organization rulesets (`POST /orgs/{org}/rulesets`, `PUT` and `DELETE …/{ruleset_id}`), and on GitLab the group-level protected-branches routes (`POST /groups/:id/protected_branches`, `PATCH` and `DELETE …/:name`) and the GraphQL branch-rule mutations (`branchRuleCreate`, `branchRuleUpdate`, `branchRuleDelete`). Not documented: `/repositories/{repository_id}/…` routes for branch protection or rulesets, a GitHub Enterprise Server path prefix, and the address of a GitLab relative URL root (the install is documented as beta). GitHub's GraphQL mutations for repository branch protection and rulesets are documented and already denied. Two draft DECs ask whether to deny the new addresses: DEC-GRD-07 (GitHub) and DEC-GRD-08 (GitLab).
- Why: the spike's own rule files a DEC per host for each address whose documentation lists a write, and none for an address that is not documented ("not documented" is not "does not exist").
- Limits of the evidence: the documentation fetch tool cut several long pages short. GitLab's GraphQL mutations page was cut at `processUserBillablePromotionRequest`, so mutations sorting after it were not read; the GitHub branch-protection users-restriction routes and `updateRepositoryRuleset` were seen only in a tool summary. Findings say so line by line.
- Gaps: DEC-GRD-07 and DEC-GRD-08 (draft, owner TBD); each proposes an option and a person decides.
- Decided by: the delivering agent, under the spike's Done when as refined by Ianick Noejovich (the five candidates and the documentation-only proof); the choices themselves are the two DECs'.
- Recorded in: SPK-GRD-01 (Findings); DEC-GRD-07; DEC-GRD-08; the Open line of EP-GRD.

### 2026-12-01 — DEC-DLV-05 leaves the gate merge sha check as it is

- Decision: Ianick Noejovich chose option (c) of DEC-DLV-05: `deliver.py gate merge` stays as it is. It refuses a head sha followed by a newline (exit 1) with a message that shows the same 8 characters twice; no story is written and no requirement changes. Closes DEC-DLV-05.
- Why: the refusal is safe (a merge cannot happen with that value), the guard runs the merge command's check first, and the message shows only when a person types the command by hand with an odd value, which does not justify a story, a review, and a delivery. The agent had proposed (b), a message that says why, in the DEC file, then recommended (c) once it weighed how rare the case is; the options were (a) match the whole value, (b) say why, (c) leave it, (d) defer, each with For and Against lines.
- Decided by: Ianick Noejovich, on the agent's recommendation.
- Recorded in: DEC-DLV-05 (`## Outcome`, now owned by Ianick Noejovich); the Open line of EP-DLV.

### 2026-12-01 — SPK-DLV-03 found that gate merge refuses a newline sha without saying why

- Decision: SPK-DLV-03 is `done`. Its run showed that `deliver.py gate merge 7 --head=<sha>` followed by a newline passes the dispatch check (`FULL_SHA` uses `$`), is compared with the host's head sha, and is refused with exit 1 and a message that shows the same 8 characters twice (`the merge pins 75320a9f, but the pull request's head is 75320a9f`). It is case (d) of the spike's Done when: refused without saying why. The refusal is safe (a merge cannot happen), and `merge-command` refuses the value with a clear message. A draft DEC, DEC-DLV-05, asks whether to match the whole value, to make the message say why, or to leave it. The agent's proposal is to make the message say why.
- Why: the spike's own rule files a DEC in case (d); the agent decides nothing about the gate.
- Gaps: DEC-DLV-05 (draft, owner TBD) holds the choice; its follow-up would be a new story in EP-DLV.
- Decided by: the delivering agent, under the spike's Done when as refined by Ianick Noejovich; the choice itself is DEC-DLV-05's.
- Recorded in: SPK-DLV-03 (Findings); DEC-DLV-05; the Open line of EP-DLV.

### 2026-12-01 — How the three follow-up tickets were refined

- Decision: TASK-DEF-09, TASK-DEF-10, and US-DLV-45 are `ready` with `refined: 2026-12-01`, owned by Ianick Noejovich. Three requirements were written for them (a step the first round skipped: a decided DEC's answer goes into `docs/` before the tickets cite it): DEF-R53 (five texts say a ready or in-progress ticket without `refined:` keeps the product from being fully defined), DEF-R54 (the define and why guides name the one allowed edit to a done ticket), and DLV-R71 (`deliver.py context` also lists the tickets named in `replaces:`, with the replaced criteria on their line). DLV-R05 is unchanged and DLV-R71 adds to it.
- Decided by Ianick Noejovich, on the agent's recommendation each time: DEC-DEF-06 is widened from the two "Done" texts to five places (the playbook's Done paragraph and sweep row, `guide/define.md`, the backlog README's `refined` bullet, and `guide/workflow.md`), because leaving three would keep the mismatch; and the new `context` line is one line per ticket with the replaced criteria after the status (`- <T> (<title>): <status>; replaces AC2, AC4`), over one line per criterion and a separate section.
- Decided by the agent, logged: the criteria of the three tickets (US-DLV-45 lists the criteria in ascending order, each once, and still names a criterion the replaced ticket lacks, since `backlog_check.py` is what rejects it); a malformed `replaces:` entry is skipped without a criterion (it holds on today's code, so no test can fail first); `docs/spec-v0.1.md` keeps its own wording.
- Review: two rounds of ticket-mode reviews on each. Round 1 found 5 critical findings (the requirements did not cover the behavior, two of US-DLV-45's criteria could not fail first, its line format was not fixed). Round 2 found 1 critical finding (the line format and the widening were not in the log, settled by this entry), 4 warnings, and 7 suggestions, each settled. The last edits were not reviewed again, as the refine pass rule allows (no CRITICAL left, every WARNING settled).
- Gaps: none new.
- Recorded in: DEF-R53, DEF-R54, DLV-R71 (`docs/requirements/`); TASK-DEF-09, TASK-DEF-10, US-DLV-45; the Outcomes of DEC-DEF-06, DEC-DEF-07, and DEC-DLV-04 (now naming their requirement).

### 2026-12-01 — How the five open decisions were decided

- Decision: Ianick Noejovich chose, for each of the five open DECs, the option the agent recommended except where noted.
  - DEC-DEF-06, option (a): the "Done" texts say "every ready or in-progress ticket refined", matching `--gaps` (draft task TASK-DEF-09).
  - DEC-DEF-07, option (a): `guide/define.md` and `guide/why.md` say that a done ticket's criterion may be crossed out when a ticket that lists it under `replaces:` is delivered (draft task TASK-DEF-10).
  - DEC-DLV-04, option (a): `deliver.py context` lists each ticket named in `replaces:` among the related tickets (draft story US-DLV-45).
  - DEC-GRD-06, option (a): GRD-R34's list is the whole decision; no other way to replace the decision log is added. The guard stays a guardrail, and appends by Edit or shell, which delivery uses, stay free.
  - DEC-HOST-03, option (c): deferred until SPK-HOST-01 shows whether `gh` or `glab` ever prints JSON of the wrong shape. Until decided: output that is JSON but not an object still ends in a traceback, as today, and HOST-R26 is unchanged.
- Why: DEC-DEF-06 and DEC-DEF-07 make the texts match what the check and the playbook do; DEC-DLV-04 gives the agent the same view of `replaces:` as of `fixes:` at step 1; DEC-GRD-06 (a) avoids a list the guard can never finish and avoids stopping unattended runs; DEC-HOST-03 waits for evidence that is already planned.
- Gaps: TASK-DEF-09, TASK-DEF-10, and US-DLV-45 are new drafts (owner TBD; criteria and owner wait for `/define refine`). Those three tickets did not get a ticket-mode review yet. DEC-GRD-06 and DEC-HOST-03 had no owner and are now owned by Ianick Noejovich.
- Decided by: Ianick Noejovich.
- Recorded in: DEC-DEF-06, DEC-DEF-07, DEC-DLV-04, DEC-GRD-06, DEC-HOST-03 (each `## Outcome`); TASK-DEF-09; TASK-DEF-10; US-DLV-45; the Open lines of EP-DEF, EP-GRD, and EP-HOST.

### 2026-12-01 — The six test-debt tasks are deferred

- Decision: TASK-CONF-03, TASK-DEF-01, TASK-DLV-01, TASK-GRD-01, TASK-HOST-01, and TASK-INST-01 ("Pay test debt: tagged tests for EP-…") are `deferred`. Interim behavior: the adopted criteria they name stay without tagged tests, and `python3 scripts/backlog_check.py --test-debt` keeps listing them (about 627 story criteria: CONF 78, DEF 156, DLV 178, GRD 53, HOST 54, INST 108). Each task's Notes record why and how to resume.
- Why: a ticket-mode review of TASK-CONF-03, whose wording the six share, found three critical problems: its second criterion cannot be met as written (`--test-debt` lists the whole backlog's debt, not one epic's, and does not list adopted tasks); the "adopt notes" that map each criterion to the tests that prove it do not exist, so "a test can check" has no source, and a review-only criterion needs a `(review)` marker, which edits a done story and needs a person's yes; and its two criteria measure different sets. Two warnings added that two criteria cannot stand for 78 to 178 criteria in a plan or a review, and that the task does not say it is untestable. Nothing that is ready or being built depends on this debt, and `playbooks/define.md` says to propose deferring such work.
- Options considered (Ianick Noejovich chose (a)): (a) defer all six; (b) split each into about 20 small tasks by story group; (c) keep six tasks and rewrite them.
- Gaps: none new; the debt stays on the `--test-debt` list, which never keeps the product from being defined.
- Decided by: Ianick Noejovich.
- Recorded in: the six tasks.

### 2026-12-01 — How five spikes were refined

- Decision: SPK-DLV-01, SPK-DLV-03, SPK-DLV-04, SPK-GRD-01, and SPK-HOST-01 are `ready` with `refined: 2026-12-01`, owned by Ianick Noejovich; SPK-DLV-04 and SPK-HOST-01 are now `assignee_type: human` (a real `claude -p` run, and a GitLab account and token), SPK-DLV-01 already was. Decided by Ianick Noejovich in the refinement rounds: SPK-DLV-01 reads the per-step base (the first model call's whole input in the main session) from the transcript by hand, compares only the base (totals are context), sets no threshold for "meaningfully cheaper" (the owner records in Findings whether a follow-up is filed), and measures one delivery plus a short lean session; SPK-GRD-01 covers organization rulesets and GitLab group protected branches too, and its proof is documentation only; SPK-HOST-01 shows the paging stop with a smaller `--per-page`, and stays one spike for both halves (the `glab` commands and the CI template). The agent drafted, and Ianick Noejovich approved in summary, the wording of every Done when: SPK-DLV-03's four outcomes and its DEC trigger (filed when the gate lets the value through, crashes, or refuses without making the difference visible), SPK-DLV-04's pinned command and outcomes, and SPK-HOST-01's states and cases to produce.
- Gaps: SPK-DLV-05 (new, draft, owner TBD) holds the two things TASK-DLV-03 left unverified by any run: resuming a subagent by its ID, and the guard's hand-back round trip. Its Done when is written at its refinement. Not done: six "Pay test debt" tasks (TASK-CONF-03, TASK-DEF-01, TASK-DLV-01, TASK-GRD-01, TASK-HOST-01, TASK-INST-01) are still drafts.
- Review: three rounds of ticket-mode reviews on each of the five. Round 1 found 6 critical findings (SPK-DLV-01: 3, SPK-GRD-01: 2, SPK-DLV-04: 1), and the owner's answers settled the choices behind them; round 2 found 6 (one each on SPK-DLV-01, SPK-DLV-03, SPK-DLV-04, and SPK-GRD-01, two on SPK-HOST-01); round 3 found none, with 18 warnings, every one settled by a wording fix in the tickets. The wording fixes after round 3 were not reviewed again, as the refine pass rule allows (no CRITICAL left, every WARNING settled).
- Why: the refine rule (`playbooks/define.md`): a ticket is refined when its ticket-mode review has no CRITICAL left and every WARNING is settled, and its owner is named.
- Decided by: Ianick Noejovich (owners, scope, proof, paging, the base, the comparison, the threshold, the setups, one spike for HOST-01, ready, SPK-DLV-05); the agent drafted the wording.
- Recorded in: SPK-DLV-01, SPK-DLV-03, SPK-DLV-04, SPK-DLV-05, SPK-GRD-01, SPK-HOST-01; the epic's `## Open` line of EP-DLV.

### 2026-12-01 — TASK-DLV-03 is delivered

- Decision: the `/deliver` skill (`template/claude/skills/deliver/SKILL.md`) reads `playbooks/deliver.md` in full first, then `CONTRIBUTING.md`, `AGENTS.md`, and `backlog/README.md`, one file per call (AC1). A new section "Under `/deliver all`" starts one `ticket-deliverer` subagent per ticket, one at a time, with the playbook's fixed request quoted word for word, reads the `RESULT:` line of every return, asks the person after `RESULT: question` in one AskUserQuestion round and resumes the same subagent by its ID, stops with a report when a subagent cannot be started or resumed, and runs a step the guard handed back itself and resumes the subagent with its outcome (AC1, AC3, AC4, AC5). The new `template/claude/agents/ticket-deliverer.md` sets no model and no tools list, follows the playbook as a helper only when the request says so, keeps the guard rules, and runs its reviews through `ticket-reviewer` (AC2, AC5; DLV-R46, DLV-R52, DLV-R54, DLV-R68, DLV-R69, DLV-R70, GRD-R36). The documents that name the agents gained `ticket-deliverer`: `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md`, `guide/install.md`, `guide/agents.md`, the epic, and the CHANGELOG (an entry and a migration note).
- Built where no criterion settles it: the agent's `description` (it says it is started only by `/deliver all`, one ticket per start, so Claude Code's delegation does not hand it `/deliver <ID>` or `/deliver next`); the wording and order of the new skill bullets; the skill's note that the hand-back line belongs to the guard, with the phrase matched ("hand this step back to the main session", the end of `HAND_BACK`, which `tests/test_guard_subagent.py` pins); the note in `template/CONTRIBUTING.md` and the CHANGELOG migration note that an unattended run may need an allow for the subagent tool (unverified).
- Gaps: SPK-DLV-04 (draft) holds whether a headless `claude -p "/deliver all"`, with only `Bash(...)` entries under `--allowedTools`, can start the subagent. Not verified by any run: the subagent start, resuming a subagent by its ID, and the guard's hand-back round trip in a real `/deliver all`.
- Test changes: none; an untestable task, checked by the final review reading the two files. The plan review (0 critical, 3 warnings) added the quoted request, the constraint on the agent's `description`, and the filed spike; its suggestions added the note on the guard's phrase and the `grep` for `model:` and `tools:`. The diff review had 0 critical and 1 warning (this entry), and its suggestions were an epic comma (fixed) and the skill's parenthetical naming the stops (kept: the criterion itself names the same stops, and the playbook stays the one source of what they mean).
- Why: the criteria and requirements fix the behavior; the description, wording, and the unverified-headless caveat were the agent's plumbing and wording choices, none touching an open DEC.
- Decided by: the delivering agent, under DLV-R46, DLV-R52, DLV-R68, DLV-R69, and DLV-R70 as decided by Ianick Noejovich.
- Recorded in: TASK-DLV-03; `template/claude/skills/deliver/SKILL.md`; `template/claude/agents/ticket-deliverer.md`; `CHANGELOG.md`; SPK-DLV-04.

### 2026-12-01 — TASK-DLV-06 is delivered

- Decision: `template/playbooks/deliver.md` (and the installed root copy, through `init.py update`) gains a section "Under `/deliver all`" with three parts: "The main context" (picks, hands off to define, prints the closing status, starts one helper per ticket in a fresh context, reads its `RESULT:` line, asks the person after `RESULT: question`, stops with a report on the three failure cases), "A helper" (only an agent whose request carries the fixed sentence is one; it delivers one ticket and ends), and "A helper's stop" (commit and push its own work from step 5 on, note what waits, return the question, end with one `RESULT:` line). "One checkout" and "Never" carry the exception for the switch to the default branch at "ready to merge", step 12 gives the commands, and step 14.4, the Commands row, and "Stop and ask" point at the new section (AC1 to AC7; DLV-R52, DLV-R67, DLV-R68, DLV-R70). `US-DLV-32/AC5`, which the switch contradicts, is crossed out as replaced by this task.
- Built where no criterion settles it: the three section names; the pointers that keep the rest of the playbook consistent with AC3 to AC6; the note at a stop made as a change-request comment, never an edit of the description (the description has to keep matching the delivery record that `gate pr` and `gate merge` compare), with a new row in "Host commands" (`gh pr comment <n> --body-file <file>`, `glab mr note <n> --message <text>`, both already allowed by the guard); a helper's step 14 being 14.1 to 14.3 and then its `RESULT:` line; the `guide/workflow.md` sentence and the `CHANGELOG.md` entries.
- Gaps: none. TASK-DLV-03 (the Claude Code skill and agent file) is now unblocked.
- Test changes: none; an untestable task, checked by the final review reading the playbook. The plan review (0 critical, 4 warnings) added the DEC statuses, the decisions above, the stop kinds, the note mechanism, and what a helper does of step 14; the diff review had 0 critical and 0 warnings, its two suggestions being this entry and the crossed-out criterion.
- Why: the criteria and requirements fix the behavior; the names, pointers, and the comment mechanism were the agent's plumbing and wording choices, none touching an open DEC.
- Decided by: the delivering agent, under DLV-R52, DLV-R67, DLV-R68, and DLV-R70 as decided by Ianick Noejovich.
- Recorded in: TASK-DLV-06; `template/playbooks/deliver.md`; `CHANGELOG.md`; `guide/workflow.md`.

### 2026-12-01 — TASK-DLV-03 and TASK-DLV-06 are ready

- Decision: TASK-DLV-03 and TASK-DLV-06 are `ready` with `refined: 2026-12-01`, both owned by Ianick Noejovich; TASK-DLV-03 is blocked by TASK-DLV-06, which `deliver.py next` now picks. The ticket-mode reviews are settled in "How TASK-DLV-03 was refined and split".
- Why: the sixth ticket-mode review of each had no CRITICAL finding and every warning was settled, which is the refine pass rule (`playbooks/define.md`).
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-03, TASK-DLV-06.

### 2026-12-01 — How TASK-DLV-03 was refined and split

- Decision: With the fourth ticket-mode review's six points, Ianick Noejovich decided on 2026-12-01: (1) a helper (subagent) that cannot be resumed after a question is replaced by a new one that continues the ticket on the branch the checkout is on, so DLV-R55 stays as written and the playbook's step 1 gets an exception; (2) AC1 and AC3 are reworded (the helper gets the ticket ID, and the person's answers when resumed or replaced; "finished", not "returned"); (3) the switch to the up-to-date default branch at "ready to merge" goes into the playbook for every agent, and DLV-R46 is cited; (4) the criterion on finishing no longer mentions decision tickets; (6) the task is split in two: TASK-DLV-06 (the playbook: AC1 to AC5) and TASK-DLV-03 (the skill and the agent file: AC1 to AC4, waiting on TASK-DLV-06). A fifth review of both tickets found the two new behaviors in no requirement, so, with his yes, `docs/requirements/DLV-delivery.md` gains DLV-R66 (step 1 lets an agent given a ticket carry on from that ticket's own branch when the checkout is on it, with whatever the branch holds, starting at the first step it does not show done; any other unmerged branch or uncommitted change still stops it) and DLV-R67 (at "ready to merge" the agent switches to the up-to-date default branch before the next ticket starts). Nothing existing changes. He also decided that an open DEC met mid-ticket is asked like any other question (the helper returns the decision brief, the answer goes back), and that a helper ends its final message with one `RESULT:` line (`finished`, `ready to merge`, or `question`), the main context takes the next ticket from `deliver.py next`, and `/deliver all` stops when `next` names the ticket just delivered again.
- Why: a replacement helper has to be able to carry on where the old one stopped, which today's step 1 refuses (it stops on an unmerged branch, and `git switch -c` fails on a branch that exists); a question before the claim (step 5) leaves no commits, and the plan in a body file outside the repository, so a replacement restarts that ticket at step 2; the main context needs an observable result, and the repository, through `deliver.py next`, is the check that does not rest on the helper's word. A decision ticket (DEC) is never delivered by a helper, since a person has to choose and `next` never picks one. Accepted against: two tasks and one more ID, two new requirements, and a convention (the `RESULT:` line) the playbook did not have.
- Second round (the same day, after a second ticket-mode review of both tasks): Ianick Noejovich also decided that `docs/requirements/DLV-delivery.md` gains DLV-R68 (the `RESULT:` line, its three values, and the main context's use of `deliver.py next`, stopping when it names the ticket just delivered again) and DLV-R69 (what the `ticket-deliverer` agent file holds: its reading rules as DLV-R54, no model and no tools list, the skill's Claude Code mechanics, reviews through `ticket-reviewer`), because both were behavior in no requirement; that an agent is exempt from step 1's stop only when its request names the ticket as one to continue, so a plain `/deliver <ID>` on a leftover branch still stops; and that a step the guard refuses inside a helper (GRD-R36) is returned as `RESULT: question`, run by the main session (where the guard asks the person), and then the helper is resumed with the result. The agent made the drafting fixes: what "the first step the branch does not show done" means (the commits of steps 5, 6, 7, and 11 are the traces; the plan and review reports are read from the draft change request's description; later checks and reviews are rerun); every stop for the person, not only a question, ends `RESULT: question`; the switch at "ready to merge" is under `/deliver all` and names the matching line of "Never"; a replacement gets each question with its answer; TASK-DLV-03 refers to TASK-DLV-06's wording and cites GRD-R36 for the hand-back criterion (its new AC5).
- Third round (the same day, after a third ticket-mode review of both tasks): Ianick Noejovich dropped the replacement helper that continues a stopped ticket, taking back his first choice, because continuing another helper's half-done ticket needed more rules than it was worth (the plan and review reports are stored in no repository file before step 11, and not at all on the manual host; steps 8 to 14 leave no commits; a ticket that skips steps shows markers that never exist; half-written code can sit in the tree; and it left open who may carry on a branch). DLV-R66 and DLV-R55 are superseded by the new DLV-R70: a helper that cannot be resumed stops `/deliver all` with a report; a stop that needs the person, a question or any other (a gate that keeps failing, a failed CI run), is returned and asked in one round; an agent is a helper only when its request says so, so a person's plain `/deliver <ID>` still stops, asks, and waits. He decided that the main session asks the person what to do after a stop that is not a question and passes the reply back (headless runs, a refused step the main session's guard also refuses, or a person's no stop `/deliver all` with a report). The agent made the drafting fixes: the helper switches to the default branch itself, after reporting the change request, head sha, and gate result and before it writes `RESULT:`, and AC5 follows DLV-R67 outside `/deliver all` too; "finished" became "has returned its closing `RESULT:` line"; the agent file's "a denial is final" has the guard's hand-back as its one exception; a `deliver.py next` failure stops the run with a report; the documents to update gain the epic file and the CHANGELOG; the Notes say bundled criteria are checked clause by clause.
- Fourth round (the same day, after a fourth ticket-mode review): the agent made drafting fixes that Ianick Noejovich approved as listed, with no new design choice: a helper commits and pushes only its own work on its ticket's branch from step 5 on (tests only in the one freeze commit, never code before it; before step 5 the question carries the plan text) and notes in the draft change request what is waiting; for an open DEC it returns the decision brief, which the main context presents; a helper delivers its one ticket and ends (it skips step 14.4, the picking, and the hand-off to define: the new TASK-DLV-06/AC6); the main context's rules for any agent that started a helper are in the playbook (the new TASK-DLV-06/AC7: pick with `deliver.py next`, ask the person and resume, stop with a report on a missing or other line, a helper that cannot be resumed, or the same ticket again, and print and stop headless); TASK-DLV-03's AC3 to AC5 are the Claude Code forms of that, with the three stops of a refused step separated (headless prints and stops; the main session's own guard denying it, or a person's no, stops with a report); the agent file repeats that only a request makes an agent a helper.
- Fifth round (the same day, after a fifth ticket-mode review): the review found that the switch to the default branch at "ready to merge" contradicts US-DLV-32/AC5 (a done, adopted criterion: stay on the ticket's branch, never switch away from unmerged work). Ianick Noejovich decided to replace it (option (a) of three: replace it with the whole ground rule restated plus the exception, drop the switch, or open a DEC): TASK-DLV-06 gets `replaces: [US-DLV-32/AC5]`, its AC5 restates the ground rule (one checkout, no other folder or worktree, no switch away from uncommitted or unmerged work) with the one exception DLV-R67 allows, for every ticket type, with or without `/deliver all`; US-DLV-32/AC5 is crossed out as `(removed YYYY-MM-DD, replaced by TASK-DLV-06)` when TASK-DLV-06 ships. He approved the other edits as listed, with no new design choice: the dangling clause "the step the main context ran" is out of TASK-DLV-06/AC1 (the guard hand-back is Claude Code's, TASK-DLV-03/AC5); two review warnings are settled by notes in TASK-DLV-06 (seven criteria in one file, checked by reading it once; test files left uncommitted at a stop before the freeze, an accepted limit since a helper is normally resumed and the files stay in the checkout); AC7 says an answer that abandons a ticket goes back like any other; TASK-DLV-03's AC3 and AC4 give only the Claude Code forms of TASK-DLV-06/AC7 and a subagent that cannot be started stops the run like one that cannot be resumed; AC5 passes a step's outcome back (done, denied, or declined) instead of naming two extra stops.
- Sixth round (the same day): the sixth ticket-mode review of both tasks found no CRITICAL (TASK-DLV-06: five warnings and three suggestions; TASK-DLV-03: four warnings and three suggestions). Ianick Noejovich approved settling every warning as listed and, since the playbook's pass rule (no CRITICAL left, every WARNING settled) was met, setting `refined: 2026-12-01` on both without a seventh review (the last edits are not re-reviewed). The one change to `docs/`: DLV-R70 gains the qualifier "(a stop before the freeze commit leaves test files uncommitted, since the freeze is one commit)", so the requirement and TASK-DLV-06/AC4 agree. The rest are wording settlements: TASK-DLV-06's headless clause is tied to `RESULT: question`; the abandon sentence is out; the test-file carve-out covers only a stop before the freeze commit (from the freeze on, tests are committed with the code); the manual host's note is the returned question; a resumed helper is given each question with the answer, or a handed-back step's outcome; the helper request has one pinned sentence ("Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`."); and a failing `next` stops the run with the script's own message. TASK-DLV-03: AC5 has the hand-back quote the exact command or edit and the guard's reasons, recognised by the guard's fixed hand-back line, and headless prints and stops; AC4 points to the playbook and does not restate its rules; AC1 waits for each subagent's return; AC2 says a subagent started otherwise ends with its questions; a subagent that cannot be started is an error that stops the run, not DLV-R52's "cannot start a fresh context".
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R66, DLV-R67, DLV-R68, DLV-R69, DLV-R70 (new; R55 and R66 superseded by R70, R70 qualified); TASK-DLV-06 (new), TASK-DLV-03 (criteria renumbered from AC1: a draft that no test or code refers to, `blocked_by` now TASK-DLV-06, the stale US-GRD-17 block removed since it is delivered).

### 2026-12-01 — How US-INST-27 was delivered

- Decision: In `init.py`, `read_lock` (the one function that reads and checks the lock, used by `update` and `doctor`) raises `Failure` for a `version` that is missing or not a string matching `v?\d+\.\d+\.\d+` (with `fullmatch`, so `1.2.3\n` is refused), and for an `options` key whose value is not a table (AC1, AC2, AC3; INST-R36, DEC-INST-04 option (a) as widened on 2026-11-26). The `Failure` path already prints `error: <message>` on standard error without a traceback and exits 1. A new module-level `VERSION_FORM` is shared with `normalize_version`, so `--version` and the lock cannot drift. The new texts are the agent's wording: `kitchen.lock has no version, or its version is not X.Y.Z (got <value>). Restore it from git history.` and `kitchen.lock has an 'options' value that is not a table. Restore it from git history.` (the tests check the `error: kitchen.lock` start and the closing sentence). The agent's choices, beyond the criteria: because `doctor` reads the lock through the same function, a lock with such a version or options is reported by `doctor` as `FAIL  kitchen.lock unreadable` with the same message (INST-R36 says "the same failure as other broken locks", which doctor already reports that way; keeping the checks out of `read_lock` would leave doctor ending in a traceback on a string `options`); a lock with no `options` key is still accepted (an absent key reads as an empty table, as before), while `null`, `[]`, a string, and a number are refused (`null` and `[]` were accepted before through `or {}`, which the CHANGELOG migration note says); JSON `null` for `version` counts as no version. `CHANGELOG.md` (a fix and a migration note) says so. `init.py` is not in `kitchen.lock`, so there is no reinstall. `guide/install.md` says only that the lock must be readable and is unchanged.
- Gaps: none.
- Test changes: none after the freeze. Before it, the plan review's critical finding (the doctor effect had no decision and no test) put the doctor behavior under Decisions with an untagged test, and its warnings logged the absent-`options` reading and the migration note; the tests review's warning (the doctor test pins behavior no criterion names) was kept, with a comment saying it is the recorded consequence, and its suggestions added `--yes` runs of one broken case per criterion.
- Why: DEC-INST-04 and INST-R36 fix the behavior; the texts, the shared pattern, the doctor consequence, the absent-`options` reading, and the `null` readings were the agent's plumbing and wording choices.
- Decided by: the delivering agent, under INST-R36 and DEC-INST-04 as decided by Ianick Noejovich.
- Recorded in: US-INST-27; `init.py`; `CHANGELOG.md`; `tests/test_init_lock_errors.py`.

### 2026-12-01 — How US-INST-25 was delivered

- Decision: In `init.py`, `cmd_update` says, when `--host` is given and differs from the installed host (the lock's `options.host`), `  kitchen.yml is not changed: `host:` in `kitchen.yml` must be set to <host> by hand (update never writes it).` once in the plan, right after the existing `host: <host>; Claude Code files: …` line (so on `--dry-run` too and before the confirmation), and once more right after `Updated Test Kitchen to <version>.` (AC1, AC2; INST-R37, DEC-INST-01 option (a)). `--host` equal to the installed host, or no `--host`, prints neither. Doctor's warning for a host that differs from the installed one now carries a two-line fix: ``Either set `host:` in kitchen.yml to <installed host> (the host the CI files are for),`` and `or switch the installed files with: <the rerun command for update --host <the other host>>` (AC4; INST-R31). The agent's choices: both texts' wording (the tests check the words the criteria name: `host:`, `kitchen.yml`, "must be set to <host>", and `update --host <host>`); a lock with no `options.host` counts as `manual`, as doctor already reads it (so `update --host github` on such a lock prints the line, and doctor warns and offers both directions); the line prints for `update --host <that host>` even when `kitchen.yml` already says that host, as AC1 is unconditional (this is doctor's second direction, so it reads "must be set to" for a setting that may be set already). `guide/install.md` (the update paragraph and the doctor line), `guide/hosts.md`, and `CHANGELOG.md` (a change and a migration note) say so. `init.py` is not in `kitchen.lock`, so there is no reinstall.
- Criteria moved: AC3 (no line without a host change) already held, so `gate red` refused it, and this ticket replaces no criterion, so the 2026-11-29 rule did not clearly cover it. Ianick Noejovich chose option (a) of three (move it to an adopted story as for US-GRD-16, keep it with a contrast test, or defer the ticket): AC3 moved to the new done story US-INST-28 (`adopted: true`), and US-INST-25 keeps `(removed 2026-12-01, moved to US-INST-28: already true, so no test can fail first)`. Its test is tagged `us_inst_28_ac1` in `tests/test_init_host_switch.py`.
- Gaps: none.
- Test changes: none after the freeze. Before it, the plan review's warnings made the decline case run under a pty (a run with no terminal stops with an error before it asks, so it never reached the "Stopped" branch) and bounded the plan of a `--yes` run by `Updated Test Kitchen to`; its suggestions added the lock-with-no-host cases and the doctor line in `guide/install.md`; the tests review's suggestions added a confirmed (`y`) run under a pty and narrowed the no-line assertion to the line's shape. Noted, not applied: the final review suggested a tighter assertion for the "set `host:`" direction and observed that the test file's docstring names DEC-INST-01 (a "revisit this seam" warning other test files share).
- Why: DEC-INST-01 and INST-R37 fix the behavior; the wording, the manual default for a lock with no host, and the unconditional line were the agent's plumbing and wording choices.
- Decided by: the delivering agent, under INST-R37, INST-R31, and DEC-INST-01 as decided by Ianick Noejovich; the move of AC3 to US-INST-28 by Ianick Noejovich.
- Recorded in: US-INST-25, US-INST-28; `init.py`; `guide/install.md`; `guide/hosts.md`; `CHANGELOG.md`; `tests/test_init_host_switch.py`.

### 2026-12-01 — How US-HOST-14 was delivered

- Decision: In `template/scripts/hosts.py`, the `SHA` pattern ends in `\Z` instead of `$` (AC1; HOST-R27, DEC-HOST-02). In Python `$` also matches just before a final newline, so `_merge_args`, the one function behind both hosts' `merge_argv`, accepted a 40-character sha followed by `"\n"`; it now raises `ValueError` before any command is built, with the existing message. A comment says why `\Z` and not `$`. `CHANGELOG.md` (a fix and a migration note) says so. The agent's choices: the single pattern change (not a second check) covers both hosts; the change request number is untouched (`_merge_args` strips it, so `"7\n"` is accepted, as HOST-R14 says); no guard change, since the guard's merge check calls `merge_argv` and so refuses a sha word ending in a newline as a consequence (not tested here: no criterion asks for it).
- Gaps: `deliver.py`'s `FULL_SHA` (`^[0-9a-f]{40}$`, the `gate merge --head` option) has the same looseness; HOST-R27 and this ticket cover only the merge command's sha check. Filed as SPK-DLV-03 (draft), listed in `EP-DLV`'s `## Open`. The final review expects `gate merge` to fail closed anyway (the gate compares the head with the host's); not tried.
- Test changes: none after the freeze. Before it, the plan review's critical finding dropped a planned test that a change request number with a trailing newline raises (it does not: the number is stripped), and its warnings dropped two untagged tests; the tests review's suggestion noted in the docstring that the empty fake-CLI log is only a guard.
- Why: DEC-HOST-02 and HOST-R27 fix the behavior; the pattern form and the scope were the agent's plumbing choices.
- Decided by: the delivering agent, under HOST-R27 and DEC-HOST-02 as decided by Ianick Noejovich.
- Recorded in: US-HOST-14, SPK-DLV-03; `template/scripts/hosts.py`; `scripts/hosts.py` (through `init.py update`); `CHANGELOG.md`; `tests/test_host_merge_sha_newline.py`.

### 2026-12-01 — How US-HOST-13 was delivered

- Decision: In `template/scripts/hosts.py`, `Host._cli_json(*args, empty_ok=False)` runs the CLI and parses its output with `_json_values`; output that is not JSON (a banner, an HTML page, a cut-off document, JSON followed by text) raises `HostError("`<cli> <args>` printed output that is not JSON")` (AC1, AC2; HOST-R26, DEC-HOST-01). The list calls (`gh pr list`, each `glab mr list` page) and the GitLab jobs call pass `empty_ok=True`, so empty output still counts as no change requests (the ticket's open question, SPK-HOST-01); `gh pr view` and `glab mr view` need exactly one JSON value, as the `json.loads` they replace did, so empty output, two documents, or a document followed by text raise. The agent's choices: the message names the command and carries none of the output (a banner or an error page never reaches a terminal or `status`'s NOTE; the existing `failed:` message already carries the CLI's own text); the two `view` calls use a second wording for output that is not a single document; `_items` stays and gains `_dicts` for already parsed values; the seam comment says "until a real glab project shows what it prints for an empty list", in words, because the installed script must not name this repository's tickets (`backlog_check.py` reads a `DEC-…` mention in an installed script as a mention that must exist in the project); a `self_test()` case covers the helper. `CHANGELOG.md` (a fix and a migration note), the module and `HostError` docstrings, say so; the installed `scripts/hosts.py` follows through `init.py update`. `guide/hosts.md` lists no host error text and is unchanged.
- Gaps: valid JSON of the wrong shape (`null`, `[]`, or a string from `gh pr view` or `glab mr view`) still ends in a traceback; HOST-R26 covers only output that is not JSON. Filed as DEC-HOST-03 (draft), listed in `EP-HOST`'s `## Open`. Noted, not applied: the final review suggested that `guide/hosts.md` say unreadable output is a host error (the CHANGELOG covers it).
- Test changes: none after the freeze. Before it, the tests review's warnings removed an imported `TestCase` that ran twice and two script-level tests that pinned behavior outside the criteria (`next` and `status` already prove their HostError handling in `tests/test_deliver.py`; the two scripts were tried by hand), and its suggestions made each test also check that the error is not the `failed:` one and that the fake CLI was called.
- Why: DEC-HOST-01 and HOST-R26 fix the behavior; the message wording, the one-document rule for `view`, the empty-output reading, and the self-test were the agent's plumbing and wording choices.
- Decided by: the delivering agent, under HOST-R26 and DEC-HOST-01 as decided by Ianick Noejovich.
- Recorded in: US-HOST-13, DEC-HOST-03; `template/scripts/hosts.py`; `scripts/hosts.py` (through `init.py update`); `CHANGELOG.md`; `tests/test_host_unreadable_output.py`.

### 2026-12-01 — How US-GRD-16 was delivered

- Decision: In `template/claude/hooks/guard.py`, the decision-log exemption holds for appending only (GRD-R34, DEC-GRD-04 option (a)). `protected(rel, lock, replace)` returns a reason naming the decision log when `replace` is true; `guard_edit` passes it for a Write call (AC3), and `guard_writes` passes it for every redirect except `>>` and `&>>`, and for every file a program names except an append (`tee -a`, `-ai`, `--append`), a metadata change, and a copy's source (AC4, AC5). Appends and Edit or MultiEdit calls go through as before. The ask is a normal, non-firm one, so the sandbox opt-in relaxes it like every other ask (the ticket says "asks" and is silent on sandbox; a test pins it). The agent's choices, beyond GRD-R34's list: `<>` (in-place read-write) counts as replacing, the fail-closed side; `touch`, `chmod`, `chown`, and `chgrp` on the log stay allowed, since they neither replace nor remove it; the source of `cp`, `install`, `rsync`, and `scp` stays allowed, since it is only read (`cp docs/decision-log.md /tmp/backup.md`), while its destination asks; `unlink`, `git rm`, `git mv`, and `find -delete` ask like `rm`; and the ask text ("the decision log, appended to freely but not replaced or removed unasked"). The guard's docstring, `CHANGELOG.md` (a change and a migration note), `guide/agents.md`, `template/CONTRIBUTING.md`, `template/playbooks/deliver.md` (step 10), and `template/claude/skills/deliver/SKILL.md` say so.
- Criteria moved: AC1 (shell appends go through) and AC2 (Edit or MultiEdit calls go through) already held, so `gate red` refused them. With Ianick Noejovich's yes (option (a) of two: apply "Criteria that already hold move to an adopted story", or defer the ticket), they moved to the new done story US-GRD-18 (`adopted: true`), and US-GRD-16 keeps placeholders `(removed 2026-12-01, moved to US-GRD-18: already true, so no test can fail first)`. The tests for them are tagged `us_grd_18_ac1` and `us_grd_18_ac2`. Replaced criteria: US-GRD-08's AC3 and US-GRD-09's AC6 are crossed out as `(removed 2026-12-01, replaced by US-GRD-16)`; `replaces: [US-GRD-08/AC3, US-GRD-09/AC6]` was added to US-GRD-16 at the claim, as the owner decided on 2026-11-26 ("A new definition retires a done ticket's criterion through replaces"). The Notes of US-GRD-16 and US-GRD-18 name those two as "US-GRD-08's AC3", since `backlog_check.py` refuses a `<ID>/AC<n>` mention of a criterion that is no longer live.
- Gaps: writes the guard does not list and cannot read go through (interpreter code naming the log, `awk -i inplace`, `sponge`, git pathspec magic such as `git restore :/docs/decision-log.md`, `git checkout -f`, `git stash`), filed as DEC-GRD-06 (draft), listed in `EP-GRD`'s `## Open`. Noted, not applied: the final review suggested a comment on the last line of `read_only_operands` (it keeps `cp x x` asking about the destination); changing the code would need a new review.
- Test changes: none after the freeze. The freeze commit changed two cases of `tests/test_guard.py` that pin what US-GRD-16 replaces: `EDIT_ALLOW` no longer lists the decision log (the list is checked with a Write call, which now asks), and `test_writes_resolve_against_the_call_cwd` expects `echo x >> decision-log.md` from `docs/` to be allowed and `echo x > decision-log.md` to ask. Before the freeze, the tests review's warnings dropped the reason assertion for calls run from inside `docs/` (every file named there is protected, so another file's reason may stand beside it) and added the `-i.bak` forms of `sed` and `perl`; its suggestions added absolute paths and `git` forms from inside `docs/`.
- Why: DEC-GRD-04 option (a) and GRD-R34 fix the behavior; the writers that ask or do not beyond the list, the operator readings, and the wording were the agent's plumbing and wording choices, each on the side of asking except the two that only read or change metadata.
- Decided by: the delivering agent, under GRD-R34 and DEC-GRD-04 as decided by Ianick Noejovich; the move of AC1 and AC2 to US-GRD-18 by Ianick Noejovich.
- Recorded in: US-GRD-16, US-GRD-18, US-GRD-08, US-GRD-09, DEC-GRD-06; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py`, `CONTRIBUTING.md`, `playbooks/deliver.md`, `.claude/skills/deliver/SKILL.md` (through `init.py update`); `CHANGELOG.md`; `guide/agents.md`; `template/CONTRIBUTING.md`; `template/playbooks/deliver.md`; `template/claude/skills/deliver/SKILL.md`; `tests/test_guard_decision_log.py`; `tests/test_guard.py`.

### 2026-11-30 — How US-GRD-15 was delivered

- Decision: In `template/claude/hooks/guard.py`, `guard_host` denies a written `gh api` or `glab api` call that `protection_api` finds to change branch protection or rulesets, after the merge-endpoint denial and before the generic ask, so sandbox mode never relaxes it (AC1 to AC6; GRD-R35, DEC-GRD-04 option (a)). A read of the same address (no method other than GET, no fields, no input) stays allowed (US-GRD-06/AC1). The agent's choices: each word of the call is read as an address, cut at the first `?` or `#`, URL-decoded until stable (at most four rounds), stripped of an `https://host` prefix, leading `/`, and a leading `api/v3/` or `api/v4/`, and matched at its start, case-insensitively, both as written and with `.` and `..` segments collapsed (AC6's spellings and a few more on the fail-closed side: case, dot segments, double encoding, a fragment, a GitHub Enterprise address); the GitHub patterns apply to `gh` and the GitLab pattern to `glab`; a branch name or GitLab project is `.+`, because it may hold slashes; the six mutation names are matched with word boundaries in the call text and only when the call's address is `graphql` (or `api/graphql`), so an issue comment that mentions one still asks; GitLab graphql is not matched. The denial text ("writes branch protection or rulesets … denied even in sandbox mode (GRD-R35). Change them yourself, outside the agent.") is the agent's wording. `CHANGELOG.md` (a change and a migration note), the guard's docstring, `guide/agents.md`, and `template/CONTRIBUTING.md` (installed to `CONTRIBUTING.md`) say so.
- Gaps: addresses GRD-R35 does not list and that were not checked against the hosts (GitHub `/repositories/<id>/…` routes, GitLab graphql, a host under a path prefix, such as `https://example.com/gitlab/api/v4/…`) are filed as SPK-GRD-01 (draft), listed in `EP-GRD`'s `## Open`. Organization rulesets and GitLab group protected branches stay as the ticket records them (not decided).
- Test changes: none after the freeze. Before it, the plan review's warnings added the matching-rule cases (case, dot segments, double encoding, fragment, Enterprise address), the call-only-in-graphql case, and the documents to update; the tests review's warnings added the method after the address, quoted and chained shapes, variable and multi-line mutations, an encoded GitLab branch, and removed two pins GRD-R35 does not define (the `gh`/`glab` split and the reads of the extra spellings).
- Noted, not applied: one test (`test_writes_to_other_addresses_keep_asking`) carries no criterion tag; it keeps the fix narrow (`…/protection-x`, a merge-request write, the `repository/branches` denial) and passes before the fix too.
- Why: DEC-GRD-04 option (a) and GRD-R35 fix the behavior; the address reading, the graphql condition, and the wording were the agent's plumbing and wording choices, each on the side of denying.
- Decided by: the delivering agent, under GRD-R35 and DEC-GRD-04 as decided by Ianick Noejovich.
- Recorded in: US-GRD-15, SPK-GRD-01; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py` (through `init.py update`); `CHANGELOG.md`; `guide/agents.md`; `template/CONTRIBUTING.md`; `CONTRIBUTING.md` (through `init.py update`); `tests/test_guard_protection_api.py`.

### 2026-11-30 — How this project verifies a delivery

- Decision: `kitchen.yml` sets `verify:` for this repository. After a merge, the delivering agent installs the updated `main` from this checkout into an empty throwaway git repository (`init.py install --source . --yes` with explicit `--tests`, `--code`, and `--test-command`, since an empty project gives nothing to guess from), runs `init.py doctor` there and expects 0 failed, tries the change in that install (for a guard change, a PreToolUse payload with a command from the criteria piped into the installed `.claude/hooks/guard.py`, with `KITCHEN_GUARD_SANDBOX` unset; for an install or script change, the changed command), and runs `init.py update --source . --dry-run` here, expecting no file added or updated.
- Why: this project ships `init.py` and `template/`, not a site, so "after deploy" means what a project receives from an install. Until now every delivery reported "not verified after deploy". The dry run catches a root install left out of step with `template/`, which `AGENTS.md` says changes only through `init.py update`. The probe unsets `KITCHEN_GUARD_SANDBOX` because the per-machine sandbox opt-in turns every ask into an allow, which would make every probe pass.
- Checked before writing: on `main` after US-GRD-14, the install and `doctor` passed (0 failed, 2 warnings for the empty project), the installed guard denied a `deleteRef` graphql call and asked for `echo x > kitchen.yml` and `cd - && echo x > kitchen.yml` with the sandbox unset (and allowed both with it set), and the dry run planned no change.
- Decided by: Ianick Noejovich (a project setting; no ticket, since it changes no product behavior: `playbooks/deliver.md`, "Other changes").
- Recorded in: `kitchen.yml`; this entry.

### 2026-11-30 — How US-GRD-14 was delivered

- Decision: In `template/claude/hooks/guard.py`, a new `guard_unseen` (called per command from `guard_bash`, so it runs in every project with or without a lock, and for nested commands) asks before `git apply`, `patch`, and `git reset --hard` (AC1; GRD-R33, DEC-GRD-04 option (a)). `git apply` with `--check`, `--stat`, or `--numstat` and without `--apply`, and `patch --dry-run`, stay allowed; `--apply` added to them asks (AC2). The agent's choices, tried against git 2.39 and GNU patch 2.7.6: the ask text ("... may change protected files through a patch or the history, which the guard cannot read; a person approves it."); abbreviations of `--apply` (from `--ap`) and `--hard` (from `--h`) count, because git runs them, while an abbreviated `--check` or `--stat` is not recognized, so it asks; option scanning stops at a bare `--` and skips the value of a value-taking option (`git apply -- --check` and `patch -i --dry-run` name files and ask); `--summary` asks (ticket Notes); the ask is a normal, non-firm one, so the sandbox opt-in relaxes it like every other ask. The final review's critical finding: `--no-stat`, `--no-check`, and `--no-numstat` (and their abbreviations) turn the read-only option off again, and `git apply --stat --no-stat` writes, so any such negation asks. This reads against AC2's literal wording ("with `--check`, `--stat`, or `--numstat` and without `--apply`") and the ticket Notes name only `--apply`; the agent chose the safe side and did not change the ticket. Other `--no-` options (`--no-add`) stay allowed. `patch --dry-run -o <file>` still writes `<file>`; a protected one asks through the existing path rule, and AC2 allows the form otherwise. `CHANGELOG.md` (a change and a migration note), the guard's docstring, and `guide/agents.md` say so.
- Gaps: none. For the owner: AC2's text and Notes could name the negated forms; no ticket filed, since the behavior is the safe side of the criterion.
- Test changes: none changed after the freeze; five cases were added to `tests/test_guard_unseen_writes.py` after it, from the final review's critical finding (four negated forms that must ask, and `--check --no-add`, which stays allowed). Before the freeze, the plan and tests reviews added the abbreviation, `--` and value-option, pipeline, chain, after-file `--apply`, and sandbox cases.
- Noted, not applied: two tests carry no criterion tag (`test_other_commands_do_not_ask_with_this_reason` and the sandbox test); they are deliberate non-criterion guards, and renaming them would change reviewed tests.
- Why: DEC-GRD-04 option (a) and GRD-R33 fix the behavior; the rest are plumbing and wording choices.
- Decided by: the delivering agent, under GRD-R33 and DEC-GRD-04 as decided by Ianick Noejovich.
- Recorded in: US-GRD-14; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py` (through `init.py update`); `CHANGELOG.md`; `guide/agents.md`; `tests/test_guard_unseen_writes.py`.

### 2026-11-30 — How US-GRD-13 was delivered

- Decision: In `template/claude/hooks/guard.py`, `MERGE_API` gained `deleteRef\b` (case-insensitive, with a word boundary like its neighbours), so a written `gh api` call with the `deleteRef` mutation is denied, sandbox mode included (AC1, AC2; GRD-R28, DEC-GRD-03 option (a)). `updatePullRequestBranch`, other graphql mutations, and a mutation passed from a file still ask (US-GRD-06/AC4). The denial text now reads "merges, moves, or deletes a branch (a merge endpoint, a ref or its deletion, or a commit to a branch)", so a deleteRef denial says what was blocked (the plan review's warning; the agent's wording, since no criterion fixes the text). The docstring and `CHANGELOG.md` (a change and a migration note) say so.
- Gaps: none. Noted, not applied: the final review suggested that the comment above `MERGE_API` still says "merge or move a branch" (the inline comment on the new entry explains it; changing the comment would change reviewed code) and that no test pins the new denial wording (the tests are frozen; the tests assert the decision only).
- Test changes: none after the freeze. Before it, the tests review's suggestions added aliased, multi-mutation, `--field`, double-quoted, `-X POST -R`, and chained-command cases and a `deleteRefFoo` case that still asks; its warning on the untagged guard test (`updatePullRequestBranch`, a file-passed mutation, and other mutations still ask) was kept untagged, since no criterion of this ticket covers the second clause of GRD-R28.
- Why: DEC-GRD-03 option (a) fixes the behavior; the pattern's boundary and the denial wording were the agent's plumbing and wording choices.
- Decided by: the delivering agent, under GRD-R28 and DEC-GRD-03 as decided by Ianick Noejovich.
- Recorded in: US-GRD-13; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py` (through `init.py update`); `CHANGELOG.md`; `tests/test_guard_graphql_deleteref.py`.

### 2026-11-30 — How US-GRD-12 was delivered

- Decision: In `template/claude/hooks/guard.py`, `guard_git` asks as a git setting change only when the word at `git_subcommand()`'s index is `config` (AC1, AC2; GRD-R27, DEC-GRD-02 option (a)). A `config` file or folder name, or the value of a global option such as `-C` or `--git-dir`, no longer asks with that reason; the read forms and the arguments are now taken from after the subcommand. A command with no subcommand (`git --version`) is not checked. The `-c`/`--config-env`, `GIT_*`, and alias asks are unchanged. `CHANGELOG.md` has a change and a migration note.
- Gaps: none. Noted, not applied: the final review observed that `GIT_VALUE_OPTIONS` (not changed here) lists `--exec-path` and `--list-cmds` as taking a separate value, so `git --exec-path config core.sshCommand x` no longer asks. Real git (2.39.5, tried here) prints the path and exits on a bare `--exec-path` and runs nothing, so the command writes no setting; no change made.
- Test changes: none after the freeze. Before it, the plan review's suggestions added the `--git-dir=config`, `--work-tree config`, and `git --no-pager log -- config` cases; the tests review's suggestions added stacked-global-option cases and marked `--git-dir=config` as a case that already holds (a regression guard).
- Why: DEC-GRD-02 option (a) fixes the behavior; the placement of the comment and the handling of no subcommand were the agent's plumbing choices.
- Decided by: the delivering agent, under GRD-R27 and DEC-GRD-02 as decided by Ianick Noejovich.
- Recorded in: US-GRD-12; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py` (through `init.py update`); `CHANGELOG.md`; `tests/test_guard_git_config.py`.

### 2026-11-30 — How US-GRD-11 was delivered

- Decision: In `template/claude/hooks/guard.py` the lexer marks `Cmd.sub` on commands inside `( )` or `{ }` (a depth count, never below zero), in a pipeline (`|` and `|&`, not `||`), followed by `&`, in a `-c` script, and in a `$(…)`, backtick, or `<(…)` text. `guard_writes` sets the folder to unknown after `cd -`, `popd`, and any `cd` or `pushd` marked `sub`, and it stays unknown after a later plain `cd`; later writes ask with the existing "known only at run time" text (AC1 to AC5). A `$(…)` text is now kept with the command that owns it (`Cmd.subs`) and read right after it, where it used to be read after every command, so a `cd` in a substitution comes before the writes that follow its owner. A background `&` and a `<(…)` text count as scoped too, which GRD-R32 does not list but its "cannot follow" reading covers (the agent's choice; both only make the guard ask more). `eval` and `find -exec` are unchanged. The guard's docstring and `CHANGELOG.md` (a change and a migration note) say so.
- Gaps: none.
- Test changes: none after the freeze. Before it, the tests review's warning added backtick and `$(…)` cases that write `notes.txt`, because the `kitchen.yml` cases already asked at red, and its suggestion added a `-c` script without a `cd` that stays allowed. Its suggestion on `a || cd /tmp && echo x > notes.txt` was kept: the plan review asked for it, to pin that `||` is no pipeline.
- Why: DEC-GRD-01 option (a), widened on 2026-11-26 (GRD-R32), fixes the behavior; the lexer marking, the order of substitutions, `|&`, `&`, and `<(…)` were the agent's plumbing choices.
- Decided by: the delivering agent, under GRD-R32 as decided by Ianick Noejovich.
- Recorded in: US-GRD-11; `template/claude/hooks/guard.py`; `.claude/hooks/guard.py` (through `init.py update`); `CHANGELOG.md`; `tests/test_guard_cd.py`.

### 2026-11-30 — How US-DLV-41 was delivered

- Decision: `deliver.py gate pr` reads, at `--head`, each criterion the delivered ticket lists under `replaces:`. One still live fails with `FAIL <done ID>/AC<n> is replaced but still live: cross it out as (removed YYYY-MM-DD, replaced by <ID>)` (AC2); one crossed out any other way fails with `FAIL <done ID>/AC<n> is crossed out but not as replaced by <ID>: cross it out as (removed YYYY-MM-DD, replaced by <ID>)` (AC1, per "gate pr reads replaced criteria strictly"). "Crossed out" is what `backlog_check.py`'s removed-criterion pattern accepts, so a placeholder with a malformed date counts as live in both tools. An entry that is not a criterion reference, or names a ticket or criterion missing at `--head`, is skipped by the gate and left to `backlog_check.py`, which reports it (US-DEF-33); the gate never crashes on it. `template/playbooks/deliver.md` (step 10, "Replaced criteria"), `template/CONTRIBUTING.md` (the enforcement table), and `guide/concepts.md` (the gates table) now name the check.
- Gaps: `deliver.py context` does not list the tickets named in `replaces:` (found while planning US-DEF-33; no criterion of US-DLV-41 asks for it), filed as DEC-DLV-04 (draft).
- Test changes: none after the freeze. Before it, the tests review moved the unresolvable-entry test back to untagged plumbing (the second review: it cannot fail first and no criterion requires it) and added a prefix case (`US-PAY-990`) and a malformed-date case to AC1's refusal.
- Noted, not applied: the final review suggested that an empty criterion line (`- AC1:`) or a duplicated criterion number could get the "crossed out" message rather than "still live"; `backlog_check.py` already reports both as errors, so the message only matters for a ticket that is already invalid.
- Why: DLV-R51 and "gate pr reads replaced criteria strictly" fix the behavior; the message wording, the skip of unresolvable entries, and the shared meaning of "crossed out" were the agent's plumbing and wording choices.
- Decided by: the delivering agent, under DLV-R51 and AC1 as decided by Ianick Noejovich.
- Recorded in: US-DLV-41, DEC-DLV-04; `template/scripts/deliver.py`; `template/playbooks/deliver.md`; `template/CONTRIBUTING.md`; `guide/concepts.md`.

### 2026-11-30 — gate pr reads replaced criteria strictly

- Decision: US-DLV-41/AC1 is read strictly. `deliver.py gate pr` passes a replaced criterion only when it is `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` at `--head`, with `<ID>` the delivered ticket's own ID; one crossed out naming another ticket, or giving another reason, fails. AC1's wording was changed to say so, with the exact FAIL text.
- Why: AC1 as first written already held (the gate refused nothing for `replaces:`), so its tests could not fail first and `gate red` refused them. The strict reading keeps the "own ID" clause approved at refinement on 2026-11-26 and makes the done ticket's record name the ticket that replaced the criterion, as DLV-R51's first clause asks. Accepted against: a second refusal the criterion did not word before, which could refuse a placeholder written by hand with another reason.
- Decided by: Ianick Noejovich (option (a) of three: read AC1 strictly, remove AC1 and file the other-ID case as a decision, defer), and the AC1 wording on the same day.
- Recorded in: US-DLV-41.

### 2026-11-30 — How US-DLV-40 was delivered

- Decision: `deliver.py pr-body` refuses an epic before building anything (`FAIL <ID> is an epic: an epic is not delivered; deliver its tickets`, exit 1), and prints `None. Spike <ID>: <title>.` for a spike and `None. Decides <ID>: <title>.` for a decision, with a Plan of `None.`. The title after the prefix and the colon in the decision line are the agent's wording; the tests check only the prefixes the criteria name (the tests review's warning). The ticket's Notes listed US-DLV-04's AC2, AC3, and AC4 for `replaces:`; the claim added the field (owner's yes in the entry closing DEC-DEF-04) and the capture crossed them out. AC4 and AC5 moved to US-DLV-44 ("Criteria that already hold move to an adopted story").
- Test changes: `tests/test_deliver.py`'s `test_pr_body` expected the replaced `None. Delivers SPK-PAY-01 Probe.`; it now expects the `None. Spike SPK-PAY-01: ` prefix (changed in the freeze commit).
- Noted, not applied: the final review suggested naming the decision type explicitly in `cmd_pr_body` rather than letting every non-spike reach the `Decides` line. Today only a decision can reach it (the five types are fixed in `backlog_check.py`, and the epic is refused first); a new type would be a change to the backlog format, where this branch would be revisited.
- Why: DLV-R50 and "pr-body prints the playbook's Ticket line per type" fix the behavior; the rest are wording and plumbing choices.
- Decided by: the delivering agent, under DLV-R50 as decided by Ianick Noejovich.
- Recorded in: US-DLV-40, US-DLV-04, US-DLV-44; `template/scripts/deliver.py`.

### 2026-11-29 — Criteria that already hold move to an adopted story

- Decision: When a ticket that replaces criteria of a done ticket keeps the part that stays true (decision log, "New tickets leave out criteria that are already true") and that part already holds, so no test can fail first and `gate red` refuses it, the part moves to a new done story marked `adopted: true`, and the replacing ticket keeps placeholders. First applied to US-DLV-40: its AC4 and AC5 moved to US-DLV-44.
- Why: `gate red` needs a failing test for every live criterion, and weakening it for carried-over criteria would open a loophole in tests-first; leaving the replaced criteria live would keep a contradiction (an epic skeleton promised and refused). `adopted` is how the backlog records behavior that predates it, which this does (US-DLV-04 is adopted). Accepted against: "adopted" now also covers a criterion written after the backlog existed, for behavior that predates it.
- Decided by: Ianick Noejovich (option (a) of four: adopted story, teach `gate red`, leave the old criteria live, defer).
- Recorded in: US-DLV-40, US-DLV-44.

### 2026-11-29 — How US-DLV-39 was delivered

- Decision: `deliver.py release-notes` drops tickets marked `adopted: true` from the done list before any path chooses (slice, since the last tag, no tag), so all four criteria come from one filter; `adopted` is read with `is True`, as elsewhere in the scripts. `guide/workflow.md` says adopted tickets are always left out. The ticket's Notes listed US-DLV-21/AC1, AC3, AC4 "to become a `replaces:` field once US-DEF-33 is delivered" (owner's yes in the entry closing DEC-DEF-04); US-DEF-33 being done, the claim commit added the field and the capture crossed the three criteria out in US-DLV-21, the one edit a done ticket allows. The leftover local branch `us-dlv-39-…` (no commits of its own, never pushed, no change request) was moved to the default branch's tip and reused.
- Test changes: the frozen test file's docstring named the decided DEC by ID, which `backlog_check.py` reads as an open-decision seam ("is decided; revisit this seam"); it now cites the decision-log entry. No assertion changed.
- Code comment: the shipped script cites the requirement and the decision-log title, never a decision ID, because projects whose code globs cover the installed scripts check that every decision ID mentioned exists (the first final review's CRITICAL).
- Noted, not applied: the `release-notes` line in `template/AGENTS.md.tmpl`'s command list ("markdown from done stories") does not say adopted tickets are left out; it is a one-line summary and stays true of what is printed, and changing it would touch the installed `AGENTS.md`, which asks the person.
- Why: DLV-R49 and "Release notes leave out adopted tickets" fix the behavior; the rest are the agent's plumbing and wording choices.
- Decided by: the delivering agent, under DLV-R49 as decided by Ianick Noejovich.
- Recorded in: US-DLV-39, US-DLV-21; `template/scripts/deliver.py`; `guide/workflow.md`.

### 2026-11-29 — How delivery words waiting for reviews

- Decision: TASK-DLV-05 wrote DLV-R61 and DLV-R64 into `template/playbooks/deliver.md` (installed into `playbooks/deliver.md` by `init.py update`): a paragraph at the end of "Reviews" says to wait for each review's report before the next step, what may and may not be done meanwhile, and why (AC1); step 6 item 3 reruns `gate red` and the tests review until no CRITICAL finding is left, before the supervised approval and the freeze commit, saying a wrong fix is hard to undo once frozen (AC2); step 6's "Done when" row says no CRITICAL finding of the tests review is left (AC3). Steps 6 and 9 now point to "Reviews" as step 4 does, so the wait rule is seen from every review (the plan review's suggestion). No gaps were filed and no tests changed (an untestable task, DLV-R37).
- Why: DLV-R61 and DLV-R64 fix what the text must say ("Delivery waits for each review's report", "The tests review reruns until no CRITICAL is left"); the exact words were the agent's to choose.
- Decided by: the delivering agent (wording only), under the requirements as decided by Ianick Noejovich.
- Recorded in: TASK-DLV-05; `template/playbooks/deliver.md`.

### 2026-11-28 — How delivery words the questioning rules

- Decision: TASK-DLV-04 wrote DLV-R62, DLV-R63, and DLV-R65 into `template/playbooks/deliver.md` (installed into `playbooks/deliver.md` by `init.py update`): a "Ground rules" bullet, "Check open decisions before deciding yourself", for self-decided items in every variant and at any step (AC12); in step 3, a block pointing every question of the round to define's "Check open decisions before recommending" and to "Decision format"'s lettered option and its three named rules, with how they fit the round (AC5), and an open-DEC check under "You decide, then log" (AC7); the DEC option format at step 10's "Gaps" and in the "Spikes" follow-ups (AC8); "a DEC option to choose, or any answer to an open DEC's question, listed or not" in "Stop and ask" (AC10); and three "How to stop" bullets (AC11). Following the ticket's Notes, step 3 also lists the real choices of a criterion that depends on a ticket that isn't `done` (wait for that ticket, split the criterion out, or a stated reading), and step 10 says proposals are optional and labeled. No gaps were filed and no tests changed (an untestable task, DLV-R37).
- Noted, not applied: the final review suggested naming what "the brief's headings" means in step 3, since define never uses that term. The words come from AC5 as written, and the template they refer to sits next to the rules step 3 names; the wording can be tightened by any later change to step 3.
- Why: DLV-R62, DLV-R63, and DLV-R65 fix what the text must say; its exact words were the agent's to choose.
- Decided by: the delivering agent (wording only), under the requirements as decided by Ianick Noejovich.
- Recorded in: TASK-DLV-04; `template/playbooks/deliver.md`.

### 2026-11-28 — How define words the wider open-DEC rule

- Decision: TASK-DEF-08 widened the "Check open decisions before recommending" bullet in define's "Questioning" (`template/playbooks/define.md`, installed into `playbooks/define.md` by `init.py update`). It keeps the bullet's name and the search of the decision log and the open DECs, and now says to present an option that matches an open DEC's option, "or otherwise answers an open DEC's question", as that DEC. The reason keeps its first clause and adds that an answer the DEC does not list settles it just as silently once the person accepts it as an ordinary choice, as the refinement note asked. The wording follows DEF-R52; no other text changed. No gaps were filed and no tests changed (an untestable task, DLV-R37).
- Why: DEF-R52 fixes what the bullet must say ("An answer to an open DEC's question counts as that DEC"); the exact words were the agent's to choose. Keeping the name keeps TASK-DLV-04/AC5's pointer valid.
- Decided by: the delivering agent (wording only), under DEF-R52 as decided by Ianick Noejovich.
- Recorded in: TASK-DEF-08; `template/playbooks/define.md`.

### 2026-11-27 — TASK-DLV-04, TASK-DLV-05, and TASK-DEF-08 are ready

- Decision: TASK-DLV-04, TASK-DLV-05, and TASK-DEF-08 passed refinement and are `ready`, refined 2026-11-27, owned by Ianick Noejovich. TASK-DLV-04 needed seven ticket-mode reviews; TASK-DLV-05 and TASK-DEF-08 three each. No review found a CRITICAL; every WARNING was settled with the owner (decision log, "How the refinement reviews of TASK-DLV-04, TASK-DLV-05, and TASK-DEF-08 were settled"), and the last reviews' suggestions are noted on the tickets for the delivering agent. TASK-DLV-04 waits for TASK-DEF-08 (`blocked_by`).
- Why: The owner asked to refine TASK-DLV-04 and TASK-DLV-05 once TASK-DEF-06 had written the questioning rules into define; TASK-DEF-08 was added because DEF-R52 widens define's rule, which TASK-DLV-04 points to, and a done ticket is never rewritten. The owner approved marking them ready once a review came back with no CRITICAL and no WARNING, and set the stop rule recorded on TASK-DLV-04.
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-04, TASK-DLV-05, TASK-DEF-08.

### 2026-11-27 — How the refinement reviews of TASK-DLV-04, TASK-DLV-05, and TASK-DEF-08 were settled

- Decision: The ticket-mode reviews found no CRITICAL. TASK-DLV-04's two warnings: AC6 is replaced by AC11 (the rules apply to every option a "Stop and ask" question offers; a question with no options, such as a location, a credential, or an approval, needs only the open-DEC check), and AC9 makes the "Hotfix stories" variant keep the open-DEC check for self-decided items, a match being a stop. Suggestions taken: TASK-DLV-04/AC5 names "each option lettered, with one For and one Against line" (a wording fix); AC10 adds an answer to an open DEC's question to the "Stop and ask" list; TASK-DEF-08/AC1 also keeps the search before recommending, so DEF-R52 is covered in full (a wording fix); TASK-DLV-05/AC3 brings step 6's "Done when" row in line with DLV-R64. AC5 keeps excluding define's round size. TASK-DLV-05's suggestions to define "read-only checks" and to forbid drafts outside the repository are left out, since they would change DLV-R61. At the re-review, two more warnings on TASK-DLV-04 were settled: AC9 is replaced by AC12, which puts the open-DEC check for self-decided items in "Ground rules" for every variant (hotfix stories, spikes, decisions, other changes), a match outside step 3 being a stop; and AC5 says only the bullet, the lettered option with its For and Against lines, and the three rules under the template apply, not the Defer option or the brief's headings. Also taken: AC11 keeps the re-evaluation rule for a stop question with no options (edited in place, never committed); TASK-DEF-08/AC1 keeps the bullet's name, which TASK-DLV-04/AC5 points to; TASK-DLV-05/AC2 ends the rerun before the supervised tests approval too; Notes say why US-DLV-24/AC3 and US-DLV-25/AC3 (done) need no `replaces:`. Left as it is: `--refine` keeps listing TASK-DEF-06 for citing DEF-R49, the existing behavior for done tickets citing superseded requirements. At the third review, AC5 says a question that only confirms how to read a criterion lists each reasonable reading as a lettered option with For and Against lines (the no-options case stays for stops only, keeping "Delivery's questions and self-decided items follow define's rules"), and names define's three rules by their titles; AC12 is limited to the kinds of item step 3 lists, as DLV-R63 says; AC8 puts the agent's proposals in the same format; AC7 keeps only the step-3 part and points to "Ground rules". AC5, AC7, AC8, and AC12 were edited in place, never having been committed. At the fourth review, AC12 makes a match a stop only after step 3 or in a variant that skips step 3, as AC7 and DLV-R63 say (a match found while planning waits for the questions round); AC5 gives a question that is an open DEC that DEC's full decision round, Defer included, so a DEC is decided the same way wherever it comes up, keeps the recommended option first, and counts the template's "**Recommendation:**" line among the headings that do not apply; AC10 puts the wider case in the same bullet. These edits were made in place, never having been committed. At the fifth review, AC11 makes a stop question follow step 3's questions-round rules as a whole (readings as options, an open DEC's full round), limits the no-options case to questions with nothing to choose between, and names define's bullet so the decision-log search is included; the Notes say the final review checks AC5's parts one by one. AC11 was edited in place, never having been committed. At the sixth review, AC5 says define's round size never applies in delivery, while the rest of the template applies only to a question that is an open DEC; DLV-R65 and AC8 also cover the DECs a spike files as follow-ups (edited in place, never committed); AC11 says a yes on a drafted change to `docs/`, criteria, or open questions is a choice between the draft and leaving things as they are, an approval being only the supervised approval of a reviewed plan or tests. The owner also set a stop rule: after the next review, new readings of the same wording raised without a CRITICAL are noted on TASK-DLV-04 for the delivering agent and its diff review, while anything new in substance still goes to the owner.
- Why: Forcing options onto a question that has none would make the agent invent them; a hotfix skips step 3, where the check lives, so without a rule every lane reads (first AC9 for hotfixes, then AC12 for all variants) a lane that skips it could decide a DEC silently; restating the whole template would put a Defer option on every one-line question, against "Delivery points to define's named questioning rules".
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-04, TASK-DLV-05, TASK-DEF-08.

### 2026-11-27 — The tests review reruns until no CRITICAL is left

- Decision: In delivery step 6, after fixing what the tests review finds, the agent runs `gate red` and the tests review again until no CRITICAL finding is left, before the freeze commit (DLV-R64, added to TASK-DLV-05 as AC2).
- Why: In the US-GRD-17 delivery (2026-11-27) the tests review found 2 CRITICAL issues, which were fixed and frozen without a second review; steps 4 and 9 already rerun their reviews until no CRITICAL is left, and a wrong fix to a test is hard to undo once frozen. It joins TASK-DLV-05, which already covers review discipline in the same file, rather than a ticket of its own.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R64; TASK-DLV-05.

### 2026-11-27 — Delivery opens new DECs in the DEC format

- Decision: Wherever delivery files a new DEC (step 10's gaps, and a spike's follow-ups), each option is in the DEC format DEF-R51 checks (`- (x) …` with a For and an Against line), its options still coming only from what `docs/` records, otherwise "None recorded" (DLV-R65, TASK-DLV-04/AC8; the spike's follow-ups were added at the sixth refinement review).
- Why: TASK-DEF-06's final review found that step 10 never mentions the format, so a DEC delivery opens with recorded options would fail the check US-DEF-35 added. The owner chose to state it in step 10 over relying on `backlog_check.py` at the end of the same step, which was the recommendation, so the agent gets it right the first time instead of by failing.
- Decided by: Ianick Noejovich (over the recommendation to leave it to the check).
- Recorded in: DLV-R65; TASK-DLV-04.

### 2026-11-27 — Stop-and-ask questions follow the questioning rules

- Decision: Every question delivery asks the person under "Stop and ask", not only in step 3's questions round, follows the rules on open DECs and on evaluating options (DLV-R62, superseding DLV-R59; TASK-DLV-04/AC11, which replaced AC6 at the refinement review: every option a stop offers is evaluated, and a stop with no options needs only the open-DEC check). A hotfix still skips step 3 (DLV-R37), but its stops follow the rules.
- Why: Stops are where DEC options and unsettled behavior reach the person in the middle of a delivery; leaving them out would present those choices without For and Against lines or a compared recommendation, against the aim that every option in a decision round is evaluated.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R62; TASK-DLV-04.

### 2026-11-27 — An answer to an open DEC's question counts as that DEC

- Decision: An option that matches an open DEC's option, or otherwise answers an open DEC's question, is presented as that DEC, in define's decision rounds (DEF-R52, superseding DEF-R49; new task TASK-DEF-08) and in delivery's self-decided items (DLV-R63, superseding DLV-R60; TASK-DLV-04/AC7). TASK-DEF-06/AC3 (done) stays true under the wider rule, so nothing is replaced.
- Why: The last review of TASK-DLV-04 asked whether "matches an open DEC's option" covers an answer the DEC does not list. Accepting such an answer as an ordinary choice settles the DEC silently, the failure DEF-R49 was written to prevent. The owner chose to widen the rule over the recommendation to keep the literal reading and note the gap.
- Decided by: Ianick Noejovich (over the recommendation to keep the literal reading).
- Recorded in: DEF-R52, DLV-R63; TASK-DEF-08, TASK-DLV-04.

### 2026-11-27 — Self-decided items are checked whenever they come up

- Decision: The open-DEC check before the agent decides an item itself applies whenever such an item comes up, not only at step 3; a match found after step 3 is a stop under "Stop and ask", which already lists "a DEC option to choose" (DLV-R63; TASK-DLV-04/AC7).
- Why: Names, plumbing, and wording are mostly decided during implementation, after step 3; checking only at step 3 would leave the 2026-11-26 failure open through a later door.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R63; TASK-DLV-04.

### 2026-11-27 — Delivery points to define's named questioning rules

- Decision: Delivery step 3 points to define's "Check open decisions before recommending" and to "Decision format"'s option shape with the three rules under its template, says they apply to every question, and says define's round size and its table of small sub-questions do not apply (TASK-DLV-04/AC5, replacing AC3, which pointed to whole sections).
- Why: The last review of TASK-DLV-04 found that pointing to whole sections pulled in rules that conflict with step 3 (about three questions per round; a table with no options). The first recommendation was to restate the rules in step 3; re-evaluated when the owner asked what was wrong with pointing, it lost to naming the rules: `deliver.md` already points to define's decision format in its hand-off, and DEF-R52 changes define's text again, which a copy would have to follow in two files.
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-04.

### 2026-11-27 — How backlog_check.py reads and reports the DEC format

- Decision: US-DEF-35 checks DEF-R51 in `backlog_check.py` (`_dec_format`, run as each DEC is read). Readings within the criteria's words: every status but `done` and `deferred` counts as open, an invalid one included (it is also reported on its own), so a bad status never skips the check; "exactly `## Outcome`" ignores trailing spaces and Windows line endings, as `kitchen_lib.section` does, while `### Outcome` and `## Outcomes` do not count; an option is `- (<a-z>)` at the start of a line followed by a space or the end of the line. The error texts: "`<DEC>`: option (`<x>`) under ## Options has no `` `For:` `` [or `` `Against:` ``] line (DEF-R51)", "`<DEC>`: an open decision records an outcome: remove `## Outcome`, or set status done or deferred once decided (DEF-R51)", and "`<DEC>`: the decision has no outcome (status `<status>`): add `## Outcome` (DEF-R51)". `template/CONTRIBUTING.md`'s enforcement table and `CHANGELOG.md` (Added, and a migration note) name the check. AC3 forced an `## Outcome` onto five done or deferred DEC fixtures, four in `tests/test_backlog_check.py` and one in `tests/test_deliver.py`, in the freeze commit; no assertion changed. Fenced code blocks inside a DEC are not skipped (final review suggestion): no DEC quotes one today, so it was noted, not filed.
- Why: The criteria fix the rules; these choices fill only what they leave to the implementation, and failing closed on an unknown status matches "not `done` or `deferred`". Reviews added tests for the end of `## Options`, near-miss headings on decided DECs, the one-letter marker, and the line-start rule.
- Decided by: the delivering agent.
- Recorded in: `template/scripts/backlog_check.py`; `tests/test_def_dec_format.py`; US-DEF-35's delivery record.

### 2026-11-27 — How the define skill words its one-file-per-call reading

- Decision: TASK-DEF-05 rewrites the define skill's opening (`template/claude/skills/define/SKILL.md`, and its installed copy through `init.py update`) to "Read it in full first, then `backlog/README.md` and `AGENTS.md`, with the file-read tool, one file per call, never combined with other commands in one shell call", followed by the reason: a combined call can overflow into a saved file that is then read a second time (DLV-R54). The two files keep the order DLV-R54 lists them in; no order between them is required. `CHANGELOG.md` gets a line under Unreleased, Changed. The `/deliver` skill's half of DLV-R54 stays with TASK-DLV-03.
- Why: The criterion's words are used as they are so the skill and DLV-R54 read the same; the reason is the overflow measured on the US-DLV-38 run (TASK-DLV-03, Notes), so the next reader knows why the rule exists. The plan review's suggestion not to require an order between the two files was applied.
- Decided by: the delivering agent (wording left to the implementation).
- Recorded in: `template/claude/skills/define/SKILL.md`; `CHANGELOG.md`; TASK-DEF-05's delivery record.

### 2026-11-27 — The guard's hand-back line for subagent calls

- Decision: A subagent's deny (GRD-R36, US-GRD-17) is the ask's reasons, deduplicated and in the ask's order (force-push reasons first), followed by one last line: "This call came from a subagent, where the guard can't ask the person; hand this step back to the main session, which runs it and the person is asked there." The rule sits in `finish()` after the sandbox opt-in, read from `agent_id` by `is_subagent()` as "How the guard reads agent_id" says. Documented in the guard's docstring, `template/CONTRIBUTING.md` (the root copy through `init.py update`), `guide/agents.md`, and `CHANGELOG.md` (a change and a migration note).
- Why: AC2 requires the deny to keep every reason the ask gives and tell the subagent to hand the step back; putting the reasons first keeps them identical to what the main session's ask shows, and a fixed last line lets the subagent and the tests find the hand-back. The wording names the subagent, the reason (the guard can't ask the person there), and the action.
- Decided by: the delivering agent (wording left open by the ticket; plan review WARNING 1).
- Recorded in: `template/claude/hooks/guard.py`; `tests/test_guard_subagent.py`; US-GRD-17's delivery record.

### 2026-11-27 — Unchanged-behavior criteria get a boundary test

- Decision: US-GRD-17/AC3, AC4, and AC6 describe behavior that must stay as it is (main-session calls still ask, the sandbox still lets asks through, allows and denies stay), so their direct tests passed before the change and `gate red` refused them. Each also got a boundary test that pairs the unchanged case with its contrast under the new rule: main-session forms ask while a present `agent_id` denies (AC3), the same subagent call is denied without the opt-in and allowed with it (AC4), and over allowed, asked, and denied calls a subagent's decisions are the main session's with only the asks turned into denies (AC6). These fail on the old code only for the missing behavior; the direct tests stay too.
- Why: `gate red` needs a failing tagged test per live criterion and a gate's FAIL is final; the boundary is what each criterion adds once the rule exists, so the test proves the criterion rather than working around the gate. No earlier delivery recorded a way to handle this.
- Decided by: the delivering agent.
- Recorded in: `tests/test_guard_subagent.py`; US-GRD-17's delivery record.

### 2026-11-27 — Delivery waits for each review's report

- Decision: After running a plan, tests, or diff review, the delivering agent waits for its report before the next step; meanwhile it may read files and run read-only checks, but does not edit repository files, run `init.py update`, claim, or commit (DLV-R61, built by TASK-DLV-05). Define's refine reviews are left out.
- Why: In the TASK-DEF-06 delivery the plan review ran in the background and the agent drafted its edits and refreshed the root copies before the report arrived, then judged the review's suggestions against its draft. The playbook ordered the steps but never said to wait, and no gate can see uncommitted drafting. Waiting avoids anchoring on a draft and wasted work when a review is critical, and matters more once TASK-DLV-03 runs tickets in unattended subagents. Define's refine reviews were left out because the changes they lead to need the person's yes at a checkpoint anyway.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R61; TASK-DLV-05.

### 2026-11-27 — How define's playbook and the backlog README word the questioning rules

- Decision: TASK-DEF-06 writes DEF-R49 into define's "Questioning" as a new bullet, "Check open decisions before recommending" (open DECs are those not `done` or `deferred`; a matching option is presented as that DEC and its decision round is run). "Decision format" now writes each option, Defer included, as `- (x) …` with indented `- For:` and `- Against:` sub-bullets, the same shape the backlog README sets for DEC files, so an option copied from a brief into a DEC passes the US-DEF-35 check; it adds a `**Recommendation:**` line (why it beats each other option, then "Strongest reason against it") and three rules below the template (one For and one Against line per option, "conflicts with nothing recorded" when a search found nothing; the recommendation compares; when questioned, re-evaluate and say what was missed or that nothing changed, never switch or defend without re-checking). The README's Decision body says "None recorded" may be followed by "Proposals:", that a decided DEC is `done` (or `deferred`), and states the DEF-R51 format as three bullets with an example; it says a plain `For:` or `Against:` line "is also accepted" rather than naming the check, which US-DEF-35 has not built yet.
- Why: The wording is the delivering agent's, within DEF-R49, DEF-R50, and DEF-R51. The final review's suggestion that Defer's Against placeholder name conflicts too was noted, not applied: the rule under the template binds every option. Its other suggestion, that `deliver.md` step 10 opens DECs without the new format, is filed on TASK-DLV-04.
- Decided by: the delivering agent, within "Agents check open decisions and evaluate options before recommending" and "Open DECs carry evaluated options; outcomes match status".
- Recorded in: `template/playbooks/define.md`, `template/backlog/README.md` (and their installed copies); TASK-DEF-06; TASK-DLV-04 (note).

### 2026-11-27 — How the guard reads agent_id

- Decision: For GRD-R36, an `agent_id` that is absent, null, or an empty string means a main-session call; any other value, including a number, an object, or whitespace, counts as a subagent's call, so its asks are denied. US-GRD-17's criteria now cover every ask the guard gives (not only protected edits and shell writes), give one rule for the deny's reason (every reason the ask would have given, plus the hand-back), and test that `agent_type` alone does not trigger the rule.
- Why: The ticket-mode review of US-GRD-17 found its criteria covered only part of GRD-R36 and left unusual `agent_id` values open. Treating null as a main-session call fails closed for asks without blocking every main-session call should Claude Code ever send a null `agent_id` there, which has not been verified; denying every call on a malformed value was the stricter option, rejected for that risk.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R36 (the null and empty reading); US-GRD-17.

### 2026-11-27 — The guard denies in a subagent what it would ask

- Decision: When a call carries a non-empty `agent_id` (it was made in a subagent), every ask the guard would give becomes a deny that tells the subagent to hand the step back to the main session (GRD-R36, built by US-GRD-17). Sandbox mode applies first and is unchanged, so its asks still pass; a force push, which asks even in sandbox mode, is denied in a subagent. Closes DEC-GRD-05 with option (a). GRD-R36 narrows, without contradicting, the done criteria US-GRD-08/AC1, AC4, AC5, US-GRD-09/AC1 to AC4, and US-GRD-10/AC4: they describe calls without an `agent_id`, which their tests send none of, so no `replaces:` is needed.
- Why: SPK-DLV-02 found that in auto mode the guard's asks from subagents are approved by the classifier instead of the person. Run by hand on the normal delivery steps (`init.py update`, commits, plain pushes of the ticket's branch, the `gh pr` steps, every gate and `record`, edits to `template/`, `tests/`, `backlog/`, `guide/`, `CHANGELOG.md`, and the decision log), the guard asks about none of them, so the deny falls only on steps that need the person anyway. Listing the eight criteria under `replaces:` would restate behavior that does not change and push US-GRD-17 past the split threshold.
- Decided by: Ianick Noejovich (option (a), sandbox unchanged, and the narrowing reading of the done criteria).
- Recorded in: GRD-R36; DEC-GRD-05 (outcome); US-GRD-17; TASK-DLV-03 (now blocked by US-GRD-17); US-GRD-16 (note).

### 2026-11-27 — TASK-DLV-04 is refined after TASK-DEF-06

- Decision: US-DEF-35 and TASK-DEF-06 passed refinement and are `ready`. TASK-DLV-04 stays `draft` and is refined right after TASK-DEF-06 is delivered; the five points its last ticket-mode review left are recorded in its Notes.
- Why: TASK-DLV-04 points to rules TASK-DEF-06 has not written into `define.md` yet, so each review reasoned about text that does not exist and found new readings; it cannot be delivered before TASK-DEF-06 anyway, and refining it against the real text avoids rounds that would be redone.
- Decided by: Ianick Noejovich.
- Recorded in: US-DEF-35, TASK-DEF-06, TASK-DLV-04.

### 2026-11-27 — Delivery's questions and self-decided items follow define's rules

- Decision: Every question of delivery's step-3 questions round, including one that only confirms how to read a criterion, follows define's rules on open DECs and on evaluating options (DLV-R59, as TASK-DLV-04/AC3 states). Before deciding an item of "You decide, then log" itself, the agent checks the open DECs, and an item that matches an open DEC's option is asked, not decided (DLV-R60, TASK-DLV-04/AC4).
- Why: The re-review of TASK-DLV-04 found that DLV-R59 could be read as covering only questions with real alternatives, which would let an agent frame a choice as a yes/no question to skip the evaluation, and that the items the agent decides itself could still pick an open DEC's option without any check, the 2026-11-26 failure through another door.
- Decided by: Ianick Noejovich (every question, over the recommendation to limit it to real choices; the self-decided check as recommended).
- Recorded in: DLV-R60; TASK-DLV-04.

### 2026-11-27 — Review-only work stays in untestable tasks

- Decision: The outcome of DEC-DEF-05, option (b) (the `(review)` marker), is reversed to its option (a): review-only work stays in untestable tasks, confirmed by the final review (DLV-R37). DEF-R47 and DEF-R48 are superseded by DEF-R14, and DLV-R56, DLV-R57, and DLV-R58 by DLV-R08: DEF-R14 and DLV-R08 are live again (the superseded markers added to them earlier the same day are removed), so the done stories that test them, US-DEF-10 and US-DLV-06, cover them again. Restoring them, rather than restating their rules under new IDs, is a step the playbook does not name; the owner chose it because new IDs would stay uncovered for good, since done tickets are never edited to cite them. US-DEF-34, US-DLV-43, and TASK-DEF-07 are deferred and retired (their IDs are never reused); the marker criteria of TASK-DEF-06 (AC1, AC2) and TASK-DLV-04 (AC1, AC2) are removed. DEC-DEF-05's file stays as it is: a done ticket is never rewritten, and this entry records the reversal. The questioning rules and the DEC check (DEF-R49, DEF-R50, DEF-R51, DLV-R59) stand.
- Why: The ticket-mode reviews of the marker tickets found it would also change the criterion format check (DEF-R08), the freeze check in `gate pr` (DLV-R18), `gate red` and the freeze for stories whose criteria are all review-only, the plan and tests reviews and delivery steps 2 and 6, and the define playbook's "one allowed edit": about six requirements and four done criteria across two epics, several times the "2 or 3 tickets" estimated when DEC-DEF-05 was decided. The untestable-task route already works.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R14, DLV-R08 (restored); DEF-R47, DEF-R48, DLV-R56, DLV-R57, DLV-R58 (superseded); US-DEF-34, US-DLV-43, TASK-DEF-07 (deferred); TASK-DEF-06, TASK-DLV-04.

### 2026-11-27 — Open DECs carry evaluated options; outcomes match status

- Decision: `backlog_check.py` reports an error for an option of an open DEC (not `done` or `deferred`) without a `For:` and an `Against:` line, for an open DEC with an `## Outcome`, and for a `done` or `deferred` DEC without one (DEF-R51, built by US-DEF-35; the README's DEC format by TASK-DEF-06/AC5). DEC-DEF-06 and DEC-DEF-07 get For and Against lines now.
- Why: It moves the DEC-file half of DEF-R50 from judgment into a check, catches a DEC decided in its file while still open, and costs nothing today: all 20 done DECs already have an Outcome. Chat briefs stay with the playbook rules of TASK-DEF-06.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R51; US-DEF-35, TASK-DEF-06; DEC-DEF-06, DEC-DEF-07.

### 2026-11-27 — How the cost report groups and checks a transcript

- Decision: Besides the eight groups "A cost report for this repository's delivery runs" lists, `tools/usage_report.py` reports "Handing work to subagents" (prompts given to the Agent, Task, and SendMessage tools) and "Everything else" (tools it does not recognize, so an unknown tool shows up instead of hiding in another group). A subagent's final report (`SubagentHandback`) counts as conversation. Only `deliver.py gate` and `check`, `backlog_check.py`, and the tests run as `python3 -m unittest` or `python3 -m pytest` (how this repository runs them) count as gates and tests, unless the command starts with a read such as `cat` or `grep`; a bare `pytest` counts as reading; `deliver.py context`, `next`, `status`, and `pr-body` print tickets and count as ticket reading; a git command counts as git even when it names a framework file. A call is charged for what it read, not for what it wrote, and a block repeated across the records of one response is counted once. The tool stops with a message when a usage record lacks a token field or splits no cache writes into 5-minute and 1-hour ones, and on a file that is not UTF-8 JSON lines; a subagent with no model call is listed as skipped.
- Why: Two fresh-context reviews of the change found that the first version would have counted ticket reading as gates (skewing the comparison SPK-DLV-01 needs), charged calls for their own output, and silently priced missing fields at 0 or as 5-minute writes.
- Decided by: the delivering agent, within the decision "A cost report for this repository's delivery runs".
- Recorded in: `tools/usage_report.py`, `tools/README.md`, `tests/test_usage_report.py`.

### 2026-11-27 — A cost report for this repository's delivery runs

- Decision: This repository gets `tools/usage_report.py`, a developer tool that is not part of the product (not in `template/`, not installed, outside `kitchen.yml`'s `code` globs), built as a `chore/` change. It reads a Claude Code session transcript and its subagents' transcripts and prints, per session and per subagent: raw token counts (input, cache reads, 5-minute and 1-hour cache writes, output); effective tokens weighted by a per-model table of multipliers taken from the Anthropic pricing page, with the page's URL and the date checked; the share of effective tokens per group (instructions, framework docs, code and ticket reading, writing, gates and tests, git and host, app tools, conversation); the number of steps; and the peak context. `--json` prints the same for before-and-after comparisons. The groups and the split of carried context between them are heuristic, and the report says so. Its tests use small synthetic transcripts, never a real one.
- Why: SPK-DLV-01 and every later cost change need measurements made the same way each time. The transcript format is internal to Claude Code and "can break on any release" (code.claude.com, sessions page, checked 2026-11-27), and it works only with Claude Code, so it is not a product feature; the tool fails with a clear message when a field it needs is missing.
- Decided by: Ianick Noejovich.
- Recorded in: this entry; SPK-DLV-01.

### 2026-11-27 — The US-DLV-38 run cost about 1.61M effective tokens, not 2.37M

- Decision: The measured cost of the US-DLV-38 delivery run is corrected to about 1.61M effective tokens (1.28M in the main session, 0.32M in the three reviews). The 2.37M figure used a flat 0.1× weight for cache reads; the pricing page gives 0.05× for Claude Opus 5.5, the model that ran (1-hour cache writes 2× and output 5× were right). The shares barely change (instructions about 30%, code and ticket reading 20%, reviews 20%, writing 13%, framework docs 8%), so the conclusions of "Fresh context per ticket under /deliver all" stand.
- Why: The figure is cited in later tickets and must be right.
- Decided by: Ianick Noejovich.
- Recorded in: SPK-DLV-01, TASK-DLV-03. The entry "Fresh context per ticket under /deliver all" keeps the old figure as history.

### 2026-11-27 — Agents check open decisions and evaluate options before recommending

- Decision: Before recommending in a decision round, the agent searches the decision log and the open DECs for the same kind of question, and presents an option that matches an open DEC's option as that DEC, never as an ordinary choice (DEF-R49). Each option in a decision brief has one "For" and one "Against" line naming its cost and what in `docs/`, the backlog, or the decision log it conflicts with; the recommendation says why it beats each other option and the strongest reason against it; when the person questions a recommendation, the agent re-evaluates and says what it missed, or that nothing changed (DEF-R50). Delivery's questions round follows both (DLV-R59).
- Why: On 2026-11-26 an agent refining US-DLV-42 recommended text tests, an option of the then-open DEC-DEF-05, as an ordinary ticket choice, which would have decided the DEC silently; and it presented a recommendation (keep refining TASK-DLV-03) that it reversed as soon as the owner asked why, because it had not weighed the open spike. Both reached the owner before any check caught them.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R49, DEF-R50, DLV-R59; TASK-DEF-06, TASK-DLV-04.

### 2026-11-27 — Review-only criteria carry a (review) marker

- Decision: A criterion whose text starts with `(review)` is one only reading can check (the wording of a playbook, a guide, or an instruction file). A `done` story needs no tagged test for it, it is never test debt, and a test tag naming it is an error (DEF-R47, superseding DEF-R14; DEF-R48). `gate red` skips it and names it (DLV-R56, superseding DLV-R08); `gate pr` requires the final review to write `Checked by review: <ID>/AC<n>` for each one (DLV-R57); the reviewer checks each one by name and challenges markers a test could check (DLV-R58). Only a person adds the marker, at a define checkpoint; adding it to a live criterion of an adopted `done` story, with the person's yes, is the second allowed edit to a done ticket. Closes DEC-DEF-05 with option (b). The new tickets replace US-DEF-10/AC4, AC5, AC6 and US-DLV-06/AC2, AC4 (shown to the owner and approved).
- Why: It keeps review-only criteria in the tickets they belong to instead of splitting them into tasks late (as US-DLV-42 had to be), it clears the test debt no test can pay (about 150 of 636 lines, the owner's estimate), and it checks each such criterion by name, which the untestable-task route does not. Text tests (option (c)) were rejected: they prove only that words exist, as "Review-only stories become tasks" recorded. Until US-DEF-34 and US-DLV-43 are delivered, review-only work still uses untestable tasks.
- Decided by: Ianick Noejovich.
- Recorded in: DEF-R47, DEF-R48, DLV-R56, DLV-R57, DLV-R58; DEC-DEF-05 (outcome); US-DEF-34, US-DLV-43, TASK-DLV-04, TASK-DEF-06, TASK-DEF-07.
- Superseded by: Review-only work stays in untestable tasks

### 2026-11-26 — TASK-DLV-03 waits for SPK-DLV-02; TASK-DEF-05 is ready

- Decision: Refinement of TASK-DLV-03 pauses until SPK-DLV-02 is done; the fourth ticket-mode review's open points are its open questions, with a proposed direction in its Notes. SPK-DLV-02 also checks what a guard "ask" does inside a subagent. TASK-DEF-05 passed refinement and is `ready`.
- Why: Four ticket-mode reviews each found new edge cases of a design that SPK-DLV-02 can still change (if the guard does not cover the reviewer a ticket's subagent starts, the reviews move to the main session); TASK-DLV-03 cannot finish before the spike anyway, and each further round costs tokens for a change meant to save them.
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-03, SPK-DLV-02, TASK-DEF-05.

### 2026-11-26 — TASK-DLV-03 settles the checkout, the agent file, and DLV-R55

- Decision: A `ticket-deliverer` subagent that stops at "ready to merge" switches to the up-to-date default branch before it returns, so the next ticket's step 1 does not stop on an unmerged branch. The agent file sets no model and no tools list, and carries the skill's guard rules (a denial is final, plain push and merge commands), since the subagent runs the merge. DLV-R53 is superseded by DLV-R55, which adds the replacement subagent when one cannot be resumed. Under `/deliver all` the ticket subagents run one at a time, each given only the ticket ID and the request to follow `playbooks/deliver.md`; a spike or decision is finished when it is merged as its variant says.
- Why: The third ticket-mode review found that "per-ticket instructions" could carry what earlier tickets learned, that a merged spike never reaches step 14, that subagents could run together in one checkout, that every ticket after a "ready to merge" would stop at step 1, and that the fallback had no requirement behind it.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R55 (supersedes DLV-R53); TASK-DLV-03.

### 2026-11-26 — TASK-DLV-03 names its worker agent and when a ticket is finished

- Decision: Under `/deliver all`, each ticket runs in a dedicated `ticket-deliverer` subagent (a new `template/claude/agents/ticket-deliverer.md`), given only the ticket ID; the main session picks, runs the hand-off to define, and prints the closing status. A ticket is finished when its subagent closed it through step 14 or stopped at "ready to merge" as the autonomy level or the manual host requires; a supervised approval is a question; a subagent that returns otherwise stops `/deliver all`. When a subagent cannot be resumed, a new `ticket-deliverer` for that ticket gets the answers and continues from the pushed branch or starts again. The skill and the agent read the playbook in full first, one file per call (TASK-DEF-05 says the same for `/define`).
- Why: The second ticket-mode review found that "without finishing" would stop `/deliver all` at every ticket waiting for a person's merge, which step 14 and US-DLV-23/AC3 forbid; that a subagent given only the ID would never see the skill's instructions; and that picking and the hand-off need AskUserQuestion, which subagents lack. TASK-DLV-03's criteria were rewritten in place rather than retired as placeholders: it is a draft that no test, plan, or record cites.
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DLV-03, TASK-DEF-05.

### 2026-11-26 — The fresh-context story becomes a task

- Decision: US-DLV-42 becomes TASK-DLV-03, an untestable task, and its ID is retired, never reused; its criteria now say what the playbook and the `/deliver` skill tell the agent. A ticket's subagent that has a question commits and pushes the work it has, if any, and the main session resumes that same subagent with the answers. A subagent that returns unfinished with no question stops `/deliver all` (DLV-R39). The `/define` half of DLV-R54 moves to TASK-DEF-05 in EP-DEF. DLV-R54 names its files (a wording fix).
- Why: The ticket-mode review found that no test can check the playbook's or skill's wording, which the entry "Review-only stories become tasks" already settles; resuming keeps the plan, which before the claim lives only outside the repository; EP-DLV's Boundaries give the define skill to EP-DEF.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R54; TASK-DLV-03, TASK-DEF-05, SPK-DLV-02. The entry "Fresh context per ticket under /deliver all" names the old ID.

### 2026-11-26 — Fresh context per ticket under /deliver all

- Decision: `/deliver all` delivers each ticket in a fresh context where the agent can start one (DLV-R52); in Claude Code, a subagent per ticket that commits, pushes, and hands its questions back to the main session, which asks them, since `AskUserQuestion` is not available inside subagents (DLV-R53); the `/deliver` and `/define` skills read the playbooks and rule files one file per call (DLV-R54). Advice on lean sessions waits for a measurement (SPK-DLV-01). Reviews and what agents read stay unchanged.
- Why: measured on the US-DLV-38 run (about 2.37M effective tokens; the context reached 254k tokens on one ticket), the context carried from one ticket into the next is the largest cost that can be removed without reducing what agents read. Trimming the playbooks would save about 4% and shortening script output about 2%, each at a cost to reliability; merging or skipping reviews would break the product's promise of fresh-context review of the plan, the tests, and the diff.
- Decided by: Ianick Noejovich.
- Recorded in: DLV-R52, DLV-R53, DLV-R54; US-DLV-42 (blocked by SPK-DLV-02, whether the guard covers the reviewer a ticket's subagent starts); SPK-DLV-01.

### 2026-11-26 — US-DLV-38: gate pr reads kitchen.lock at --head too

- Decision: `deliver.py gate pr` resolves `--head` and judges everything through a view of the repository read at that revision (`Project.at`): the ticket files (`Backlog(root, cfg, rev)`, committed files only, read in one `git cat-file --batch` call through the new `kitchen_lib.blobs_at`), `kitchen.yml` (`load_config(root, rev)`), and `kitchen.lock` (`framework_files(root, rev)`). `Project` now loads the configuration on first use, so `gate pr` never reads the checkout's `kitchen.yml`: a missing or invalid one there changes nothing. A `kitchen.yml` missing at `--head` prints `FAIL kitchen.yml: not found at <sha>` (exit 1). `gate merge` is unchanged; its comment now says its own backlog and description checks read the checkout. Delivers US-DLV-38 (DLV-R48; "gate pr reads tickets and kitchen.yml at --head").
- Why `kitchen.lock` too: it decides which files are framework files, excluded from every scan and so never code or tests; read from the checkout, it would change the verdict between checkouts, which AC4 forbids. The ticket's notes name only the ticket files and `kitchen.yml`, so this is recorded here.
- Also: `read_at` now goes through `blobs_at`, which skips the content of a non-file object (a path naming a folder) instead of losing its place in git's output.
- Decided by: the delivering agent, within US-DLV-38's criteria.
- Recorded in: `template/scripts/deliver.py`, `kitchen_lib.py`, `backlog_check.py`, `tests/test_dlv_gate_pr_at_head.py`, `guide/concepts.md`; this repository's installed copy refreshed through `init.py update`.
- Review suggestion noted, not taken: `playbooks/deliver.md`, "One checkout", says "the gates read this checkout"; it stays true for `gate red`, `gate merge`, and `backlog_check.py`, and the rule it supports is unchanged.
- Tooling note: pytest is not installed on this machine's Python; `gate red` and `check` ran with a throwaway virtualenv (pytest, PyYAML) first on PATH, as CI installs them.

### 2026-11-26 — US-DEF-30: summary counts and a frozen-test fix

- Decision: `backlog_check.py` computes the uncovered requirements before the summary and adds them to the error count with `--strict` and to the warning count without it; output order and exit codes are unchanged. Delivers US-DEF-30 (DEF-R40, DEC-DEF-01).
- Frozen-test change: after the freeze, `tests/test_def_summary.py` held the literal to-do marker word as fixture text, which this repository's own trace scan reported as an unowned marker (`doctor` failed). The word is now assembled from parts; the test asserts exactly the same thing. Allowed because it contradicted a project rule (every such marker names a ticket); listed under the change request's "Test changes".
- Lesson for the next deliveries here: run `python3 scripts/backlog_check.py` on this repository before the freeze commit, since test fixtures are traced here too.
- Decided by: the delivering agent, within US-DEF-30's criteria.
- Recorded in: `template/scripts/backlog_check.py`, `tests/test_def_summary.py`; this repository's installed copy refreshed through `init.py update`.

### 2026-11-26 — US-CONF-17: globs that start with a slash

- Decision: `_globs` in `kitchen_lib.py` refuses a glob that starts with `/` after trimming and removing one leading `./`, listing the globs as written, with the message "`<key>` globs are relative to the repository root and never start with `/`: [...]". The backslash check no longer returns before it, so a key with both problems reports both, one line each. Delivers US-CONF-17 (CONF-R28, DEC-CONF-02 as widened).
- Why: one normalization for checking and matching; every problem at once (CONF-R05).
- Decided by: the delivering agent, within US-CONF-17's criteria.
- Recorded in: `template/scripts/kitchen_lib.py`, `tests/test_conf_rooted_globs.py`; this repository's installed copy refreshed through `init.py update`.
- Review suggestion noted, not taken: a test for `"./ /vendor/**"` (whitespace after `./`), which CONF-R28 does not name.

### 2026-11-26 — US-CONF-16: a kitchen.yml that is not UTF-8

- Decision: `load_config` reads `kitchen.yml` in its own `try` and turns a `UnicodeDecodeError` into `ConfigError("kitchen.yml: not valid UTF-8")`; YAML errors keep their separate handling. The existing callers already print a `ConfigError` as `ERROR` lines and exit 1, so `--config` and `backlog_check.py` needed no change. The docstring now lists the failure modes. Delivers US-CONF-16 (CONF-R26, DEC-CONF-01).
- Why: catching only around the read keeps an encoding problem from being reported as a YAML one.
- Decided by: the delivering agent, within US-CONF-16's criteria.
- Recorded in: `template/scripts/kitchen_lib.py`, `tests/test_conf_utf8.py`; this repository's installed copy refreshed through `init.py update`.
- Review suggestion noted, not taken: `raise … from None` on the new raise (cosmetic; callers catch the error).

### 2026-11-26 — TASK-INST-03: terminal wording

- Decision: `AGENT-INSTALL.md` now says the agent's shell may have no terminal, tells it to always pass `--yes`, and says that without `--yes` the installer stops before writing only when there is no terminal (and asks on one when there is), keeping the exit-code-2 clause for a missing answer. `guide/install.md`, "Answering without a terminal", now reads "(CI; an agent's shell may have none)"; its existing sentence already limits the stop to "without a terminal and without `--yes`". Delivers TASK-INST-03 (DEC-INST-03, option (a), as widened on 2026-11-26).
- Why: neither file may state as fact what was checked in only one agent.
- Decided by: the delivering agent, within TASK-INST-03's criteria.
- Recorded in: the two files.

### 2026-11-26 — TASK-INST-02: the Python version comment

- Decision: the comment at `init.py`'s version check now says Python 3.7 and later get the sentence, and that 3.6 and older stop earlier with a syntax error on the `__future__` import (accepted; it points to the decision log rather than naming the closed DEC, so the checker does not flag a "decided" seam). The check itself is unchanged. Delivers TASK-INST-02 (DEC-INST-02, option (b)).
- Why: the old comment promised a sentence to every old interpreter.
- Decided by: the delivering agent, within TASK-INST-02's criteria.
- Recorded in: `init.py`.

### 2026-11-26 — TASK-DLV-02: crossing out at capture

- Decision: `template/playbooks/deliver.md`, step 10 (Capture), gains a "Replaced criteria" bullet before "Status": when the ticket lists `replaces:`, each named criterion becomes `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` in its done ticket within the same change request (today's date, this ticket's ID, only that line changes), stated as the one edit a done ticket allows and the one exception to asking before editing criteria, since the person approved it when `replaces:` was written. It names `backlog_check.py`'s existing check; `gate pr`'s check is US-DLV-41's and is not described before it exists. Delivers TASK-DLV-02 (DEC-DEF-04).
- Why: the plan review asked for the exception to be explicit and the edit to be exact.
- Decided by: the delivering agent, within TASK-DLV-02's criterion.
- Recorded in: the playbook; this repository's installed copy refreshed through `init.py update`.

### 2026-11-26 — TASK-DEF-04: replaces in the playbook and README

- Decision: `template/playbooks/define.md` gains a Checkpoints bullet "Contradicting a done criterion" (warn, show the criterion, list it under `replaces:` on a yes; without the yes, a DEC), and each of its three "never rewritten" places (Applying a decision, Checkpoints, `change` step 4) names the one allowed edit, crossing out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` when the replacing ticket is delivered. `template/backlog/README.md` documents `replaces:` in its frontmatter example and field list next to `fixes:`, and its "never rewritten" rule names the same edit. Delivers TASK-DEF-04 (DEC-DEF-04).
- Why: one wording of the cross-out everywhere, matching the checker's message (US-DEF-33).
- Decided by: the delivering agent, within TASK-DEF-04's criteria.
- Recorded in: the two files; this repository's installed copies refreshed through `init.py update`.
- Gap filed: the guides (`guide/define.md`, `guide/why.md`) still say done tickets are never rewritten: DEC-DEF-07.

### 2026-11-26 — TASK-DEF-03: Done wording follows --gaps

- Decision: the "Done" paragraph of `template/playbooks/define.md` and `guide/define.md`, "Done means no gaps", now list unconfirmed `(observed in code)` requirements and draft stories and tasks as gaps, and define coverage as "not superseded and not in a deferred epic … cited by a story or task that is not deferred", as `--gaps` checks (the deferred-epic exception confirmed in `uncovered()`). The "refined" item was left as it is: changing it to ready or in-progress tickets is beyond the criteria, so it is filed as DEC-DEF-06. Delivers TASK-DEF-03 (DEC-DEF-03, option (a), as widened on 2026-11-26).
- Why: the plan review held the refined change outside DEF-R44.
- Decided by: the delivering agent, within TASK-DEF-03's criteria; DEC-DEF-06 is for a person.
- Recorded in: the two files; this repository's installed `playbooks/define.md` refreshed through `init.py update`.

### 2026-11-26 — TASK-DEF-02: readiness wording

- Decision: both "Readiness" texts now begin "A ticket other than an epic …" (`template/backlog/README.md`, `guide/concepts.md`), with no added rationale, the smallest wording that meets DEF-R43. Delivers TASK-DEF-02 (DEC-DEF-02, option (b), as widened on 2026-11-26).
- Why: the plan review advised against adding a reason neither the criterion nor the requirement asks for.
- Decided by: the delivering agent, within TASK-DEF-02's criteria.
- Recorded in: the two files; this repository's installed `backlog/README.md` refreshed through `init.py update`.

### 2026-11-26 — US-DEF-33: how backlog_check reads replaces

- Decision: `backlog_check.py` checks each `replaces:` entry in order: its form (a `<ticket>/AC<n>` reference), then that the criterion exists (a `(removed …)` placeholder exists, so it is no broken reference), then that its ticket is `done` (also for a placeholder, since the field only ever names done tickets), and, only once the replacing ticket is `done`, that the criterion is crossed out. Messages: "replaces `<entry>` is not a criterion reference", "… names a criterion that does not exist", "… names a criterion of a `<status>` ticket: only criteria of done tickets are replaced", and "replaces `<entry>`, which is still live: cross it out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`"; a value that is not a list gets the existing "`replaces` is a list" message only. Delivers US-DEF-33 (DEF-R45, DEC-DEF-04).
- Why: the order gives one precise message per entry; the done-only rule keeps an open replacing ticket from failing while the old behavior is still the code's.
- Decided by: the delivering agent, within US-DEF-33's criteria; not a person's choice beyond DEC-DEF-04.
- Recorded in: `template/scripts/backlog_check.py` (`_replaces`), `tests/test_def_replaces.py`.
- Gap filed: `deliver.py context` does not list `replaces:` targets among related tickets (noted on US-DLV-41). Review suggestion noted, not taken: a no-op line keeping two imports used in `tests/test_def_replaces.py`.

### 2026-11-26 — The adopt fix tickets are refined and ready

- Decision: The 24 tickets of the adopt fixes are refined after two fresh-context reviews and set to `ready` with `refined: 2026-11-26`. The owner approved eight precision fixes: US-DEF-33 names the replacing ticket as the one that must be `done` and treats a `replaces:` entry naming a removed criterion as valid; US-DLV-41/AC1 states the exact `PASS pr: <ID>` output and that `<ID>` is the delivered ticket's; US-DLV-38 gains a criterion that the verdict follows `--head` for a ticket present at only one revision; TASK-INST-03 splits its criteria so each claim stands alone; US-GRD-11 names the shells and command substitution; US-GRD-15 notes that US-GRD-06/AC5's "branches" is GitLab's `/repository/branches` and gains a criterion that every spelling of the listed addresses counts; US-GRD-16, US-DLV-39, and US-DLV-40 wait on US-DEF-33 (`blocked_by`) so the `replaces:` field exists first.
- Why: Two independent reviews found criteria that a reviewer could read two ways or that left a case open; each fix makes the criterion observable, and the blocker order keeps the tickets that replace criteria from being delivered before the checker accepts `replaces:`.
- Decided by: Ianick Noejovich.
- Recorded in: the tickets.

### 2026-11-26 — A new definition retires a done ticket's criterion through replaces

- Decision: When a new definition contradicts a criterion of a `done` ticket (adopted or not), `/define` warns the person and shows the affected criterion; on a yes, the new ticket records it in a `replaces: [<ticket>/AC<n>]` frontmatter list (like `fixes:`); when that new ticket is delivered, the replaced criterion becomes `- AC<n>: (removed YYYY-MM-DD, replaced by <ticket>)` in the done ticket (the one allowed edit of a done ticket), and the checker refuses a done ticket whose `replaces:` criteria are still live. Until `backlog_check.py` accepts the field, the tickets that replace criteria list them in their Notes ("Replaces (to become a `replaces:` field once US-DEF-33 is delivered)"): US-DLV-39 (US-DLV-21/AC1, AC3, AC4), US-DLV-40 (US-DLV-04/AC2, AC3, AC4), and US-GRD-16 (US-GRD-08/AC3, US-GRD-09/AC6). Closes DEC-DEF-04.
- Why: A done ticket is never rewritten, so without this the backlog keeps two live criteria that disagree, and nothing says which one binds.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DEF-R45, DEF-R46, DLV-R51; DEC-DEF-04; US-DEF-33, TASK-DEF-04, US-DLV-41, TASK-DLV-02.

### 2026-11-26 — Review-only stories become tasks

- Decision: The three documentation-only stories become tasks with new IDs: US-DEF-31 becomes TASK-DEF-02, US-DEF-32 becomes TASK-DEF-03, and US-INST-26 becomes TASK-INST-03; the old IDs are retired, never reused. Their criteria are checkable statements, and the final review verifies them. DEC-DEF-05 asks how such criteria should be accepted from now on.
- Why: A done story needs a tagged test for every live criterion (DEF-R14), and no test can check the wording of a playbook, a guide, or an instruction file; an untestable task is confirmed by the final reviewer instead (DLV-R37).
- Decided by: Ianick Noejovich.
- Recorded in: TASK-DEF-02, TASK-DEF-03, TASK-INST-03; DEC-DEF-02, DEC-DEF-03, DEC-INST-03 (their outcomes); DEC-DEF-05 (open). The entries "Epics stay exempt from readiness", "The playbook's Done paragraph follows --gaps", and "AGENT-INSTALL.md says the shell may have no terminal" name the old IDs.

### 2026-11-26 — Refinement widens ten requirements of the adopt decisions

- Decision: Refining the tickets of the 2026-11-25 decisions, the owner made ten requirements wider or exact, each superseded by a new one: CONF-R28 (a glob is refused when it starts with `/` after surrounding whitespace is trimmed and a leading `./` is removed); DEF-R43 and DEF-R44 (`guide/concepts.md` and `guide/define.md` are fixed in the same tickets, and the Done paragraph also says draft stories and tasks are gaps); GRD-R32 (a `cd` inside a shell's `-c` script or a pipeline stage also makes the folder unknown); GRD-R33 (`git apply`, `patch`, and `git reset --hard` ask in every project, while `git apply --check`, `--stat`, `--numstat`, and `patch --dry-run` stay allowed); GRD-R34 (appending to the decision log stays free through `>>`, `tee -a`, Edit, and MultiEdit, while replacing or removing it asks, a Write call included); GRD-R35 (the branch-protection writes denied are listed, as GitHub's and GitLab's documentation confirm them on 2026-11-26); INST-R35 (`guide/install.md` drops the claim that an agent's shell has no terminal); INST-R36 (a missing lock `version`, or an `options` value that is not a table, is a broken lock, and the accepted version form is `X.Y.Z` with an optional leading `v`); INST-R37 (the line telling the person to set `host:` prints in the plan, on `--dry-run` too, and after a real run). US-GRD-14 is split: the decision-log part becomes US-GRD-16. US-HOST-13 gets an open question naming SPK-HOST-01: until it runs, empty output from a list command counts as no open change requests. It widens, and does not replace, the entries "Globs never start with a slash", "Epics stay exempt from readiness", "The playbook's Done paragraph follows --gaps", "The guard treats the folder as unknown after cd -, popd, or a subshell cd", "The guard asks before writes it cannot see", "AGENT-INSTALL.md says the shell may have no terminal", "A lock version that is not a number is a broken lock", and "Host switch on update tells the person to set kitchen.yml's host".
- Why: The ticket review found cases the 2026-11-25 wording left open (whitespace and `./` before a slash, other folder changes, which writes append and which replace, which endpoints protect a branch, other broken lock fields, the guides that repeat the same text), and each answer fails toward the stricter or clearer reading.
- Decided by: Ianick Noejovich.
- Recorded in: requirements CONF-R28, DEF-R43, DEF-R44, GRD-R32, GRD-R33, GRD-R34, GRD-R35, INST-R35, INST-R36, INST-R37; superseded CONF-R27, DEF-R41, DEF-R42, GRD-R26, GRD-R29, GRD-R30, GRD-R31, INST-R33, INST-R34, INST-R30; US-CONF-17, TASK-DEF-02, TASK-DEF-03, US-GRD-11, US-GRD-14, US-GRD-15, US-GRD-16, US-HOST-13, TASK-INST-03, US-INST-25, US-INST-27; the outcomes of DEC-CONF-02, DEC-DEF-02, DEC-DEF-03, DEC-GRD-01, DEC-GRD-04, DEC-INST-01, DEC-INST-03, DEC-INST-04.

### 2026-11-26 — New tickets leave out criteria that are already true

- Decision: A new ticket's criteria state only what changes. A criterion that restates behavior already true today (other checks unchanged, GET reads stay allowed, a full sha still builds the command) is left out, and a Notes line names the existing criterion that holds it. Draft tickets were never referenced by tests, so their criteria are renumbered from AC1. When a new ticket replaces a criterion of a done ticket, it keeps the part of that criterion that stays true, since that part would otherwise lose its criterion once the old one is crossed out.
- Why: A criterion that is already true passes before any code changes, so it proves nothing about the change and duplicates a criterion that lives in another story.
- Decided by: Ianick Noejovich.
- Recorded in: US-CONF-17, US-DEF-30, TASK-DEF-02, US-GRD-11, US-GRD-12, US-GRD-13, US-GRD-15, US-HOST-13, US-HOST-14, US-INST-25, US-INST-27.

### 2026-11-25 — The guard asks before writes it cannot see

- Decision: Option (a): `git apply`, `patch`, and `git reset --hard` ask whenever the project has protected files; deleting or truncating `docs/decision-log.md` asks while appending stays free; branch-protection API writes are denied. Closes DEC-GRD-04.
- Why: As the DEC recommended, each one is a plain command an agent might run by mistake, which is the guard's job; `git reset --hard` asking may slow some recoveries, an accepted cost.
- Decided by: Ianick Noejovich.
- Recorded in: requirements GRD-R29, GRD-R30, GRD-R31; superseded GRD-R20 (by GRD-R30); confirmed GRD-R22; US-GRD-14, US-GRD-15. It narrows "The guard does not ask before decision-log edits": appending and edits stay free.

### 2026-11-25 — The guard denies GraphQL deleteRef

- Decision: Option (a): the GraphQL `deleteRef` mutation is denied like REST ref writes; `updatePullRequestBranch` is not denied (option (b) was not chosen) and still asks. Closes DEC-GRD-03.
- Why: It brings the GraphQL path in line with the REST path and with "Guard hardening after the adversarial review" (host API calls that write refs are refused); GitHub's GraphQL reference lists `deleteRef` ("Delete a Git Ref."), https://docs.github.com/en/graphql/reference/git, checked 2026-11-25.
- Decided by: Ianick Noejovich.
- Recorded in: requirements GRD-R28; confirmed GRD-R14; US-GRD-13.

### 2026-11-25 — git config asks only for the config subcommand

- Decision: Option (a): `git config` asks only when git's subcommand, after the global options, is `config`. Closes DEC-GRD-02.
- Why: As the DEC recommended, it matches the stated rule and the guard's docstring, keeps every `git config` write asking, and removes prompts on ordinary file names.
- Decided by: Ianick Noejovich.
- Recorded in: requirements GRD-R27; confirmed GRD-R16; US-GRD-12.

### 2026-11-25 — The guard treats the folder as unknown after cd -, popd, or a subshell cd

- Decision: Option (a): after `cd -`, `popd`, or a `cd` inside a subshell or group, the guard treats the folder as unknown, so every later write in the call asks. Closes DEC-GRD-01.
- Why: As the DEC recommended, it fails toward asking, matches how the guard already treats a folder known only at run time, and is small.
- Decided by: Ianick Noejovich.
- Recorded in: requirements GRD-R26; confirmed GRD-R22; US-GRD-11.

### 2026-11-25 — The merge sha check matches the whole value

- Decision: Fix: the merge sha check matches the whole value, so a trailing newline is refused. Closes DEC-HOST-02.
- Why: As the DEC proposed, it closes a gap in the fail-closed validation of the one function that defines the allowed merge command; HOST-R14 already says only the full 40-character sha is accepted.
- Decided by: Ianick Noejovich.
- Recorded in: requirements HOST-R27; confirmed HOST-R14; US-HOST-14.

### 2026-11-25 — Unreadable host CLI output is a host error

- Decision: Fix: host CLI output that is not JSON, when listing the branches of open change requests or reading a change request, is a HostError naming the command. Closes DEC-HOST-01.
- Why: As the DEC proposed, an unreadable answer is treated like a failing CLI, so `next` stops with its own message and `status` uses its offline fallback instead of a traceback.
- Decided by: Ianick Noejovich.
- Recorded in: requirements HOST-R26; confirmed HOST-R04, HOST-R06; US-HOST-13. HOST-R05 stays marked as observed in code until SPK-HOST-01 runs.

### 2026-11-25 — pr-body prints the playbook's Ticket line per type

- Decision: Option (b): `deliver.py pr-body` prints the playbook's wording per type (`None. Spike <ID>: …` for a spike, `None. Decides <ID> …` for a decision) and refuses an epic. Closes DEC-DLV-03.
- Why: As the DEC recommended, the script is where facts come from, so its skeleton should already say what the playbook asks for, and refusing an epic matches "an epic is not delivered".
- Decided by: Ianick Noejovich.
- Recorded in: requirements DLV-R50; superseded DLV-R06 (by DLV-R50); confirmed DLV-R37; US-DLV-40.

### 2026-11-25 — Release notes leave out adopted tickets

- Decision: Option (b): release notes leave adopted tickets out on every path. Closes DEC-DLV-02.
- Why: As the DEC recommended, adopted tickets record behavior that shipped before the backlog existed, so listing them as a release's changes misleads, and the tag and no-tag paths then agree.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DLV-R49; superseded DLV-R27 (by DLV-R49); US-DLV-39.

### 2026-11-25 — gate pr reads tickets and kitchen.yml at --head

- Decision: Option (b): `deliver.py gate pr` reads the ticket files and `kitchen.yml` at `--head` too, so it judges exactly the revision it names. Closes DEC-DLV-01.
- Why: The gate then judges one revision consistently even when CI checks out another commit than the one it names.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DLV-R48; confirmed DLV-R14, DLV-R16, DLV-R20; US-DLV-38.

### 2026-11-25 — The playbook's Done paragraph follows --gaps

- Decision: Option (a): the "Done" paragraph of `playbooks/define.md` is reworded to match `--gaps`: it adds unconfirmed observed requirements and says "cited by a story or task that is not deferred". Closes DEC-DEF-03.
- Why: As the DEC recommended, the script's rule is tested and drafts already show as their own gap, so only the text was out of step.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DEF-R42; confirmed DEF-R03, DEF-R18, DEF-R39; US-DEF-32.

### 2026-11-25 — Epics stay exempt from readiness

- Decision: Option (b): epics stay exempt from the readiness rules, and `backlog/README.md`, "Readiness", says that it applies to tickets other than epics. Closes DEC-DEF-02.
- Why: As the DEC recommended, it matches the recorded choice that epics need only their fields ("Script choices made while building v0.1"), and requiring owners could fail installed projects whose epics use `TBD`.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DEF-R41; confirmed DEF-R09; US-DEF-31.

### 2026-11-25 — The strict summary counts uncovered requirements

- Decision: Option (a): the `backlog_check.py` summary counts uncovered requirements, as errors with `--strict` and as warnings without it; exit codes are unchanged. Closes DEC-DEF-01.
- Why: As the DEC recommended, a summary that disagrees with the lines under it misleads people and CI logs, and no exit code changes.
- Decided by: Ianick Noejovich.
- Recorded in: requirements DEF-R40; confirmed DEF-R17, DEF-R18; US-DEF-30.

### 2026-11-25 — Globs never start with a slash

- Decision: Option (a): a glob with a leading `/` is rejected with a message like the backslash one. Closes DEC-CONF-02.
- Why: As the DEC recommended, it keeps one meaning per pattern, and the reason backslashes are rejected (they would silently match nothing) applies equally.
- Decided by: Ianick Noejovich.
- Recorded in: requirements CONF-R27; confirmed CONF-R11, CONF-R12; US-CONF-17.

### 2026-11-25 — A kitchen.yml that is not UTF-8 is a configuration error

- Decision: Option (a): a `kitchen.yml` that is not valid UTF-8 is the configuration error `kitchen.yml: not valid UTF-8`, with no traceback. Closes DEC-CONF-01.
- Why: As the DEC recommended, it matches CONF-R05 and the configuration guide's promise of one clear message per invalid value.
- Decided by: Ianick Noejovich.
- Recorded in: requirements CONF-R26; confirmed CONF-R01, CONF-R05; US-CONF-16.

### 2026-11-25 — A lock version that is not a number is a broken lock

- Decision: Option (a): a `kitchen.lock` whose `version` is not a dotted number gives the same `error: kitchen.lock … Restore it from git history.` failure (exit 1) as other broken locks. Closes DEC-INST-04.
- Why: As the DEC recommended, one check makes every lock problem read the same way.
- Decided by: Ianick Noejovich.
- Recorded in: requirements INST-R34; superseded INST-R27 (by INST-R34); confirmed INST-R17; US-INST-27.

### 2026-11-25 — AGENT-INSTALL.md says the shell may have no terminal

- Decision: Option (a): `AGENT-INSTALL.md` is reworded to "Your shell may have no terminal …; always pass `--yes`". Closes DEC-INST-03.
- Why: As the DEC recommended, it keeps the instruction to always pass `--yes` and drops a claim nobody has checked across agents.
- Decided by: Ianick Noejovich.
- Recorded in: requirements INST-R33; confirmed INST-R07, INST-R29; US-INST-26.

### 2026-11-25 — Python 3.6 and older may fail with a syntax error

- Decision: Option (b): Python 3.6 and older getting a syntax error before the version check is accepted, and the code comment in `init.py` is corrected to say that Python 3.7 and later get the sentence. Closes DEC-INST-02.
- Why: As the DEC recommended, Python 3.6 is long out of support, and keeping it parseable would need a style exception in `init.py`.
- Decided by: Ianick Noejovich.
- Recorded in: requirements INST-R32; confirmed INST-R03; TASK-INST-02. INST-R03 also lost its reference to this DEC (a wording fix).

### 2026-11-25 — Host switch on update tells the person to set kitchen.yml's host

- Decision: Option (a): `kitchen.yml` stays untouched; an `update --host <new host>` that changes the host prints that `host:` in `kitchen.yml` must be set to the new host, and `doctor`'s host-mismatch fix offers both directions (set `host:` in `kitchen.yml` to the installed host, or run `update --host <other host>`). Closes DEC-INST-01.
- Why: As the DEC recommended, it keeps the recorded rule that `update` never edits the project's configuration ("Installer choices made while building v0.1") and stops `doctor` from pointing the person back to the host they just left.
- Decided by: Ianick Noejovich.
- Recorded in: requirements INST-R30, INST-R31; confirmed INST-R20, INST-R25; US-INST-25.

### 2026-11-25 — Adopt progress: all six epics written

- Decision: the six epics are adopted and written: `INST` (29 requirements, 24 stories), `CONF` (25, 15 stories and 2 tasks), `DEF` (39, 29 stories), `DLV` (47, 37 stories), `HOST` (25, 12 stories), `GRD` (25, 10 stories); every story and adopted task is `done` with `adopted: true`; each epic has one draft "Pay test debt" task. Each epic's checkpoint was approved as shown. 18 DECs ask "Is this intended?" about behavior found while reading the code (DEC-GRD-03's GraphQL claim was checked in GitHub's GraphQL reference; DEC-GRD-04 collects the writes the guard does not see), and SPK-HOST-01 verifies the GitLab adapter on a real GitLab project.
- Why: adopt mode, step 2 of `playbooks/define.md`.
- Decided by: Ianick Noejovich (each epic's checkpoint).
- Recorded in: `docs/requirements/*.md`; `backlog/*/`.
- Not done yet (for the next session): step 4, confirming the 190 `(observed in code)` requirements (the person chose to do it after all epics were written); the 18 DECs and SPK-HOST-01; the six test-debt tasks (636 criteria on `--test-debt`, about 150 of them review-only).

### 2026-11-25 — Adopt: test debt and review-only behavior

- Decision: Test Kitchen's adopted criteria are recorded as test debt, with one draft task per epic ("Pay test debt: tagged tests for EP-<CODE>") that adds tagged tests in new test files without the no-trace marker. Behavior only a review can check (playbooks, docs, agent instructions) stays in adopted stories, and its criteria stay on the test-debt list, read as "review only".
- Why: this repository's test files carry `test-kitchen: no-trace` because they hold example tickets, so tags there can never prove a criterion; paying the debt in separate files needs no framework change. Keeping review-only behavior in stories keeps its requirements covered without stretching what a task is.
- Decided by: Ianick Noejovich.
- Recorded in: the epics' test-debt tasks; `backlog_check.py --test-debt`.

### 2026-11-25 — Adopt: product, epics, and owner

- Decision: `docs/product.md` is written as confirmed (vision, three roles, six capabilities, boundaries). The existing code is split into six epics, each owning one code file: `INST` (`init.py`), `CONF` (`template/scripts/kitchen_lib.py`), `DEF` (`template/scripts/backlog_check.py`), `DLV` (`template/scripts/deliver.py`), `HOST` (`template/scripts/hosts.py`), `GRD` (`template/claude/hooks/guard.py`). Ianick Noejovich owns the epics and every adopted ticket. The six epics were drafted in parallel and de-duplicated before their checkpoints.
- Why: one epic per capability gives every code file exactly one owner, so `--gaps` reports no unclaimed code.
- Decided by: Ianick Noejovich.
- Recorded in: `docs/product.md`; `backlog/<CODE>-*/epic.md`.

### 2026-11-25 — CI runs Python 3.9 on Ubuntu 24.04

The product-test job on Python 3.9 failed before running anything: `actions/setup-python` publishes 3.9 builds only for Ubuntu 22.04 and 24.04, and `ubuntu-latest` is now 26.04. The 3.9 job pins `ubuntu-24.04`; the current-Python job stays on `ubuntu-latest`. 3.9 stays the supported minimum because it is the `python3` macOS ships. When GitHub retires the 24.04 image, the minimum has to move or 3.9 has to run another way. Recorded in `.github/workflows/ci.yml`. Decided while fixing CI on the first change request.

### 2026-11-25 — An empty project is not fully defined

Right after installing Test Kitchen on itself, `backlog_check.py --gaps` printed nothing although nothing was defined: with no requirements, coverage passed trivially, and the unmapped-code check only ran once some epic declared `code:`. `--gaps` now also lists a missing `docs/product.md`, a `docs/product.md` with only the skeleton's headings and comments, a project with no requirements, and, while no epic declares `code:`, existing code as one gap in all (one line per file once any epic declares `code:`, as before). This amends `docs/spec-v0.1.md` section 5. Decided by the project owner ("fix the hole first").

### 2026-11-25 — Test Kitchen installed on its own repository

The root now runs Test Kitchen 0.1.0, installed from the local `template/` (the bootstrap case of "Dogfooding layout"): `tests: ["tests/**"]`, `code: ["init.py", "template/scripts/**", "template/claude/hooks/**"]` (the product code that needs tests first; playbooks and docs don't), `ignore: ["examples/**", "tests/fixtures/**"]`, host github. The test command runs the stdlib unittest suite through pytest, because unittest writes no JUnit XML; pytest is a development dependency only, installed in CI's toolchain step. The CI is two workflows rather than one with two jobs: `check.yml` (the installed framework file, changed only through `init.py update`) and `ci.yml` (the product tests on Python 3.9 and a current Python). The template's decision-log header was merged into this log's introduction. Next step for the owner: `/define adopt` on this repository, after which all work goes through `/define` and `/deliver`.

### 2026-11-25 — Guard hardening after the adversarial review

A fresh-context adversarial review reproduced five ways around the guard: push/merge words built at run time (`git pu$'\x73'h`), host-API merges (`gh api …/merges -fbase=main`), glab's `accept`/`new` aliases, git aliases in another case (`git Ship`), and a guard that fails to compile letting every call through. The shell side now uses a lexer that splits commands the way bash and zsh do, decodes `$'…'`, flags anything built at run time, and reads inside `$()`, backticks, `sh -c`, `eval`, `xargs`, and `find -exec`. Choices:
- A git/gh/glab program or subcommand built at run time is refused. Unknown gh/glab top-level commands (possible aliases or extensions) are refused. Host API calls that merge, write refs, or commit to a branch are refused, sandbox mode included, as is `gh repo sync <repository>`. A git alias that pushes, merges, or runs a shell is refused; other aliases ask. `git -c`, `--config-env`, and `GIT_*` variables ask.
- The hook command is `python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/guard.py" || exit 2`: a guard that can't start exits 2, which blocks the call, instead of 1, which Claude Code treats as non-blocking.
- Shell writes to protected paths are read from every redirect form and from the files writing programs name (`sed -i`, `perl -i`, `find -delete`, `curl -o`, `tar -C`, `git clean`, `dd of=`, …), resolved against the call's working folder; archive extraction, `wget`, `curl -O`, and `git clean` without a path count as writes to the current folder. Paths are compared after NFKC normalization and case folding.
- An unquoted bare `push` or `merge` word still triggers the strict checks, so `make push` or `pytest -k merge` is refused; quoting the word avoids it. Path parts (`tests/push.test.ts`) and quoted search patterns don't count. Heredoc bodies fed to `cat` are data; fed to a shell or interpreter, they are code.

### 2026-11-24 — The `test-kitchen: no-trace` marker

Test Kitchen's own tests are full of example tickets, tags, and TODOs, which the trace scans read as real references, so the repository could not install Test Kitchen on itself. A file whose first ten lines contain `test-kitchen: no-trace` is now treated as data: it is not scanned for tags, TODOs, or DEC mentions, and its tags never prove a criterion. The gates still classify it as a test or code file, so changes to it still count for the freeze and review checks. Only the first lines count, so the marker can't hide in the middle of a file. Any project whose tests handle ticket-like text can use it. Decided while installing Test Kitchen on its own repository; recorded in `template/backlog/README.md` and `guide/concepts.md`.

### 2026-11-24 — History checks see merge commits

The fresh-context review found that code written inside a merge commit (a conflict resolution after the review, or an implementation slipped in before the freeze) was invisible to `gate pr`. Now a merge commit changes a file when git's combined diff (`--cc`) shows a hunk for it; a conflict resolved by taking one side counts as no change, so a clean merge of the default branch still passes. In a merge, a skip marker counts only when its line is new against every parent. Every git call whose output is parsed runs with `core.quotePath=false`, no color, no external diff, and explicit prefixes, so user git config and unusual file names can't hide changes. Other fixes from the same review: `gate merge` also fails on backlog errors; a task whose tests carry its tags needs a freeze commit; "Test changes" matches whole paths or file names, not substrings; `status` leaves claimed tickets out of READY; `gate pr` falls back to the local default branch when `origin/<default>` is missing; globs with backslashes are rejected; a `kitchen.lock` that isn't valid JSON is a config error (the guard then refuses pushes and merges).

### 2026-11-24 — Guard choices made while building v0.1

Made by the builder of `template/claude/hooks/guard.py`, within `docs/spec-v0.1.md` section 6:
- The project root is `CLAUDE_PROJECT_DIR`, else the git checkout the guard file sits in (never the command's working directory). Pushes and merges are refused unless they run from that checkout, so other worktrees and clones are refused.
- A merge must equal `merge_argv` word for word: no `--delete-branch`, `=` forms, or reordered options (the source project let some reach the gate). A merge through the other host's CLI is refused, and the message shows the right command.
- Every check runs before any ask is returned, and a refusal always wins, so an ask (a force push) can't hide a later refused command (a push to the default branch) in the same call. This closes a hole in the source project's hook.
- Protected paths match case-insensitively (macOS); `.claude/` and `.git/` count at any depth; the decision-log exemption wins even if `kitchen.lock` lists the file. The four framework scripts are always protected, as is every `.kitchen-new` copy of a locked file, and all of `scripts/` when the lock can't be read. `python3 scripts/x.py … > file` is not a write to the script.
- glab rules (checked against the glab docs): `mr create` with `--push`, `--fill`/`-f` (which push unless `--push=false`), or `--auto-merge` is refused; `--create-source-branch` asks; `ci view` asks; `glab api --form` is a write. The token list covers GitHub, GitLab (including `CI_JOB_TOKEN` and the `PRIVATE-TOKEN` header), and OAuth names. `touch`, `chmod`, `unlink`, and bare folder names (`rm -rf docs`) are writes. The default branch is compared without case.
- The merge gate runs with the hook's own interpreter. If the scripts, `kitchen.yml`, or `kitchen.lock` fail to load, only pushes and merges are refused; other work continues.

### 2026-11-24 — A change request with no ticket that touches code needs a review

`gate pr` used to check only the delivery record for a change request whose `## Ticket` starts `None. …`, so code could reach the default branch with no review at all. Now, when the branch's own changes touch a `code` or `tests` file, such a change request must also pass the review checks: a tally with `CRITICAL: 0`, a `Reviewed commit:` on the branch, and nothing in code or tests changed after it. It still needs no plan or freeze, because it has no criteria. Decided while fixing the fresh-context review of v0.1; recorded in `template/playbooks/deliver.md` and `template/CONTRIBUTING.md`.

### 2026-11-24 — Test Kitchen's own files are excluded from project scans

A project whose `code` or `tests` globs are broad (`**/*.py`) would otherwise scan the installed framework scripts, whose comments hold example TODOs and DEC IDs, and fail its first `check` right after install. Every file listed in `kitchen.lock` is left out of the code trace, tag scans, and gate classification. Decided while fixing the fresh-context review of v0.1.

### 2026-11-24 — Required host settings

Merges must be merge commits (the gates and records point at the freeze and reviewed commits, which squash and rebase rewrite), and on GitLab merged results pipelines must be off (the adapter reads the branch's own head pipeline and fails closed on a merged results one). Documented in `guide/hosts.md` and `template/CONTRIBUTING.md`. Decided while fixing the fresh-context review of v0.1.

### 2026-11-24 — Script choices made while building v0.1

Made by the builder of `kitchen_lib.py`, `hosts.py`, `backlog_check.py`, and `deliver.py`, within `docs/spec-v0.1.md` section 5:
- Unknown ticket fields warn, not fail. Epics need only id, type, title, owner, assignee_type, status. Stories must cite a requirement once `ready` or later; decisions may cite none. Slugs are lowercase kebab-case.
- A `done` ticket with an unfinished blocker is an error. A deferred ticket with a release must be in the last slice; a `release` while slices are off only warns. `priority` is a ticket field only, not a `kitchen.yml` key.
- TODO and DEC tracing scans test files as well as code; scans include untracked files that git does not ignore.
- Globs support `**`, `*`, `?` only (no `[...]` or `{a,b}`). Identifier tags also accept a camel-case left boundary (`TestUS_PAY_03_AC2`).
- `next` always prints a `NEXT` line first (`NEXT none: …` when nothing is ready); DECIDE includes decisions that block indirectly; REFINE lists draft stories, tasks, and spikes; IDs sort naturally.
- `gate red`: skipped tests don't count as run; a task without tags passes. Plan rows match exactly (`AC10` never counts as `AC1`). Skip/focus markers are checked in test files only.
- Hotfix: `## Gaps found` must name another existing ticket; under `supervised`, hotfixes also need the approvals.
- Records carry `- Change request: #N url`; the marker is `<!-- change-request-description -->` (`<!-- pr-description -->` is read too). `gate pr --from-record` uses the record committed on the branch for this branch's name. `--pr-body` accepts a record file and checks the text after the marker.
- GitLab: a failed job that may fail counts as skipped; a manual job is skipped if it may fail, else pending; GitLab's "still checking" merge states mean unknown; merged-results pipelines fail closed. The glab commands follow the official docs cited in `hosts.py`, but were not run (glab is not installed on the build machine).
- `merge-command` exits 0 under `pr`/`supervised` with a note on stderr, and 1 on the manual host. `status` reads local copies of origin's branches and works offline. Release notes cover done tickets only.

### 2026-11-24 — Installer choices made while building v0.1

Made by the builder of `init.py`, within `docs/spec-v0.1.md` section 8:
- `kitchen.lock` is JSON (any reader, including the guard, can read it without PyYAML): `about`, `lock_format: 1`, `version`, `source`, `options {host, no_claude, toolchain}`, `files {path: sha256}`, `side_by_side`. `kitchen.yml` is not in `files`; `update` never touches it.
- A local source is recorded as `local checkout (commit <sha>)`, never an absolute path. Run from a clone, `init.py` installs from its own `template/`; it downloads only with `--version`. The default version is the running file's `VERSION`; there is no "latest" lookup.
- `--no-claude` also skips `CLAUDE.md`. `--host` can switch hosts on update; `--no-claude` can be turned on by an update, never off.
- Without a terminal and without `--yes`, anything needing confirmation stops with exit 2 and writes nothing; a dry run never asks. Installing into a subfolder of a repository is refused; `git init` happens only after the plan is confirmed. Install exits 0 once files are written even if the doctor run after it reports failures.
- Update conflicts only when both sides changed a file; a deleted framework file is restored.
- `.tmpl` is dropped anywhere in `template/`; only known `{{key}}` tokens are replaced.
- CI toolchain fill: only npm and pip are recognized (yarn, pnpm, bun, Poetry, uv, Pipenv leave the placeholder). The Python fill installs `pyyaml` (plus `pytest` when the test command uses it). Node on GitLab installs `nodejs npm` with apt when missing (image `python:3`). The marker becomes `# TEST-KITCHEN: toolchain setup (filled by init.py: …)`.
- Doctor is read-only, fails when Claude Code's `disableAllHooks` is on, and treats globs that match nothing and a signed-out host CLI as warnings.
- Guessed test commands: pytest as `python3 -m pytest`; Go as `gotestsum … ./...` (a full run, since `go test` takes packages); JUnit 5 needs a small merge script shown in the guide.

### 2026-11-24 — Process-doc choices made while building v0.1

Made by the builder of the playbooks and CI templates, within `docs/spec-v0.1.md` sections 7 and 9:
- `/define` commits on a `docs/define-<topic>` branch through a non-ticket change request, merged according to the autonomy level. Spike and DEC change requests start `## Ticket` with `None. …`.
- A task that is only partly testable is a reason to stop and propose a split, since `gate red` needs a test per criterion.
- A hotfix skips only the questions round and the plan review; the tests review still runs.
- A bug-fix test may carry both its own tag and the broken criterion's tag.
- A person merges with a merge commit (no squash or rebase), so the freeze and reviewed commits survive on the default branch.
- Each ticket's decision-log entries are written at the capture step; a replaced entry gets a `Superseded by:` line and titles are never renamed.
- A deferred DEC has `status: deferred` and is not open; a decided DEC gets an `## Outcome` section.
- The full stop-and-ask list lives only in `playbooks/deliver.md`; `CONTRIBUTING.md` summarizes it.
- GitHub CI: push trigger `[main, master]`; GitLab CI: no duplicate pipelines, `GIT_DEPTH: "0"`, drafts detected by `CI_MERGE_REQUEST_DRAFT` or a "Draft:" title, and `--pr-body` reads the committed record because the description variable is truncated at 2700 characters. GitLab starts no pipeline when a draft is marked ready, so the playbook marks the merge request ready before the final push.

### 2026-11-24 — The guard does not ask before decision-log edits

`docs/decision-log.md` is appended to at every ticket's capture step. Protecting it like the rest of `docs/` would make every delivery ask a person and stop unattended runs. The source project kept its decision log outside the protected folders too. Every other `docs/` file stays protected. Decided while building v0.1 (raised by the process-doc builder).

### 2026-11-24 — GitHub home: iakanoe/TestKitchen

The repository lives at github.com/iakanoe/TestKitchen (public, empty when chosen); `origin` is `git@github.com:iakanoe/TestKitchen.git`. The installer clones over HTTPS (`https://github.com/iakanoe/TestKitchen.git`) so installing needs no SSH key, and the pinned one-liner is `https://raw.githubusercontent.com/iakanoe/TestKitchen/v0.1.0/init.py`. Nothing is pushed until the owner says so. Decided by the project owner.

### 2026-11-24 — Build v0.1 from the approved plan

The planning is done and v0.1 is built from `docs/spec-v0.1.md`. Nothing is pushed or published until the owner says so. Decided by the project owner.

### 2026-11-24 — `blocked_by` means "can start, can't finish"

A ticket can be `ready` while a blocker is unfinished, and `deliver.py next` still never picks it. Readiness covers what the ticket itself needs (owner, answered questions, live criteria); blockers only control picking and finishing. This differs from the source project, where `ready` also required finished blockers. Recorded in `docs/spec-v0.1.md` section 3.

### 2026-11-24 — Two tag forms for tests

Tests prove criteria by tag in the test name, either `[US-PAY-03/AC2]` or the identifier form `us_pay_03_ac2`. The identifier form exists because many languages (Python, Go, Java) report function names that cannot hold brackets. Recorded in `docs/spec-v0.1.md` section 3.

### 2026-11-24 — Scope of v0.1

In: the delivery workflow (`/deliver`), the definition workflow (`/define` with modes new, change, sweep, refine, adopt, slice, bug, hotfix, ask), task tickets, the autonomy setting, `deliver.py status`, release notes, optional release slices, optional priority, host adapters (github, gitlab, manual), the installer with update and doctor, and the agent install prompt. Later: traceability report, learning from reviews (`/define retro`), richer delivery-record data. Decided by the project owner.

### 2026-11-24 — Platform-agnostic by design

No language, framework, or platform is assumed: three required config keys (`tests`, `code`, `test_command`) plus optional ones, and JUnit XML as the one test-result format. Hosts are adapters; the neutral term is "change request". Any AI agent can run it from `AGENTS.md` and the plain-markdown playbooks; Claude Code is recommended because it was developed and tested there and is the only agent where the merge guard is enforced. Decided by the project owner.

### 2026-11-24 — Name, license, language

Name "Test Kitchen", tagline "Let the agents cook (then taste the food) AKA vibecoding for devs with trust issues"; no kitchen metaphors anywhere else. License Apache-2.0. Docs in English only. Decided by the project owner.

### 2026-11-24 — Dogfooding layout

The product lives in `template/`, with instruction files stored inertly (`AGENTS.md.tmpl`, `claude/`, `github/`, `gitlab/`) and renamed on install, so Test Kitchen can later be installed on its own repository without the two interfering. The root runs the previous release and is changed only through `init.py update`. Decided by the project owner (the safer of the two options offered).
