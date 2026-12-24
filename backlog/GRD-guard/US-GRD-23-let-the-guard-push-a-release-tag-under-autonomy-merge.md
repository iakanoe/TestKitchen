---
id: US-GRD-23
type: story
title: Let the guard push a release tag under autonomy merge
epic: EP-GRD
source_reqs: [GRD-R48, GRD-R42, GRD-R44]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
replaces: [US-GRD-20/AC2]
---

As a maintainer who lets the agent merge on green, I want the agent to push a plain release tag, so that a release runs in the same automated flow as define and deliver.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. AC6 restates in full the criterion of US-GRD-20 it replaces, with the one tag exception.

- AC1: Given `autonomy: merge` (or no `autonomy` key), an annotated local tag `vX.Y.Z` (three numbers) whose commit is on `<remote>/<default>`, and the project's own checkout, when an agent runs `git push <remote> vX.Y.Z`, optionally with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, or `--verbose` in any position, from the project root or a subfolder, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC2: Given the tag of AC1, when `autonomy` is `pr` or `supervised`, or the project does not load (GRD-R43), and an agent runs that push, then the guard denies it.
- AC3: Given a tag push in any of these forms: forced (`-f`, any `--force…` option, `--force-with-lease`, or a `+` before the tag), `--delete`, `:vX.Y.Z`, `--tags`, `--follow-tags`, `--all`, `--mirror`, `refs/tags/vX.Y.Z`, several tags, a tag together with a branch, or another option such as `--no-verify`, when it runs, then the guard denies it.
- AC4: Given a tag whose name is not `vX.Y.Z` (`latest`, `v1.2`, `v1.2.3-rc1`, `V1.2.3`), a lightweight tag, a tag that does not exist locally, or a tag whose commit is not on `<remote>/<default>`, when an agent runs `git push <remote> <tag>`, then the guard denies it and the message names the reason.
- AC5: Given a remote other than the configured one, a push run outside the project's own checkout, or `remote.<remote>.push` or `remote.<remote>.mirror` set (GRD-R42), when an agent runs an otherwise allowed tag push, then the guard denies it, as it does for a branch.
- AC6: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix, a branch that does not exist locally (a tag push that AC1 allows excepted), a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it, and a push of the default branch names that branch in the message. When the configured remote is known, the push denial's message, and the `git push [-u] <remote> <branch>` help line printed with every denial, name `<remote>`, not `origin`. With `remote: my.remote`, a branch named `myXremote/x` is not refused as a `<remote>/` prefix.

## Notes

- Decided by the owner on 2026-12-24 (DEC-GRD-09, option (a), after being told the rule is on by default because `autonomy` defaults to `merge`, CONF-R06; decision-log entry "Releases run in the same flow as define and deliver"). GRD-R48 supersedes GRD-R46.
- This story replaces US-GRD-20/AC2: a tag name is "a branch that does not exist locally", which AC2 denies. The frozen push tests of US-GRD-20 that pin that denial change only where they contradict AC1, each change justified in the delivery.
- A forced branch push stays as GRD-R08 says (it asks). A forced tag push is denied (AC3).
- The guard does not ask the remote whether a tag exists: git refuses to replace a remote tag without a force. The commit check reads the local `<remote>/<default>` ref, so a release run fetches first (US-GRD-21 allows the fetch).
- The guard is a security boundary; edits to it need the person's review at delivery as for every guard ticket.

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
