# Delivery record: spk-dlv-07-find-every-place-the-workflow-text-names-origin

- Branch: `spk-dlv-07-find-every-place-the-workflow-text-names-origin`
- Ticket: None
- Change request: #86

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Spike SPK-DLV-07: Find every place the workflow text names origin.

## Plan

One pass of the search the ticket sets: `grep -rniw origin` over `template/`, `guide/`, `docs/`, `backlog/`, `tests/`, `examples/`, `tools/`, `init.py`, `README.md`, `CHANGELOG.md`, `AGENTS.md`, `AGENT-INSTALL.md`, and the root framework files (754 lines in 119 files, counted before the Findings were written). Each hit in `template/`, `guide/`, `init.py`, and the root files is recorded as a file and line, grouped (command, statement, message, comment or docstring, hard-coded code, test or fixture, history) with the story that owns it; `tests/` and `backlog/` hits are recorded per file with a count and what they pin; the 25 live criteria of done tickets that name `origin` each get one disposition (10 replaced by a story, 11 kept, 4 uncovered). The `template/` and root copies were compared with `cmp` (identical), so each pair is listed once. One probe by hand: a throwaway project built with the test helpers, `remote: upstream`, showed that `deliver.py next` already follows the configured remote.

Findings are in SPK-DLV-07, which is `done`. Not covered: identifiers with an underscore and file names (the search is whole-word), and text outside the listed paths.

## Gaps found

- TASK-DLV-09: the playbooks' commands and diff range, `define.md`'s `--refine` sentence, and `CONTRIBUTING.md`'s guard row name `origin` (draft; proposes `replaces:` for US-DLV-23 AC2, US-DLV-26 AC2, US-DLV-33 AC1).
- US-GRD-22: the guard's force-push ask, `glab mr create --push` and `--fill`, `gh repo sync`, and host-API-merge messages, its stale comments, and `guide/agents.md` line 22 name `origin` (draft).
- TASK-CONF-04: three texts that call the `remote` setting unread or partly read (`kitchen_lib.py`, `hosts.py`, `guide/configuration.md`) (draft).
- DEC-DLV-06: how to close US-DLV-01 AC4, whose behavior already follows the configured remote (draft decision; added to EP-DLV's `## Open` line).

## Decisions

- The Findings list US-CONF-19 AC1 as kept (it states the default `origin`), a reading beyond the three kept reasons the ticket lists, for a person to confirm; criteria are cited as `<ID> AC<n>` with a space so a later replacement does not break this done spike; the drafts carry proposed criteria labeled as the agent's proposal. Log: SPK-DLV-07 every place the workflow text names origin

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `backlog/` and `docs/decision-log.md`), and a spike has no review mode in `playbooks/deliver.md`.

## Checks

- `python3 scripts/deliver.py check`: PASS (552 passed).
- `python3 scripts/backlog_check.py`: 0 errors (6 epics, 169 stories, 28 tasks, 32 decisions, 10 spikes; the 19 warnings are the decided-DEC seams that were there before).
- By hand: the smoke run described under Plan (`next` with `remote: upstream`: offers a ticket pushed only to `origin`, holds it once it is pushed to `upstream`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
