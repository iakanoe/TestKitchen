# Release

How a project releases a version: from a clean default branch to a pushed, annotated tag and a passed install check. This playbook is the single source of the release process: any AI agent or person follows it as written. In Claude Code, `/release` runs it; other agents are asked to follow this file by name ("Release this project following `playbooks/release.md`."). `playbooks/deliver.md` is the process for change requests, and the release's change request follows its "Other changes" variant; `CONTRIBUTING.md` explains why the process looks like this and what enforces it.

Running `/release`, or following this playbook by name in an agent without slash commands, is the person's request for the release's own steps: the branch, the commit, the push of the branch, the merge and the push of the tag, as running `playbooks/deliver.md` is for a ticket. It is not permission for anything else that `playbooks/deliver.md` lists under "Stop and ask".

The person running you wants you to work without stopping. Stop only where this playbook says to.

## Rules for every step

These apply to every step below, and no step restates them.

- **Stops and asks.** To "stop and ask" is to follow `playbooks/deliver.md` "How to stop": one round with a recommendation, and, headless, print the question and stop.
- **Anything unexpected.** Whenever something is not as this playbook expects (for example a push rejected for a reason other than the guard, a default branch that cannot fast-forward, or a failed `git switch`), stop and ask.
- **`<remote>` and `<default>`.** `<remote>` is the `remote` in `kitchen.yml`, and `origin` when the key is not set. `<default>` is the name of the default branch (`main` unless the repository uses another).
- **The default branch.** It means `<remote>/<default>`, after a fetch, when a step reads its content or history, and the local branch `<default>` when a step checks the working tree or fast-forwards it. Why: the remote is the truth about what is released, and the local branch is what the working tree is on.
- **Release heading.** A heading of the changelog file that the `Releasing` bullet names, matching the heading format the bullet gives for a version number `X.Y.Z` (three numbers in ASCII digits, none with a leading zero). A date or other text after the number is ignored when a space or the end of the heading follows the number, so `0.2.0-rc1`, `0.2.0.1` and `0.2.01` are not `0.2.0`. A heading that does not match, such as `## Unreleased`, is not a release heading. The newest release heading is the topmost one.
- **The highest tag.** The highest tag of the form `vX.Y.Z` (three numbers in ASCII digits, none with a leading zero; any other tag is ignored), compared by number, among the tags in the repository and those `git ls-remote --tags <remote>` lists. A failed `git ls-remote` stops the run and asks. When there is no such tag, any commit counts as new and any valid number is accepted.
- **Tags are never moved or deleted.** On any path, for any reason. Why: a pushed tag is already fetched and cached elsewhere, so moving it makes two different releases of one version. A wrong release is fixed by a new release.
- **Autonomy.** `autonomy` is in `kitchen.yml`. `autonomy: merge` includes a project with no `autonomy` key, because merge is the default.
- **The order of a run.** The `Releasing` bullet (step 1), the fetch (step 2), the check for a release in flight (step 2), then the preconditions of a new release (step 3), then the version number (step 4), and only then anything that changes the repository (steps 5 and 6). Steps 1 to 4 never switch branches or fast-forward; steps 5 and 6 do.
- **Waiting for checks.** Every wait for checks reads the commit's own result. For a change request's latest commit, use the commands of `playbooks/deliver.md` step 12 and its "Host commands"; for a commit on the default branch, use those of step 13. A check still pending means wait and look again. When the host gives no result for the commit (the `manual` host, no CI, or checks that have not started yet, which cannot be told apart), stop, say that CI may not have started or that there is none, ask the person to confirm, and go on only on the person's yes.
- **Headless.** A release is completed in an interactive session, because the number is confirmed in a round with the person. Headless, print what each stop would ask and stop.

## The steps

| Step | Done when |
| --- | --- |
| 1. The `Releasing` bullet | The bullet is found and names everything a run needs |
| 2. Fetch, and a release in flight | Fetched, and nothing of a release in flight found |
| 3. Preconditions | The tree, the branch and the checks are right, and there is something to release |
| 4. The version number | The person confirmed a valid number |
| 5. Prepare and merge | The release is merged, or handed to a person as "ready to merge" |
| 6. Tag, install check, verify | The tag is pushed and the install check has run |

### 1. The `Releasing` bullet

The project's release steps, its version rule, the changelog file and heading format that mark a release, and its install check live in the `Releasing` bullet: the bullet that starts `**Releasing:**` under `## This project` in `AGENTS.md`, with its indented steps. Read it first.

Stop and ask the owner to write what is missing, and do nothing else, when there is no such bullet, or it names no release steps, no changelog file, no heading format that marks a release heading, or no install check. The version rule is optional (step 4 says what happens without one).

