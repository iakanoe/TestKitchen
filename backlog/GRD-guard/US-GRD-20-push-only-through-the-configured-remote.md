---
id: US-GRD-20
type: story
title: Push only through the configured remote
epic: EP-GRD
source_reqs: [GRD-R39, GRD-R46, GRD-R42, GRD-R44, CONF-R34]
blocked_by: [US-CONF-19, US-CONF-20, US-GRD-21]
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-11
replaces: [US-GRD-03/AC1, US-GRD-03/AC2, US-GRD-03/AC4, US-GRD-02/AC4]
---

As a project owner whose git remote is not named `origin`, I want the guard to allow a push only through the remote `kitchen.yml` names, so that an agent can use the workflow without a rename, and nothing lands anywhere else.

## Acceptance criteria

- AC1: Given an existing local branch other than the default branch, when an agent runs `git push <remote> <branch>`, `git push -u <remote> <branch>`, or `git push --set-upstream <remote> <branch>`, each optionally with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, or `--verbose` in any position, from the project root or a subfolder, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC2: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix, a branch that does not exist locally, a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it, and a push of the default branch names that branch in the message. When the configured remote is known, the push denial's message, and the `git push [-u] <remote> <branch>` help line printed with every denial, name `<remote>`, not `origin`. With `remote: my.remote`, a branch named `myXremote/x` is not refused as a `<remote>/` prefix.
- AC3: Given `remote.<remote>.push` or `remote.<remote>.mirror` is set in the project's git configuration for the configured remote, when any push runs, then the guard denies it, naming that setting (`remote.<remote>.push`, not `remote.origin.push`); once the setting is removed, the same push goes through. The same setting on another remote does not deny a push to the configured one, and `remote.myXremote.push` does not deny a push to a remote named `my.remote`.
- AC4: Given the workflow's own command blocks (committing and pushing a branch, opening a draft change request with `gh pr create` or `glab mr create`, fetching and merging `<remote>/<default>`, writing the record and running `backlog_check.py` and `deliver.py gate pr` before the push, watching checks), written with `<remote>` for the configured remote, when they run with `remote` unset and with `remote: upstream`, then they go through.

## Notes

- Implements DEC-CONF-04, option (b). With no `remote` key the remote is `origin` and every criterion behaves as the replaced ones did. The fetch and pull rules and the broken-configuration rule are in US-GRD-21 (split from this story at its refinement, 2026-12-11); AC4's command blocks include the fetch and merge of `<remote>/<default>`, which US-GRD-21/AC2 allows.
- Replaces four criteria of US-GRD-03 and US-GRD-02 (listed in `replaces:`). They are crossed out when this story is delivered. US-GRD-03/AC3 (a push from another checkout) stays live and carries the checkout half of GRD-R42; US-GRD-03/AC5 (a force push asks) stays live, and the guard's wording of that ask is listed by SPK-DLV-07.
- AC2's message clause is derived from CONF-R34 ("wherever the workflow names a git remote, it means the configured remote"); the person confirms it with this story's criteria. It covers the push denial and the help line that every denial prints, including the denials US-GRD-21 owns. When the guard cannot know the remote (a load failure, US-GRD-21/AC3), the help line stays as it is.
- AC1's long options `--quiet` and `--verbose` are in the guard today; GRD-R46 (written 2026-12-11, replacing GRD-R41) lists them. This story waits for US-GRD-21 because AC4's blocks include the fetch of `<remote>/<default>`, which US-GRD-21/AC2 allows.
- The guard's allowlist stays fixed in the guard (GRD-R47, US-GRD-21); only the remote's name comes from `kitchen.yml`.
- The guard's other texts that name `origin` (comments and docstrings, the force-push ask, the `glab mr create --push` text) are listed by SPK-DLV-07, and the playbooks' own command blocks use `<remote>` in AC4's tests until its follow-ups land.
- Security: changing `remote` edits a protected path, so a person is asked first (GRD-R19). The setting selects a remote by name only; the remote's URL stays in git configuration, which the guard already protects (GRD-R18).

## Open questions

- None. The guard's push rules are fixed by GRD-R39, GRD-R46, GRD-R42, and GRD-R44.
