---
id: US-GRD-20
type: story
title: Push, fetch, and pull only through the configured remote
epic: EP-GRD
source_reqs: [GRD-R39, GRD-R41, GRD-R42, GRD-R43, GRD-R44, GRD-R45, CONF-R32]
blocked_by: [US-CONF-19, US-CONF-20]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-GRD-03/AC1, US-GRD-03/AC2, US-GRD-03/AC4, US-GRD-02/AC4, US-GRD-01/AC5]
---

As a project owner whose git remote is not named `origin`, I want the guard to allow a push, fetch, and pull only through the remote `kitchen.yml` names, so that an agent can use the workflow without a rename, and nothing lands anywhere else.

## Acceptance criteria

- AC1: Given an existing local branch other than the default branch, when an agent runs `git push <remote> <branch>`, `git push -u <remote> <branch>`, or `git push --set-upstream <remote> <branch>`, each optionally with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, or `--verbose`, from the project root or a subfolder, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC2: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix, a branch that does not exist locally, a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it, and a push of the default branch names that branch in the message.
- AC3: Given `remote.<remote>.push` or `remote.<remote>.mirror` is set in the project's git configuration for the configured remote, when any push runs, then the guard denies it; once the setting is removed, the same push goes through. The same setting on another remote does not deny a push to the configured one, and `remote.myXremote.push` does not deny a push to a remote named `my.remote`.
- AC4: Given a call that names a push or a merge, when it runs `git fetch <remote> [<branch>...]` or `git pull <remote> [<branch>...]`, each branch being a name that AC2's rules allow (no prefix listed there, existence not required), then the guard lets it through; when it runs a bare `git fetch` or `git pull`, names `origin` while `remote: upstream`, or names a word after the remote that those rules refuse, then the guard denies it.
- AC5: Given the workflow's own command blocks (committing and pushing a branch, opening a draft change request with `gh pr create` or `glab mr create`, fetching and merging `<remote>/<default>`, writing the record and running `backlog_check.py` and `deliver.py gate pr` before the push, watching checks), when they run, then they go through.
- AC6: Given an invalid or missing `kitchen.yml` (an invalid `remote` included), a missing or broken framework script, an unreadable `kitchen.lock`, or a `CLAUDE_PROJECT_DIR` without the framework, when a call that names a push or a merge runs, or a `git fetch` or `git pull` (a git command whose subcommand, found after git's global options, is `fetch` or `pull`, found as the guard finds a push or a merge: inside `sh -c`, subshells, and chains), whether or not the call names a push or a merge, then it is denied with a message naming the load error, while `ls`, `git status`, `gh pr view`, `echo git fetch`, `git log --grep=fetch`, edits outside protected paths, and decision-log edits go through and protected edits still ask.

## Notes

- Implements DEC-CONF-04, option (b), with the stricter fetch and pull rule the person chose on 2026-12-10 (decision log, "A broken kitchen.yml also denies fetch and pull"). With no `remote` key the remote is `origin` and AC1, AC2, AC3, and AC5 behave as the replaced criteria did; AC4 and AC6 are new behavior.
- Replaces US-GRD-03/AC1, AC2, and AC4, US-GRD-02/AC4, and US-GRD-01/AC5 (an adopted criterion that said a push or a merge, and not a fetch or a pull). They are crossed out when this story is delivered. US-GRD-03/AC3 (a push from another checkout) stays live and carries the checkout half of GRD-R42.
- US-GRD-02/AC3 stays live for what it names without a remote: programs outside the workflow list, git subcommands and options outside the list, and a fetch or pull with an option such as `--upload-pack`. AC4 here owns the configured-remote rule (the allowed forms, the bare forms, and `origin` while `remote: upstream`), and the tests for it are tagged to AC4.
- Outside a call that names a push or a merge, a fetch or a pull is free, unless AC6 applies (a broken configuration).
- The words after the remote follow the same shape rules as a push's branch (AC2): the person chose that reading on 2026-12-10 over also requiring the branch to exist. Both the `origin/` and the `<remote>/` prefix are refused, which keeps today's refusal of `origin/` and adds the configured remote's.
- The guard's allowlist stays fixed in the guard (GRD-R45); only the remote's name comes from `kitchen.yml`.
- The guard's own messages that name `origin` (the push help, the force-push ask, the `glab mr create --push` text) are not a criterion here; SPK-DLV-07 lists them.
- Security: changing `remote` edits a protected path, so a person is asked first (GRD-R19). The setting selects a remote by name only; the remote's URL stays in git configuration, which the guard already protects (GRD-R18).

## Open questions

- None. The guard's rules are fixed by GRD-R39 and GRD-R41 to R45.
