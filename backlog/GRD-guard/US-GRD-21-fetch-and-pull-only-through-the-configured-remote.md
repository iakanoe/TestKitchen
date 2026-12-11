---
id: US-GRD-21
type: story
title: Fetch and pull only through the configured remote
epic: EP-GRD
source_reqs: [GRD-R41, GRD-R43, GRD-R44, GRD-R45, CONF-R32]
blocked_by: [US-CONF-19]
owner: Ianick Noejovich
assignee_type: either
status: draft
replaces: [US-GRD-02/AC3, US-GRD-01/AC5]
---

As a project owner whose git remote is not named `origin`, I want the guard to keep a call that names a push or a merge to the workflow's own programs, to allow a fetch and a pull only through the remote `kitchen.yml` names, and to deny them when it cannot read `kitchen.yml`, so that nothing is fetched from or merged out of another source.

## Acceptance criteria

- AC1: Given a call that names a push or a merge, when it also runs a program outside the workflow list (a shell, a wrapper such as `env` or `timeout`, an interpreter, `rg --pre`, `sort`), a git subcommand or option outside the list (`git -C`, `git merge -s`, `git log --output`), or a `git fetch` or `git pull` with an option outside AC2's list (`--upload-pack`, say), then the guard denies it.
- AC2: Given a call that names a push or a merge, when it runs `git fetch <remote> [<branch>...]` or `git pull <remote> [<branch>...]`, each optionally with `-q`, `--quiet`, `-p`, `--prune`, `--tags`, `--ff-only`, or `--no-rebase` in any position, and each branch word made only of letters, digits, `.`, `_`, `/`, and `-`, starting with a letter or digit, and without the prefixes `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, and `<remote>/` (the default branch and `HEAD` are allowed, no branch is needed, existence is not required), then the guard lets it through; when it runs a bare `git fetch` or `git pull` (no remote, or only options), names a remote other than the configured one (`origin` too, while `remote: upstream`), or has a branch word that the rule refuses, then the guard denies it, and the denial's help line names `<remote>`, not `origin`. With `remote: my.remote`, a branch named `myXremote/x` is not refused as a `<remote>/` prefix. In a call that names neither a push nor a merge, a fetch or pull of any form goes through, unless AC3 applies. `<remote>` is the configured remote (CONF-R30).
- AC3: Given an invalid or missing `kitchen.yml` (an invalid `remote` included), a missing or broken framework script, an unreadable `kitchen.lock`, or a `CLAUDE_PROJECT_DIR` without the framework, when a call that names a push or a merge runs, or a fetch or a pull (a `git fetch` or `git pull` found in the same places as a push or a merge under US-GRD-02/AC6, after git's global options, and the dashed `git-fetch` and `git-pull`), whether or not the call names a push or a merge, then it is denied with a message naming the load error, even when another rule of this story or of US-GRD-02 would also deny it, while `ls`, `git status`, `gh pr view`, `echo git fetch`, `git log --grep=fetch`, edits outside protected paths, and decision-log edits go through and protected edits still ask.

## Notes

- Implements DEC-CONF-04, option (b), with the stricter fetch and pull rule the person chose on 2026-12-10 (decision log, "A broken kitchen.yml also denies fetch and pull"), and the split of US-GRD-20 at refinement on 2026-12-11 (decision log, "Split the guard story").
- Replaces US-GRD-02's third criterion (a compound one: AC1 restates its program, subcommand, and option parts, and AC2 its fetch and pull source part) and US-GRD-01's fifth (an adopted criterion that said a push or a merge, and not a fetch or a pull, which AC3 restates). They are crossed out when this story is delivered.
- The branch words follow the shape of a push's branch (US-GRD-20/AC2): the person chose that reading on 2026-12-10 over also requiring the branch to exist. Both the `origin/` and the `<remote>/` prefix are refused, which keeps today's refusal of `origin/` and adds the configured remote's. The prefixes `tags/` and `remotes/` are refused today too (the guard's branch pattern), so GRD-R41's "`refs/`-style prefix" covers them. Options are allowed in any position, as the guard allows them today.
- The branch-word shape of AC2 is the person's decision of 2026-12-10 (decision log); GRD-R45 says only "a word that is not a branch name", so the change request proposes writing the shape into GRD-R45, and until a person agrees the decision log entry is the source.
- The guard's allowlist stays fixed in the guard (GRD-R45); only the remote's name comes from `kitchen.yml`.
- Security: changing `remote` edits a protected path, so a person is asked first (GRD-R19).

## Open questions

- None. The rules are fixed by GRD-R41 and GRD-R43 to GRD-R45.
