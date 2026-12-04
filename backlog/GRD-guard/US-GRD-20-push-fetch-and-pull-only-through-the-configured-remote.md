---
id: US-GRD-20
type: story
title: Push, fetch, and pull only through the configured remote
epic: EP-GRD
source_reqs: [GRD-R38, GRD-R39, GRD-R40, GRD-R41, GRD-R42, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-GRD-03/AC1, US-GRD-03/AC2, US-GRD-03/AC4, US-GRD-02/AC3, US-GRD-02/AC4]
---

As a project owner whose git remote is not named `origin`, I want the guard to allow a push, fetch, and pull only through the remote `kitchen.yml` names, so that an agent can use the workflow without a rename, and nothing lands anywhere else.

## Acceptance criteria

- AC1: Given an existing local branch other than the default branch, when an agent runs `git push <remote> <branch>`, `git push -u <remote> <branch>`, or `git push --set-upstream <remote> <branch>` from the project root or a subfolder, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC2: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, or `<remote>/` prefix, a branch that does not exist locally, a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it, and a push of the default branch names that branch in the message.
- AC3: Given `remote.<remote>.push` or `remote.<remote>.mirror` is set in the project's git configuration for the configured remote, when any push runs, then the guard denies it; once the setting is removed, the same push goes through. The same setting on another remote does not deny a push to the configured one.
- AC4: Given a call that names a push or a merge and runs `git fetch` or `git pull` from the configured remote by branch name, when it runs, then the guard lets it through; with another source, or an option such as `--upload-pack`, then the guard denies it.
- AC5: Given the workflow's own command blocks (committing and pushing a branch, opening a draft change request with `gh pr create` or `glab mr create`, fetching and merging `<remote>/<default>`, writing the record and running `backlog_check.py` and `deliver.py gate pr` before the push, watching checks), when they run, then they go through.
- AC6: Given a `kitchen.yml` that cannot be read or whose `remote` is invalid, when a push, fetch, or pull runs, then the guard denies it with the load error, and other commands and edits outside protected paths go on.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and every criterion behaves as the replaced ones did.
- Replaces US-GRD-03/AC1, AC2, and AC4 and US-GRD-02/AC3 and AC4, which name `origin` as the fixed remote. They are crossed out when this story is delivered. US-GRD-03/AC3 (a push from another checkout) and the rest of US-GRD-02 do not name a remote and stay live.
- The guard's allowlist stays fixed in the guard (GRD-R40); only the remote's name comes from `kitchen.yml`. A `kitchen.yml` that cannot be loaded already denies every push and merge (GRD-R03); AC6 adds fetch and pull, and an invalid `remote`.
- Security: changing `remote` edits a protected path, so a person is asked first (GRD-R19). The setting selects a remote by name only; the remote's URL stays in git configuration, which the guard already protects (GRD-R18).

## Open questions

- None. The guard's rules are fixed by GRD-R38 to R42.
