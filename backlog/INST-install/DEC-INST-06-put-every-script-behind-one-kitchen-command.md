---
id: DEC-INST-06
type: decision
title: Put every script behind one kitchen command in the next major version
epic: EP-INST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Question

Should the next major version put every script behind one command, so that a person or an agent runs `kitchen define`, `kitchen deliver`, `kitchen init`, and similar, instead of separate scripts?

## Context

- Reported by the owner on 2026-12-24, for a later major version and not for now; recorded as said, not decided: a command called `tk` or `kitchen`, with subcommands such as `kitchen define`, `kitchen deliver`, `kitchen init`, and, "I guess", `kitchen skills install`, "more human friendly and agent friendly" than the separate scripts.
- Today there are `init.py` (install, update, doctor) and the installed `scripts/deliver.py`, `scripts/backlog_check.py`, `scripts/hosts.py`, and `scripts/kitchen_lib.py`. `define` and `deliver` are playbooks that an agent follows, with skills in `.claude/skills/`, not scripts, so the round has to say what `kitchen define` would do.
- `init.py` must run as one file piped from a URL (`AGENTS.md`, "This project"; INST-R01), and the stack is Python 3.9+ standard library plus PyYAML. The guard allows a fixed list of workflow scripts that tests pin (GRD-R47). A single command would change all three.
- The install lines move to the tag `latest` first (DEC-INST-05 decided on 2026-12-24); a later major version may supersede them.
- The release decisions filed from the same conversation (the agent pushing a version tag, a `/release` command, and who chooses the version number) are better shaped so that a `/release` maps onto a future `kitchen release`.

## Options

None recorded. The options come in a decision round when the owner wants it.

## Recommendation

None yet: a recommendation waits for the round. A person decides.

## Decides

- Whether the next major version has one `kitchen` command, what it is called, which subcommands it has, and what `define` and `deliver` do under it.