### 2. Fetch, and a release in flight

1. Fetch, tags included: `git fetch <remote> --tags`. A failed fetch stops the run and says so.
2. Look for a release in flight. It is any of these:
   - a release heading in the changelog file on `<remote>/<default>` (read it with `git show <remote>/<default>:<changelog file>`) whose number is above the highest tag;
   - a tag for the number of the newest release heading that exists locally but not on the remote (compare `git tag --list` with `git ls-remote --tags <remote>`);
   - a branch `chore/release-X.Y.Z` for a number above the highest tag, locally (`git branch --list 'chore/release-*'`) or on the remote (`git ls-remote --heads <remote>`, never the remote-tracking refs, which can be stale after a branch is deleted).

   A local-only tag of any other number is not a finding; it still counts when the highest tag is read.
3. When it finds one, stop and say what it found. Only when no tag exists at all, the changelog already has a release heading, and release headings are the only findings (they may be history) do you ask: one round with the options "it is history" and "it is a release in flight", the first going on to step 3 as a new release. For every other finding, and for the answer "it is a release in flight", ask nothing: end the run and recommend finishing the release by hand.

### 3. Preconditions

For a new release, check each of these on the default branch, and stop as written when one fails:

1. The working tree is clean: `git status --porcelain` prints nothing, untracked files included, and the checkout is on `<default>`. Otherwise stop.
2. The local `<default>` equals `<remote>/<default>`. Otherwise stop.
3. The host's checks on its head commit pass (see "Waiting for checks"). Wait while one is pending; when one fails, stop and say which check failed; when the host has none (the `manual` host, or no CI), ask the person to confirm.
4. When a highest tag exists, its commit is an ancestor of `<remote>/<default>` (`git merge-base --is-ancestor`). Otherwise stop and ask.
5. A commit has landed since the highest tag (`git rev-list --count <tag>..<remote>/<default>` is not 0; with no tag, any commit counts). Otherwise say there is nothing to release and stop.

A ticket in progress does not block a release.

### 4. The version number

Propose the number by the version rule in the `Releasing` bullet, show the reason, and ask the person once, before anything is prepared, to confirm or change it. Ask in the questions-round format of `playbooks/deliver.md` step 3: lettered options, each with one For and one Against line.

- **With a rule in the bullet:** (a) the proposal, recommended, and (b) another number the person names. When the rule gives a number that is not valid (below), do not offer it as option (a); ask with no recommended option.
- **With no rule in the bullet:** the next patch, minor and major numbers from the highest tag (from `0.0.0` when no tag exists) as lettered options, with no recommendation beyond "the person decides", and the person may name another valid number.
- In both cases the person may answer "cancel", which stops the run with nothing changed.

Accept only a number of the form `X.Y.Z` (three numbers in ASCII digits, none with a leading zero) that is higher than the highest tag and has no release heading in the changelog file, and ask again until the number is valid. Never apply a number the person has not confirmed. Headless, print the proposal and the question and stop.

### 5. Prepare and merge

Prepare the release on a branch `chore/release-x.y.z`, from the up-to-date default branch: `git switch -c chore/release-x.y.z`. Do the release steps of the `Releasing` bullet on it (the version file, the pinned links, the changelog heading, and whatever else the bullet lists), and commit as you go.

Then:

- Write a decision-log entry in `docs/decision-log.md`, as `playbooks/deliver.md` step 10 describes, with the confirmed number and the reason.
- File every gap you found as a ticket, as `playbooks/deliver.md` step 10 describes.
- Deliver the release as the "Other changes" variant of `playbooks/deliver.md`, with these particulars:
  - Run the check as step 8 says: `python3 scripts/deliver.py check`.
  - The change request's description is written by hand, because `deliver.py pr-body` takes a ticket ID and a release has none. Its title is `chore: release X.Y.Z`, and its commit messages follow `playbooks/deliver.md`. `## Ticket` starts `None. …`; `## Plan` holds the release steps taken from the `Releasing` bullet and the confirmed number with its reason; the other sections follow step 11.
  - Push the branch (`git push -u <remote> chore/release-x.y.z`) and open a draft change request with the description file, as step 5 and its "Host commands" say. Then write the delivery record (`python3 scripts/deliver.py record --body-file=<body file> --branch=chore/release-x.y.z --cr=<number>`), commit it (`git add backlog`, then a commit), run `python3 scripts/backlog_check.py --pr-body=<body file>` and `python3 scripts/deliver.py gate pr --body-file=<body file> --branch=chore/release-x.y.z`, push the branch, and update the description from the body file and mark the change request ready, as step 11 says (on GitLab, update and mark ready before the final push).
  - When a file matching `code` or `tests` in `kitchen.yml` changed, a final diff review runs, as step 9 says. For now, stop at that review and ask the person to name a committed file (suggest the one holding the `Releasing` bullet) that the reviewer reads whole as what the release must do; it goes in as the ticket path, for this release only.
  - No plan or test approval is asked under `autonomy: supervised`, because a release is a change request with no ticket.
