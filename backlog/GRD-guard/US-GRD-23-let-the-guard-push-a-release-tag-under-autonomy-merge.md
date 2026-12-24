---
id: US-GRD-23
type: story
title: Let the guard push a release tag under autonomy merge
epic: EP-GRD
source_reqs: [GRD-R48, GRD-R42, GRD-R44, GRD-R39, CONF-R06, CONF-R07, CONF-R34]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
replaces: [US-GRD-20/AC1, US-GRD-20/AC2]
---

As a maintainer who lets the agent merge on green, I want the agent to push a plain release tag, so that a release runs in the same automated flow as define and deliver.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this story is `ready`. AC5 and AC6 restate in full the criteria of US-GRD-20 they replace (AC1 and AC2). AC5 adds that the branch's name is not of the form `vX.Y.Z`. AC6 adds that a word of the form `vX.Y.Z` is judged by AC1 and AC4, that a word not of that form is a branch even when a local tag has its name, and the options `--delete`, `--tags` and `--follow-tags` by name (GRD-R48 denies them); it holds everything US-GRD-20/AC2 held.

- AC1: Given `autonomy: merge` (or no `autonomy` key, CONF-R06), an annotated local tag `vX.Y.Z` (three numbers in ASCII digits, none with a leading zero, so `v0.2.0` and `v1.0.0` are tag words and `v01.2.3` is not) with no local branch of the same name, whose commit is reachable from the local ref `<remote>/<default>` (`<default>` as the guard detects it for AC6), when an agent runs `git push <remote> vX.Y.Z`, optionally with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, or `--verbose` in any position, from the project root or a subfolder of the project's own checkout, as US-GRD-03/AC3 requires, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC2: Given any word of the form `vX.Y.Z` and `autonomy: pr` or `autonomy: supervised` (CONF-R07), when an agent runs `git push <remote> <word>`, then the guard denies it, whatever the tag is, and the message names `autonomy` and its value; this check comes before the reasons of AC4. A project that does not load is denied for every push by US-GRD-21/AC3, not here.
- AC3: Given a tag push in any of these forms: forced (`-f`, any `--force…` option, `--force-with-lease`, or a `+` before the tag), `-u`, `--set-upstream`, `:vX.Y.Z`, several tags, a tag together with a branch, `refs/tags/vX.Y.Z`, or the refspec `vX.Y.Z:refs/heads/main`, when it runs, then the guard denies it. The generic forms (`--delete`, `--tags`, `--follow-tags`, `--all`, `--mirror`, a wildcard, `HEAD`, another option such as `--no-verify`) are denied by AC6, whose tests include a tag-shaped example of each.
- AC4: Given `autonomy: merge` and a word of the form `vX.Y.Z` (such a word is always a tag push, never a branch push), when an agent runs `git push <remote> <word>` and there is no local tag of that name, or the tag is lightweight, or a local branch has the same name, or the local ref `<remote>/<default>` does not exist, or the tag's commit is not reachable from it, or the tag, after following an annotated tag to what it finally points at, is not a commit, then the guard denies it, and the message names the tag and the first reason that applies, in this order, with these words: `no local tag`, `lightweight`, `not a commit` (checked before any reachability), `same name as a local branch`, `fetch` (together with `<remote>/<default>`, for the missing ref), and `not on <remote>/<default>` (with the real names, for example `not on origin/main`).
- AC5: Given an existing local branch other than the default branch whose name is not of the form `vX.Y.Z`, when an agent runs `git push <remote> <branch>`, `git push -u <remote> <branch>`, or `git push --set-upstream <remote> <branch>`, each optionally with `-n`, `--dry-run`, `-q`, `--quiet`, `-v`, or `--verbose` in any position, from the project root or a subfolder, then the guard lets it through. `<remote>` is the configured remote (CONF-R30).
- AC6: Given a push that names the default branch (in any case, including a default branch detected from `<remote>/HEAD` such as `trunk`), a refspec, a wildcard, `HEAD`, a `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` prefix, a branch that does not exist locally (a word of the form `vX.Y.Z` excepted: AC1 and AC4 judge it; a word not of that form, such as `v1.2`, `v01.2.3`, `v1.2.3-rc1`, `V1.2.3`, `1.2.3` or `latest`, is a branch even when a local tag has that name), a remote other than the configured one (`origin` too, when `remote: upstream`), several branches, no branch, `--delete`, `--tags`, `--follow-tags`, `--all`, `--mirror`, or another option such as `--no-verify`, when it runs, then the guard denies it (its tests include a tag-shaped example of each generic form named in AC3), and a push of the default branch names that branch in the message. When the configured remote is known, the push denial's message, and the `git push [-u] <remote> <branch>` help line printed with every denial, name `<remote>`, not `origin`. With `remote: my.remote`, a branch named `myXremote/x` is not refused as a `<remote>/` prefix.

## Notes

- Decided by the owner on 2026-12-24 (DEC-GRD-09, option (a), after being told the rule is on by default because `autonomy` defaults to `merge`, CONF-R06; decision-log entry "Releases run in the same flow as define and deliver"). GRD-R48 supersedes GRD-R46. The owner's answers at refinement are the tag-or-branch rule and the reachable-from reading of "on `<remote>/<default>`" (decision-log entry "Release tickets are refined"); the exact words of the messages in AC2 and AC4, and their order, are the agent's proposal for a person to confirm.
- This story replaces US-GRD-20/AC1 and AC2: a tag name is "a branch that does not exist locally", which AC2 denies, and a local branch named like a tag is allowed by AC1. The frozen push tests of US-GRD-20 that pin those behaviors change only where they contradict AC1 or AC4, each change justified in the delivery, and tests tagged `US-GRD-20/AC1` or `US-GRD-20/AC2` move to `US-GRD-23/AC5` and `AC6` when those criteria are crossed out, since a tag must name a live criterion. US-GRD-21's Notes cite US-GRD-20/AC2 for the shape of a branch word; the delivery repoints that reference to AC6, and the exception does not reach fetch and pull (`git fetch <remote> v1.2.3` stays a plain word under US-GRD-21/AC2).
- A tag push also stays under criteria that already hold for every push, which this story does not restate: US-GRD-20/AC3 (a push while `remote.<remote>.push` or `remote.<remote>.mirror` is set) and US-GRD-03/AC3 (a push from another checkout) apply to a tag push unchanged. Their tests include a tag push, tagged with those criteria; AC1's "the project's own checkout" is the same condition, restated so the allowed case is whole.
- A forced branch push stays as GRD-R08 says (it asks). A forced tag push is denied (AC3).
- The guard does not ask the remote whether a tag exists: git refuses to replace a remote tag without a force. The commit check reads the local `<remote>/<default>` ref, so a release run fetches first (US-GRD-21 allows the fetch); a missing ref denies with `fetch` (AC4).
- A call that creates the tag and pushes it in one command (`git tag -a v1.2.3 … && git push origin v1.2.3`) is denied, because the tag does not exist yet when the guard reads the call; the release playbook (TASK-DLV-11) runs them as two calls.
- The guard is a security boundary; edits to it need the person's review at delivery as for every guard ticket.

## Open questions

- None. A person confirms the words and order of the denial messages of AC2 and AC4 before the story is `ready` (Notes).
