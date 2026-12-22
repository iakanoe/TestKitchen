---
id: US-CONF-21
type: story
title: Say what the default-branch lookup does with a bad kitchen.yml
epic: EP-CONF
source_reqs: [CONF-R33]
blocked_by: [US-CONF-20]
owner: TBD
assignee_type: either
status: draft
---

As a project maintainer, I want it settled what the default-branch lookup does when `kitchen.yml` is missing or invalid, so that the gates never measure against a branch found through a remote that was guessed.

## Acceptance criteria

Proposal by the agent, not confirmed; a person settles the criteria in `/define change` before this story is `ready`.

- AC1: Given a repository with no `kitchen.yml`, when the default branch is looked up, then `origin` is the remote used.
- AC2: Given a `kitchen.yml` with an invalid value (an invalid `remote` included) or a missing required key, when the default branch is looked up, then the lookup reports the configuration error and does not fall back to `origin`.

## Notes

- Gap found while delivering US-CONF-20 (2026-12-14): its criteria say where the lookup looks (`<remote>/HEAD`, `main`, `master`) but not what it does when the configuration cannot be loaded. The delivery chose: no `kitchen.yml` means `origin` (the ticket's note and the CONF-R30 default), and an invalid one raises the configuration error (fail closed). The first is tested under US-CONF-20/AC1; the second is covered only by the loader's self-test.
- The gates that judge a revision (`deliver.py`) still read the checkout's `remote` for this lookup, not the revision's; US-DLV-46 owns making them read the revision's configuration.
- Found while delivering US-DLV-46 (2026-12-22): its criteria and requirements (DLV-R72, DLV-R73) say the gates use "the configured remote" without saying whose `kitchen.yml`, so that delivery did not make the gates read the revision's configuration, against the note above. `gate pr` and `gate merge` choose their base from the checkout's `remote` (decision log, "US-DLV-46 the gates and status use the configured remote"). Whether a gate that judges `--head=<rev>` should read `<rev>`'s `remote` instead is not settled; a person decides, here or in a story of its own.
- It needs no new requirement if a person accepts CONF-R33 and CONF-R30 as the source; otherwise a requirement line is added first.

## Open questions

- Should AC2 apply to every reader of the lookup (the guard, `deliver.py`, `backlog_check.py`), or only to `kitchen_lib.default_branch`? A person decides; not yet settled.