- **With `autonomy: merge` on `github` or `gitlab`:** wait for the checks on the change request's latest commit and confirm every one passed (a check still pending means wait, and never merge while one is pending or failed), read its head sha, print the one allowed merge command with `python3 scripts/deliver.py merge-command <number> --head=<sha>`, and run exactly that command, alone in its own call, from a clean checkout of the release branch at that sha, as step 12 says. In Claude Code the guard runs `python3 scripts/deliver.py gate merge <number> --head=<sha>` first; in any other agent, run it yourself immediately before. When a gate refuses, stop and ask. Then go on to step 6.
- **With `autonomy: pr` or `supervised`, or on the `manual` host:** stop at "ready to merge" for a person, as step 12 says. Confirm the checks passed and, on `github` or `gitlab`, that `python3 scripts/deliver.py gate merge <number> --head=<sha>` passes. Report the change request, its head sha and the gate result, and say that a person merges it with a merge commit, not squash or rebase. Then switch to the default branch (`git switch <default>`, then `git pull --ff-only <remote> <default>`), because the report comes first (`gate merge` reads a checkout of the change request's head). Say what remains for a person, and print it:
  - the merge;
  - then the tag of the release's merge commit, with the merge commit left as a placeholder: `git tag -a vX.Y.Z <merge commit> -m "Release X.Y.Z"`;
  - then the push of the tag: `git push <remote> vX.Y.Z`;
  - then the install check of the `Releasing` bullet.

  Say too that a rerun of this playbook stops at step 2, where it finds the release in flight, and recommends finishing by hand.

### 6. Tag, install check, verify

This step runs once the run itself has merged the release (`autonomy: merge` on `github` or `gitlab`).

1. Fetch, switch to the default branch and fast-forward it: `git fetch <remote> --tags`, `git switch <default>`, then `git pull --ff-only <remote> <default>`.
2. Take as the release's commit the first commit on the default branch's first-parent line whose changelog file has the release heading for the number, counting from the oldest. It is the merge commit of the release's change request. List the candidates oldest first with `git log --first-parent --reverse --format=%H <highest tag>..<default>` (with no tag, `git log --first-parent --reverse --format=%H <default>`, the whole line); the range is enough, since the number had no release heading when you accepted it (step 4). Read each commit's changelog with `git show <commit>:<changelog file>` until the heading appears.
3. Wait for green checks on that commit (see "Waiting for checks"; when there are none, ask the person to confirm).
4. Look up whether a tag of that name already exists, locally and with `git ls-remote --tags <remote>`; when one exists on another commit, stop and ask. Then create the annotated tag in one call: `git tag -a vX.Y.Z <commit> -m "Release X.Y.Z"`. Then push it in a separate call: `git push <remote> vX.Y.Z`, never the `refs/tags/` form, which the guard refuses. Why: the guard allows only the plain form, for an annotated tag on a commit that is already on `<remote>/<default>`.
5. Run the install check of the `Releasing` bullet. Then do what `verify:` in `kitchen.yml` says, as `playbooks/deliver.md` step 13 says in its second part (with no `verify` set, report "not verified after deploy"). Report what you saw.

A failure after the tag is reported, and the fix is a new release, since a tag is never moved.

Stop and ask when the guard refuses the push, when a tag of that name already exists on another commit (look it up locally and with `git ls-remote --tags <remote>`; it can only happen if someone tagged in the meantime, after the check in step 4), when the checks on the commit fail, or when the install check or `verify:` fails (the `Releasing` bullet owns any wait for a cache to catch up). Never delete or move a tag.

## Stop and ask

This list collects the stops above; it adds none.

- The `Releasing` bullet is missing or incomplete (step 1).
- A fetch or a `git ls-remote` fails, or anything else is not as expected (rules, steps 1 to 6).
- A release in flight is found, or the changelog has a release heading and no tag exists (step 2).
- The tree is dirty or off `<default>`, the local branch differs from the remote, a check fails, the host gives no result, the highest tag is not an ancestor, or there is nothing to release (step 3).
- The version number is not confirmed, or the person cancels (step 4).
- The final review waits for a named file, a gate refuses the merge, or the change request is "ready to merge" for a person (step 5).
- The guard refuses the push, a tag of that name exists on another commit, a check, the install check or `verify:` fails (step 6).

Never move or delete a tag, never apply a number the person did not confirm, and never merge or tag on a failing or pending check.
