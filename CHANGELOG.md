# Changelog

Test Kitchen follows semantic versioning. Each release has a `## x.y.z — date` section, newest first, listing its changes and its migration notes: what a project on the previous version must do after `init.py update`. `init.py update` prints the migration notes of every release between the installed version and the new one, so every release keeps a `### Migration notes` subsection, even when it only says "None". Changes not yet released collect under `## Unreleased`, which becomes the next `## x.y.z — date` section when that release is tagged; `init.py update` reads versioned sections only.

## Unreleased

### Added

- `backlog_check.py` checks the DEC format (DEF-R51): each `- (x)` option under `## Options` of an open DEC (not `done` or `deferred`) needs a `For:` line and an `Against:` line, an open DEC may not have an `## Outcome`, and a `done` or `deferred` DEC must have one.

### Changed

- The guard refuses, instead of asking, a call made in a subagent that it would ask about (the hook input carries an `agent_id`), keeping the ask's reasons and telling the subagent to hand the step back to the main session. In auto permission mode a subagent's asks were approved by a classifier rather than the person. The sandbox opt-in (`KITCHEN_GUARD_SANDBOX=1`) applies first; a force push from a subagent is refused.
- The guard asks about every later shell write after a `cd` it cannot follow: `cd -`, `popd`, or a `cd` inside a subshell `( )`, a group `{ }`, a `-c` script of a shell, a `$(…)` or backtick substitution, or a pipeline stage (`|`, `|&`) or background command, as it already did after a `cd` to a folder known only at run time (GRD-R32, US-GRD-11).
- The guard asks about a git setting change only when git's subcommand, found after git's global options, is `config`. A `config` file or folder name (`git add config`, `git log -- config`) or the value of a global option (`git -C config status`) no longer asks as one; every `git config` write still asks, `git -C <folder> config …` included (GRD-R27, DEC-GRD-02, US-GRD-12).
- The guard denies, instead of asking, a `gh api graphql` call with the `deleteRef` mutation, sandbox mode included, like the REST calls that write git refs; its denial text now says "merges, moves, or deletes a branch". `updatePullRequestBranch` and other graphql mutations still ask, and a mutation passed from a file (`-F query=@file`, `--input`) still asks (GRD-R28, DEC-GRD-03, US-GRD-13).
- The guard asks before `git apply`, `patch`, and `git reset --hard`, in every project with or without a `kitchen.lock`, since they may change protected files through a patch or the history, which it cannot read. `git apply` with `--check`, `--stat`, or `--numstat` and without `--apply`, and `patch --dry-run`, write nothing and stay allowed; `--apply` added to them asks (GRD-R33, DEC-GRD-04, US-GRD-14).
- The guard denies, instead of asking, a host API call that may write to branch protection or rulesets, sandbox mode included: `gh api` to `repos/{owner}/{repo}/branches/{branch}/protection` or `repos/{owner}/{repo}/rulesets` or a path under either, `gh api graphql` with `createBranchProtectionRule`, `updateBranchProtectionRule`, `deleteBranchProtectionRule`, `createRepositoryRuleset`, `updateRepositoryRuleset`, or `deleteRepositoryRuleset`, and `glab api` to `projects/:id/protected_branches` or a path under it, in any spelling of the address (leading `/`, full URL, query string, trailing `/`, URL-encoded branch or project, numeric project id). Reads of the same addresses stay allowed; organization rulesets and GitLab groups are not covered (GRD-R35, DEC-GRD-04, US-GRD-15).
- The guard keeps appends to `docs/decision-log.md` free and asks before it is replaced or removed. A shell append (`>>`, `&>>`, `tee -a`) and an Edit or MultiEdit call go through as before; a Write call (which replaces the whole file), a `>` redirect (`>|`, `&>`, a numbered descriptor too), `tee` without `-a`, `cp` or `mv` onto it, `mv` or `rm` of it, `truncate`, `sed -i`, `perl -i`, `git checkout` and `git restore` of it now ask. A copy of it (it is only read) and `touch` or `chmod` on it still go through. Code run by an interpreter that names it is unchanged (GRD-R34, DEC-GRD-04, US-GRD-16 and US-GRD-18).
- `init.py update --host <another host>`, which switches the installed host's files but never writes `kitchen.yml`, now says that `host:` in `kitchen.yml` must be set to the new host, in its plan (on `--dry-run` too) and again after a real run. An update with the same host or no `--host` says nothing. `init.py doctor`'s warning for a host that differs from the installed one now offers both directions: set `host:` in `kitchen.yml` to the installed host, or run `update --host <the other host>` (INST-R37, INST-R31, DEC-INST-01, US-INST-25).
- The `/define` skill tells the agent to read `playbooks/define.md` in full first, then `backlog/README.md` and `AGENTS.md`, with the file-read tool, one file per call, never combined with other commands in one shell call, so a combined call no longer overflows into a saved file that is read twice.

