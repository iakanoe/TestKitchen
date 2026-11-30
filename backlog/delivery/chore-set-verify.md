# Delivery record: chore/set-verify

- Branch: `chore/set-verify`
- Ticket: None
- Change request: #41 https://github.com/iakanoe/TestKitchen/pull/41

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Sets `verify:` in `kitchen.yml` for this repository, as decided in "How this project verifies a delivery" (a project setting by decision; no product behavior changes, so a `chore/` change under `playbooks/deliver.md`, "Other changes").

## Plan

No ticket, so no criterion rows. `kitchen.yml` gains a `verify:` line with a comment saying why: after a merge, install the updated `main` from this checkout into an empty throwaway git repository, run `init.py doctor` there, try the change in that install (guard probes with `KITCHEN_GUARD_SANDBOX` unset), and run `init.py update --source . --dry-run` here expecting no change. `docs/decision-log.md` gains the entry.

Tried by hand on `main` after US-GRD-14 before writing: the install with explicit `--tests`, `--code`, and `--test-command` passed and `doctor` reported 0 failed; the installed guard denied a `deleteRef` graphql call and asked for `echo x > kitchen.yml` and `cd - && echo x > kitchen.yml` with the sandbox unset (it allowed both with `KITCHEN_GUARD_SANDBOX=1`, which this machine sets, hence the unset); the dry run planned no change.

Constrained by: `AGENTS.md`, "This project" and "Rules" (a person decides project settings; every decision logged).

## Gaps found

- None

## Decisions

- What `verify:` says for this project, and why the guard probe unsets the sandbox opt-in. Log: How this project verifies a delivery

## Platform changes

- None

## Test changes

None (no code or test file changed).

## Review report

No fresh-context review: the change touches no file matching `code` or `tests` (`playbooks/deliver.md`, "Other changes").

## Checks

- `python3 scripts/deliver.py check` on commit 2ef5c1f: PASS, 386 tests.
- `python3 scripts/backlog_check.py`: 0 errors; 3 warnings that were already on `main` (decided DECs named in test files).
- `kitchen.yml` parses, and `verify` reads back as written.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
