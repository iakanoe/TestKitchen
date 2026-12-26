---
id: TASK-INST-05
type: task
title: Move the latest tag with a workflow
epic: EP-INST
source_reqs: [INST-R48]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Add a GitHub Actions workflow that points the tag `latest` at the newest release tag, so the install lines of `README.md`, `AGENT-INSTALL.md`, and `guide/install.md` (US-INST-32) always reach the newest release without a person moving a tag by hand. Decided by the owner on 2026-12-24 (DEC-INST-05, decision-log entry "Install lines follow a moving latest tag"); refined on 2026-12-24, when the owner chose that `latest` moves only to the highest version (decision-log entry "Release tickets are refined").

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: A workflow file in `.github/workflows/` runs on `push` of tags matching `v*` and on `workflow_dispatch` with a `tag` input; the `v*` filter is deliberate, since any other pushed tag must change nothing and so needs no run. The workflow decides from the tag's name and the tags that exist.
- AC2: Given a tag that exists, is of the form `vX.Y.Z` (three numbers in ASCII digits, none with a leading zero), and is the highest such tag by number (the three parts compared as integers, so `v0.10.0` is higher than `v0.9.0`), when the workflow runs for it, then the lightweight tag `latest` points at that tag's commit (the commit an annotated tag points to), created when it does not exist and moved when it does. "Highest" is judged again immediately before the move, so a run that started earlier cannot move `latest` back after a higher tag has been pushed.
- AC3: Given a pushed tag that is not of the form `vX.Y.Z`, or is of that form but is not the highest, or no longer exists when the run starts, when the workflow runs, then it succeeds and `latest` does not change. Given a hand run, then the workflow checks in this order and fails at the first problem with a message containing the words in brackets: the `tag` input is empty (`empty`), the name is not of that form (`not of the form`), the tag does not exist (`does not exist`). Given a hand run for a `vX.Y.Z` tag that is not the highest, then it succeeds and `latest` does not change.
- AC4: After the workflow is merged, the tag `latest` exists on the remote and points at the commit of the highest `vX.Y.Z` tag at that time, made by running the workflow by hand once. It is shown at the verify step of the delivery, after the merge, by `git ls-remote origin refs/tags/latest "refs/tags/<highest>^{}"`, whose two lines carry the same commit (for a lightweight tag the second pattern is `refs/tags/<highest>`), and the delivery record states which tag was the highest and who started the run.

## Notes

- A new workflow is a platform change: it needs the owner's yes at delivery, and the delivery logs it.
- Implementation constraints, not criteria: the job asks the token only for `contents: write` (declaring any permission sets the others to none, verified in GitHub's documentation on 2026-12-24) and uses only the automatic token, no stored secret; the pushed tag name and the `tag` input reach the shell through an environment variable, never interpolated into the script, because a tag name is text a contributor chooses.
- Not confirmed in GitHub's documentation, so the first run is the check: that a workflow can force-move an existing tag, and that a tag moved by `GITHUB_TOKEN` starts no other workflow. When the token cannot move the tag, the delivery stops and asks; nothing falls back to a person's secret.
- A tag pushed on a commit that predates the workflow file does not start it, which is why `v0.2.0` needs the hand run (AC4). Runs for tags pushed close together are serialized (a `concurrency` group that does not cancel a started run) and re-check the highest tag before the move (AC2), so the highest tag wins whichever run finishes last. GitHub starts no event when more than three tags are pushed at once, so a release pushes its tag alone.
- The repository's ruleset "Protect main" targets branches only (checked 2026-12-24), so no tag rule blocks the move.
- GitHub serves raw files with `max-age=300` (checked 2026-12-24), so a moved `latest` can take up to five minutes to show in `raw.githubusercontent.com`.
- `init.py` is not changed: it installs the exact tag of its own `VERSION` and has no "latest" lookup (decision log, "Installer choices made while building v0.1").
- Accepted as INST-R48 words it: the highest `vX.Y.Z` tag moves `latest` wherever its commit is, including a commit outside the default branch, because the workflow reads tag names only. The guard keeps the agent from pushing such a tag (US-GRD-23), but a person's push is not checked. A person who wants the workflow to check the branch files a change to INST-R48.
- Who starts the hand run: the agent when the guard lets its `gh workflow run` through, otherwise the owner. The guard's tag-push rule (US-GRD-23) denies the agent a push of `latest`, which is compatible: the workflow moves it, not the agent.
- How each criterion is shown is settled in the plan: the selection logic of AC2 and AC3 should be a script in the repository that a test runs against a throwaway repository with a local `origin`, and the YAML of AC1 can be read by a test; AC4 reads the remote and is shown by the command above in the delivery's review.
- The version badge of `README.md` (TASK-INST-04) reads the repository's tags with `sort=semver` and `filter=v*`, so the tag `latest` should never be the number shown; when the tag `latest` first exists, the delivery looks at `https://img.shields.io/github/v/tag/iakanoe/TestKitchen?sort=semver&filter=v*&label=version` and confirms it still shows the highest `vX.Y.Z`, and files a fix if it does not.

## Open questions

- None. Whether `GITHUB_TOKEN` can force-move a tag is checked by the first run (see Notes); the delivery stops and asks if it cannot.
