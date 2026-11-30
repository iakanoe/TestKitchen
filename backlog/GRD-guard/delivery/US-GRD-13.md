# Delivery record: US-GRD-13

- Branch: `us-grd-13-deny-graphql-ref-deletion`
- Ticket: US-GRD-13
- Change request: #39

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-13 Deny GraphQL ref deletion (requirements GRD-R28). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-13/AC1 | `gh api graphql` with a `deleteRef` mutation is denied, in the `-f`, `-F`, and `--raw-field` forms, with no spaces, with a space before the parenthesis, with a named mutation, and with the id passed as a variable |
| US-GRD-13/AC2 | The same calls with the sandbox opt-in (KITCHEN_GUARD_SANDBOX=1) are still denied |

Not criteria, kept so the fix stays narrow (GRD-R28 second clause, US-GRD-06/AC4): `updatePullRequestBranch` and another graphql mutation still ask, and are allowed in sandbox mode; a mutation passed from a file (`-F query=@file.graphql`, `--input file.json`) still asks (the ticket Notes: out of reach).

Text: the MERGE_API denial now reads "merges, moves, or deletes a branch (a merge endpoint, a ref or its deletion, or a commit to a branch)", so a deleteRef denial says what was blocked (my wording choice; no criterion fixes the text). The pattern is `deleteRef\b`, like its neighbours.

Files: add `tests/test_guard_graphql_deleteref.py`; change `template/claude/hooks/guard.py` (add `deleteRef` to `MERGE_API`, the pattern for calls that merge or move a branch, with its comment and the docstring line), reinstall `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `docs/decision-log.md` (the step-10 entry). No data changes, no new interfaces, one reworded denial text (above).

Constrained by: no accepted ADR. DEC-GRD-03 (done, option a), US-GRD-06 (done).

## Gaps found

- None

## Decisions

- `deleteRef\b` is added to `MERGE_API`, and the denial text names deletion. Log: How US-GRD-13 was delivered

## Platform changes

- None

## Test changes

None

## Review report

- Plan review (1 WARNING, 2 SUGGESTION, 0 CRITICAL): the denial text now names deletion (WARNING); the pattern is stated as `deleteRef\b` (SUGGESTION); an untagged case pins that a mutation passed from a file still asks (SUGGESTION).
- Tests review (1 WARNING, 2 SUGGESTION, 0 CRITICAL): the untagged guard test (`updatePullRequestBranch`, other mutations, and file-passed mutations still ask) is kept untagged: no criterion of this ticket covers GRD-R28's second clause, and it passes before and after the change (WARNING, kept, justified). Added aliased, multi-mutation, `--field`, double-quoted, `-X POST -R`, and chained-command cases, and a `deleteRefFoo` case that still asks (SUGGESTIONS). The first run of this review was stopped when a session ended; it was run again on the same inputs.
- Diff review (2 SUGGESTION, 0 CRITICAL, 0 WARNING): the comment above `MERGE_API` still says "merge or move a branch", and no test pins the new denial wording. Neither applied: the first would change reviewed code after the review, the second would change frozen tests; both are in the decision log.

Reviewed commit: 32488dafc1c924cc7b4eb6449ca1863459f0ec31
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py gate red US-GRD-13`: PASS red (AC1 and AC2 failed before the implementation).
- `python3 scripts/deliver.py check`: PASS check, 380 passed.
- By hand: the new tests feed the hook the `deleteRef` calls (denied, in sandbox mode too) and the `updatePullRequestBranch` call (asks).
