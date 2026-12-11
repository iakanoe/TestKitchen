---
id: TASK-DLV-08
type: task
title: Let a delivery repoint references to a replaced criterion
epic: EP-DLV
source_reqs: [DLV-R51, DEF-R54]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: draft
---

A ticket that is delivered with `replaces:` crosses out the criteria it names, and `backlog_check.py` then refuses every body that still cites one (`US-X-01/AC1 is not a live acceptance criterion`). A done ticket may only have a criterion crossed out, so a done ticket that cites a replaced criterion (US-INST-25 cites US-INST-20/AC1; US-HOST-13 cites US-DLV-20/AC2) leaves the delivery of the replacing story unable to go green. The person decided on 2026-12-10 that a delivery may repoint such a reference (decision log, "A delivery may repoint a reference to a replaced criterion").

## Acceptance criteria

- AC1: `backlog/README.md` (through `template/backlog/README.md`) names a second allowed edit to a `done` ticket, next to crossing out: replacing a reference `<ID>/AC<n>` to a criterion that the delivered ticket crossed out with a reference to the criterion that replaces it, in the same change request and with no other change to the ticket's text.
- AC2: `playbooks/define.md` (the rule that done tickets are never rewritten), `playbooks/deliver.md` (the "Replaced criteria" step), and `CONTRIBUTING.md` carry the same second edit, each from `template/`, and the "Replaced criteria" step tells the delivery to search the done tickets' bodies for a reference to each crossed-out criterion and repoint it.
- AC3: After delivery the root copies equal the `template/` files (through `init.py update --source .`), `init.py doctor` passes, and `python3 scripts/backlog_check.py` reports no error for a fixture in which a done ticket cites a replaced criterion and the reference was repointed.

## Notes

- A reference is repointed only to a live criterion of the replacing ticket that holds the replaced behavior; if none does, the replacing ticket is wrong and the delivery stops and asks.
- The checker keeps refusing a stale reference; this task changes the rule and the playbooks, not the checker's error. The new fixture in AC3 uses the checker's self-test.
- The replacing ticket's own text avoids the full `<ID>/AC<n>` form for the criteria it replaces (it lists them in `replaces:`), as US-INST-29 does.
- US-INST-30 and US-DLV-46 wait for this task.

## Open questions

- The person decided the rule on 2026-12-10; the ticket is a draft, not ready, until `/define change` settles what its first review found (2026-12-10):
  - The requirement change in DLV-R51 and DEF-R54 (and DEF-R46) is proposed and not yet agreed.
  - Live criteria of done tickets say crossing out is "the one" allowed edit (TASK-DLV-02/AC1, TASK-DEF-04/AC2 and AC3, TASK-DEF-10/AC1 and AC2) and would need to be listed under `replaces:`, with the person's yes.
  - All three criteria are review-only; each needs a Note saying how the review shows it, and AC3's fixture clause cannot fail first as written.
  - AC1 and AC2 must carry the rule for choosing the replacing criterion, whether the repoint needs the person's yes, and where it lands in `deliver.md`'s "Stop and ask" list.
  - `CONTRIBUTING.md` has no sentence to change, and `guide/define.md` and `guide/why.md` (DEF-R54) are not covered.
  - US-INST-30 and US-DLV-46 stay blocked until this task is done.
