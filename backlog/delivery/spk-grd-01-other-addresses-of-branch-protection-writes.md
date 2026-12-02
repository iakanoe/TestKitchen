# Delivery record: spk-grd-01-other-addresses-of-branch-protection-writes

- Branch: `spk-grd-01-other-addresses-of-branch-protection-writes`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Spike SPK-GRD-01: which other addresses of the writes GRD-R35 denies the hosts' documentation lists (Findings recorded, ticket `done`, two follow-up DECs filed).

## Plan

No ticket story or task, so no criterion rows. The spike variant of `playbooks/deliver.md`: claim the branch, investigate read-only, record the findings, file the follow-ups, set the spike `done`, merge.

- The investigation was documentation reading only, as the spike requires: GitHub REST and GraphQL pages, GitHub Enterprise Server's REST root, and GitLab's REST, GraphQL, and relative-URL pages. No API call was made. Three fetch agents read the pages in parallel, then two follow-ups closed the gaps the fetch tool left; Findings say line by line what was read in a page's own text and what only in a tool summary.
- Result: documented writes at GitHub organization rulesets, and at GitLab group-level protected branches and GraphQL branch rules, which the guard asks about but does not deny. `/repositories/{repository_id}/…`, a GitHub Enterprise Server path prefix, and the address of a GitLab relative URL root are not documented. DEC-GRD-07 (GitHub) and DEC-GRD-08 (GitLab) are filed as drafts.
- `backlog/GRD-guard/epic.md`: the Open line drops SPK-GRD-01 and adds both DECs.
- `docs/decision-log.md`: one entry, "SPK-GRD-01 found two documented branch-protection write addresses the guard does not deny".

Constrained by: `playbooks/deliver.md` ("Spikes"), `backlog/README.md`.

## Gaps found

- DEC-GRD-07 (draft) holds whether the guard denies GitHub organization rulesets writes.
- DEC-GRD-08 (draft) holds whether the guard denies GitLab group protected-branches writes and branch-rule mutations, and notes the relative URL root addresses.
- Not read: GitLab GraphQL mutations that sort after `processUserBillablePromotionRequest` (the fetched page was cut there), so a `protectedBranch…` mutation is not ruled out; DEC-GRD-08's context says so.

## Decisions

- The spike's result and the two DECs filed for it. Log: SPK-GRD-01 found two documented branch-protection write addresses the guard does not deny

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`), so no final review applies. The spike's ticket was refined through three ticket-mode review rounds before this run (decision log, "How five spikes were refined").

## Checks

- `python3 scripts/backlog_check.py`: 0 errors.
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
