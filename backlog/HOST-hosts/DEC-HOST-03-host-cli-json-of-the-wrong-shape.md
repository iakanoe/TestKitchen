---
id: DEC-HOST-03
type: decision
title: Host CLI JSON of the wrong shape
epic: EP-HOST
source_reqs: [HOST-R26]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: deferred
---

## Question

HOST-R26 makes output that is not JSON a HostError naming the command. Should output that is valid JSON but the wrong shape (a list, `null`, or a string where an object is expected) be a HostError too?

## Context

- Found while delivering US-HOST-13. HOST-R26 says "output that is not JSON"; `null`, `[]`, and `"x"` are JSON, so they are not covered and `deliver.py` still ends in a traceback for them.
- Today's behavior (read in `template/scripts/hosts.py`): `gh pr view` printing `null` or `[]` reaches `github_change_request`, which reads fields with `.get` or indexing and raises `AttributeError` or `TypeError`; `glab mr view` printing a list reaches `mr.get(...)` and raises `AttributeError`. List calls (`open_branches`) skip anything that is not an object, so they do not crash.
- `deliver.py next`, `status`, and `gate merge` catch HostError and print their own messages; none catches `AttributeError` or `TypeError` from a change request's fields.
- Not verified: whether `gh` or `glab` ever prints such output on exit 0 (SPK-HOST-01 is the open spike on real `glab` output).

## Options

None recorded. Proposals:

- (a) Raise a HostError naming the command when a change request's JSON is not an object.
  - For: no traceback for any unreadable output; one more line in the adapter's single parsing helper.
  - Against: changes HOST-R26's wording (a `docs/` change, which needs a person), for output nobody has seen a host print.
- (b) Leave it: HOST-R26 covers output that is not JSON, and the shape is the CLI's contract.
  - For: nothing changes; no speculative checks.
  - Against: a traceback remains for a CLI that misbehaves in a new way.

## Recommendation

None yet; a person decides. The agent notes that no such output has been observed, so (b) costs nothing until it is.

## Decides

A change to `hosts.py`'s parsing would be a new story in this epic; HOST-R26 would be superseded by a wider requirement.

## Outcome

- Date: 2026-12-01.
- Answer: (c) Deferred until SPK-HOST-01 shows whether `gh` or `glab` ever prints JSON of the wrong shape. Until decided: output that is JSON but not an object still ends in a traceback in `deliver.py`, as today, and HOST-R26 stays as it is.
- Decided by: Ianick Noejovich.
- Recorded in: decision log, "How the five open decisions were decided"; SPK-HOST-01 (its findings feed this decision).