### Fixed

- `init.py` now reports a `kitchen.lock` whose `version` is missing or is not `X.Y.Z` (three dot-separated numbers, an optional leading `v`), or whose `options` is not a table, as `error: kitchen.lock … Restore it from git history.` on standard error with exit 1, like the other broken locks; `update` used to end in a traceback for a version such as `main`, and accepted `1.2` and a lock with no version. `doctor` reads the lock the same way, so it reports such a lock as `FAIL  kitchen.lock unreadable`. A lock with no `options` key is still read as an empty table (INST-R36, DEC-INST-04, US-INST-27).
- The commit sha check behind the merge command (`hosts.py`, both hosts) now matches the whole value, so a 40-character sha followed by a newline raises `ValueError` before any host CLI runs; it used to be accepted. An exact 40-character sha builds the same command as before (HOST-R27, DEC-HOST-02, US-HOST-14).
- A host CLI (`gh` or `glab`) that exits 0 but prints output that is not JSON (a banner, an error page, a cut-off document, or text after the JSON), when the scripts list the open change requests, read a change request, or read a GitLab pipeline's jobs, is now reported as a host error naming the command, where `deliver.py` used to end in a traceback. `next` and `status` already turn a host error into their own message. Empty list output still counts as no open change requests (HOST-R26, DEC-HOST-01, US-HOST-13).
- `backlog_check.py --gaps` no longer reports an installed but undefined project as fully defined. It now lists a missing or skeleton-only `docs/product.md`, a project with no requirements, and existing code while no epic claims any with `code:`.

### Migration notes

- After updating, `backlog_check.py` fails on open DECs whose options lack `For:` or `Against:` lines, open DECs that already have an `## Outcome`, and `done` or `deferred` DECs without one. Add the lines or the section (the format is in `backlog/README.md`, Decision).
- After updating, a call that writes after one of those `cd`s now asks, even to a folder that is not protected, for example `(cd /tmp; echo x > notes.txt)`. Write before the `cd`, or use a plain `cd` to a known folder.
- After updating, commands that only mention a `config` file or folder, such as `git add config`, no longer ask. Nothing to do; `git config` itself asks as before.
- After updating, a `gh api graphql` call with `deleteRef` is refused, even with `KITCHEN_GUARD_SANDBOX=1`. Delete a branch yourself, outside the agent.
- After updating, a `kitchen.lock` that Test Kitchen wrote is not affected. One edited or damaged by hand is refused if its `version` is missing or not `X.Y.Z` (`1.2` was accepted before) or its `options` is `null`, a list, or a string (`null` and `[]` were accepted before); restore it from git history, as the error says.
- After switching hosts with `update --host <host>`, set `host:` in `kitchen.yml` to the new host yourself; the update prints a line saying so. Until you do, `doctor` warns about the difference and offers both directions.
- After updating, a merge whose head sha ends in a newline is refused (it was accepted). Pass the sha exactly as `deliver.py merge-command` prints it; nothing else to change.
- After updating, a host CLI that prints output that is not JSON stops `deliver.py` with a host error naming the command (it was a traceback). Run the named command yourself to see what it prints; nothing else to change.
- After updating, replacing or removing `docs/decision-log.md` asks: a Write call to it, `echo … > docs/decision-log.md`, `rm`, and the like. Add entries with an Edit or MultiEdit call or a shell append (`>>`, `tee -a`), which still go through.
- After updating, a host API write to branch protection or rulesets is refused, even with `KITCHEN_GUARD_SANDBOX=1`. Change them yourself, outside the agent, or in the host's settings page.
- After updating, `git apply`, `patch`, and `git reset --hard` ask. Run them yourself, or use the read-only forms (`git apply --check`, `patch --dry-run`) to look first.
- After updating, steps a subagent ran that the guard asks about (protected edits, git settings, host writes, force pushes) are refused in the subagent; run them from the main session, where you are asked.
- After updating, `--gaps` may list new lines for projects that never filled `docs/product.md`, defined no requirements, or gave no epic `code:` globs. Close them with `/define` (`new`, `adopt`, or `sweep`).

