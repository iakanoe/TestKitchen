---
id: TASK-INST-05
type: task
title: Move the latest tag with a workflow
epic: EP-INST
source_reqs: [INST-R47]
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

Add a GitHub Actions workflow that points the tag `latest` at each new release tag, so the install lines of `README.md`, `AGENT-INSTALL.md`, and `guide/install.md` (US-INST-32) always reach the newest release without a person moving a tag by hand. Decided by the owner on 2026-12-24 (DEC-INST-05, decision-log entry "Install lines follow a moving latest tag").

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: A workflow file in `.github/workflows/` runs when a tag is pushed and when it is started by hand with a `tag` input naming a tag.
- AC2: For a tag of the form `vX.Y.Z` (three numbers), the workflow points the tag `latest` at the same commit, creating `latest` when it does not exist; for any other tag name it changes nothing.
- AC3: The workflow asks the token only for the permission it needs to write the tag (`contents: write`) and uses no secret.
- AC4: After the workflow is merged, the tag `latest` exists on the remote and points at the commit of the newest `vX.Y.Z` tag (`v0.2.0`), made by running the workflow by hand once.

## Notes

- A new workflow is a platform change: it needs the owner's yes at delivery, and the delivery logs it.
- Verified in GitHub's documentation on 2026-12-24: a job that writes to the repository needs `contents: write`, and declaring any permission sets the others to none. Not confirmed there, so the first run is the check: that a workflow can force-move an existing tag, and that a tag moved by `GITHUB_TOKEN` starts no other workflow. When the token cannot move the tag, the delivery stops and asks; nothing falls back to a person's secret.
- The repository's ruleset "Protect main" targets branches only (checked 2026-12-24), so no tag rule blocks the move.
- GitHub serves raw files with `max-age=300` (checked 2026-12-24), so a moved `latest` can take up to five minutes to show in `raw.githubusercontent.com`.
- `init.py` is not changed: it installs the exact tag of its own `VERSION` and has no "latest" lookup (decision log, "Installer choices made while building v0.1").
- Running the workflow by hand is an action on the host that the guard may refuse for an agent; the owner may need to start it. The release decisions filed next (a narrow tag push for the agent, and a `/release` command) settle who starts what.

## Open questions

- None known beyond the criteria above; a person settles them at refinement.
