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
- AC2: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix, a branch that does not exist locally, a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it, a push of the default branch names that branch in the message, and the message's example command names `<remote>`, not `origin`.
- AC3: Given `remote.<remote>.push` or `remote.<remote>.mirror` is set in the project's git configuration for the configured remote, when any push runs, then the guard denies it; once the setting is removed, the same push goes through. The same setting on another remote does not deny a push to the configured one, and `remote.myXremote.push` does not deny a push to a remote named `my.remote`.
- AC4: Given a call that names a push or a merge, when it runs `git fetch <remote> [<branch>...]` or `git pull <remote> [<branch>...]`, each optionally with `-q`, `--quiet`, `-p`, `--prune`, `--tags`, `--ff-only`, or `--no-rebase` before the remote, and each branch word being free of a leading `-` or `+`, a `:`, a `*`, and the prefixes `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, and `<remote>/` (the default branch and `HEAD` are allowed, no branch is needed, existence is not required), then the guard lets it through; when it runs a bare `git fetch` or `git pull` (no remote, or only options), names a remote other than the configured one (`origin` too, while `remote: upstream`), or has a branch word that the list refuses, then the guard denies it. In a call that names neither a push nor a merge, a fetch or pull of any form goes through, unless AC6 applies.
- AC5: Given the workflow's own command blocks (committing and pushing a branch, opening a draft change request with `gh pr create` or `glab mr create`, fetching and merging `<remote>/<default>`, writing the record and running `backlog_check.py` and `deliver.py gate pr` before the push, watching checks), written with `<remote>` for the configured remote, when they run with `remote` unset and with `remote: upstream`, then they go through.
- AC6: Given an invalid or missing `kitchen.yml` (an invalid `remote` included), a missing or broken framework script, an unreadable `kitchen.lock`, or a `CLAUDE_PROJECT_DIR` without the framework, when a call that names a push or a merge runs, or a fetch or a pull (a `git fetch` or `git pull` found in the same places as a push or a merge under US-GRD-02/AC6, after git's global options, and the dashed `git-fetch` and `git-pull`), whether or not the call names a push or a merge, then it is denied with a message naming the load error, while `ls`, `git status`, `gh pr view`, `echo git fetch`, `git log --grep=fetch`, edits outside protected paths, and decision-log edits go through and protected edits still ask.

## Notes

- Implements DEC-CONF-04, option (b), with the stricter fetch and pull rule the person chose on 2026-12-10 (decision log, "A broken kitchen.yml also denies fetch and pull"). With no `remote` key the remote is `origin` and AC1, AC2, AC3, and AC5 behave as the replaced criteria did; AC4 and AC6 are new behavior.
- Replaces five criteria of US-GRD-03, US-GRD-02, and US-GRD-01 (listed in `replaces:`; the last is an adopted criterion that said a push or a merge, and not a fetch or a pull). They are crossed out when this story is delivered. US-GRD-03/AC3 (a push from another checkout) stays live and carries the checkout half of GRD-R42.
- US-GRD-02/AC3 stays live for what it names without a remote: programs outside the workflow list, git subcommands and options outside the list, and a fetch or pull with an option such as `--upload-pack`. Its clause "another source" overlaps AC4's remote rule; AC4 owns the configured-remote rule (the allowed forms, the bare forms, and `origin` while `remote: upstream`), the tests for it are tagged to AC4, and the person is asked to confirm the overlap when the story is refined, since a done ticket cannot be edited to cut the clause.
- The branch words follow a push's shape rules (AC2): the person chose that reading on 2026-12-10 over also requiring the branch to exist. Both the `origin/` and the `<remote>/` prefix are refused, which keeps today's refusal of `origin/` and adds the configured remote's. The prefixes `tags/` and `remotes/` are refused today too (the guard's branch pattern), so GRD-R41's "`refs/`-style prefix" covers them.
- The guard's allowlist stays fixed in the guard (GRD-R45); only the remote's name comes from `kitchen.yml`.
- AC2's last clause covers the push denial message and the help text the guard prints. The guard's other texts that name `origin` (comments and docstrings, the force-push ask, the `glab mr create --push` text) are listed by SPK-DLV-07, and the playbooks' own command blocks use `<remote>` in AC5's tests until its follow-ups land.
- Security: changing `remote` edits a protected path, so a person is asked first (GRD-R19). The setting selects a remote by name only; the remote's URL stays in git configuration, which the guard already protects (GRD-R18).

## Open questions

- None. The guard's rules are fixed by GRD-R39 and GRD-R41 to R45. The overlap with US-GRD-02/AC3 is for the person to confirm at refinement (see the Notes).