## 0.1.0 — 2026-11-25

### Added

- Conventions for requirements (`docs/requirements/<CODE>-<name>.md`, IDs such as `PAY-R03`, `(observed in code)` and `(superseded …)` markers), architecture decisions (`docs/architecture/ADR-nnn-<slug>.md`), and the decision log (`docs/decision-log.md`).
- Tickets in `backlog/`: epics, stories, tasks, decisions, and spikes, with stable IDs, YAML frontmatter, acceptance criteria numbered for good, open questions with interim behavior, readiness rules, optional priority, release slices, hotfix and bug-fix fields.
- Test tags in two equivalent forms, `[US-PAY-03/AC2]` and `us_pay_03_ac2`, read from JUnit XML, so any language can prove a criterion.
- `kitchen.yml` with three required keys (`tests`, `code`, `test_command`) and optional ones (`check_command`, `verify`, `host`, `autonomy`, `split_threshold`, `self_contained_tickets`, `releases`, `ignore`).
- `scripts/backlog_check.py`: validation, requirement coverage, `--gaps`, `--refine`, `--test-debt`, change-request description checks, `--self-test`.
- `scripts/deliver.py`: `next`, `context`, `pr-body`, `gate red`, `record`, `gate pr`, `gate merge`, `merge-command`, `check`, `status`, `release-notes`, `--self-test`.
- Host adapters for GitHub (`gh`), GitLab (`glab`), and a manual host where a person merges.
- Playbooks: `playbooks/deliver.md` (the 14-step delivery process with variants for tasks, bug fixes, hotfixes, spikes, and decisions), `playbooks/define.md` (modes new, change, sweep, refine, adopt, slice, bug, hotfix, ask), and `playbooks/review.md` (the fresh-context reviewer in plan, tests, diff, and ticket modes).
- Autonomy levels: `merge` (the agent merges on green), `pr` (a person merges), `supervised` (a person also approves the plan and the tests).
- Claude Code integration: `/deliver` and `/define` skills, the `ticket-reviewer` agent, and the guard hook that refuses unsafe pushes and any merge the gate has not passed.
- CI templates: a GitHub Actions workflow and a GitLab CI pipeline, each with a `check` job.
- `init.py`: install (with guessed answers, a plan, `--dry-run`, side-by-side copies instead of overwrites, and `kitchen.lock`), `update` (keep / take / diff on conflicts, migration notes), and `doctor`.
- `AGENT-INSTALL.md`: instructions an AI agent follows to install Test Kitchen.
- The user guide in `guide/` and `kitchen.yml` examples in `examples/`.
- The `test-kitchen: no-trace` marker: a file holding example tickets as data (tests of a tool that handles tickets) is left out of the trace scans, and its tags prove nothing. Test Kitchen's own files listed in `kitchen.lock` are never scanned.
- Gates that see merge commits: code written inside a merge (a conflict resolution after the review, an implementation before the freeze) counts as a change, and a clean merge of the default branch still passes.
- A change request with no ticket that touches code or tests needs a final review.

### Migration notes

- None: first release.
