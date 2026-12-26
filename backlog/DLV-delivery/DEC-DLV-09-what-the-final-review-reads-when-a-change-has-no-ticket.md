---
id: DEC-DLV-09
type: decision
title: What the final review reads when a change has no ticket
epic: EP-DLV
source_reqs: [DLV-R37]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Question

When a change has no ticket (a release, or a fix on a `fix/`, `chore/` or `docs/` branch that touches a `code` or `tests` file), what is the fresh-context reviewer given to judge the diff against?

## Context

- `playbooks/review.md` lists a ticket path as an input of `diff` mode and says the ticket's live criteria, with the requirements it cites and the accepted ADRs, are the only requirements.
- `playbooks/deliver.md`, "Other changes", says such a change needs a final review when it touches a file matching `code` or `tests`, and that `gate pr` then requires the tally with `CRITICAL: 0` and a `Reviewed commit:`. It does not say what the reviewer is given. DLV-R37 says the same.
- Found at the refinement of TASK-DLV-11 on 2026-12-26: a release touches `VERSION` in `init.py`, so it needs the review and has no ticket.

## Options

None recorded. Proposals:

- (a) The reviewer judges the diff against the change request's own `## Plan` and the project's coding rules in `AGENTS.md`.
  - For: a standard exists for every ticket-less change.
  - Against: `review.md` makes a ticket's live criteria the only requirements, so it would change.
- (b) The reviewer checks only coherence (ADRs, the project's rules, DEC seams) and capture (gaps and decisions filed), and does not judge completeness.
  - For: it needs no criteria.
  - Against: it never checks that the change does what it says.

## Recommendation

None yet: a recommendation waits for the round. A person decides.

## Decides

- What `playbooks/review.md` and `playbooks/deliver.md` ("Other changes") say a reviewer is given for a change with no ticket.
