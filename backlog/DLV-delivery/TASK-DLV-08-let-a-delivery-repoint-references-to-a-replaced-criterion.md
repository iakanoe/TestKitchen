---
id: TASK-DLV-08
type: task
title: Let a delivery repoint references to a replaced criterion
epic: EP-DLV
source_reqs: [DLV-R75, DEF-R57, DEF-R58]
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-22
replaces: [TASK-DLV-02/AC1, TASK-DEF-04/AC2, TASK-DEF-04/AC3, TASK-DEF-10/AC1, TASK-DEF-10/AC2]
---

A ticket that is delivered with `replaces:` crosses out the criteria it names, and `backlog_check.py` then refuses every body that still cites one (`US-X-01/AC1 is not a live acceptance criterion`). A done ticket may only have a criterion crossed out, so a done ticket that cites a replaced criterion (US-INST-25 cites US-INST-20/AC1; US-HOST-13 cites US-DLV-20/AC2) leaves the delivery of the replacing story unable to go green. The person decided on 2026-12-10 that a delivery may repoint such a reference (decision log, "A delivery may repoint a reference to a replaced criterion"), and on 2026-12-22 that it needs no further yes while one live criterion holds the behavior, that it may be anywhere in the done ticket's body, and that a reference in `fixes:` stops the delivery (decision log, "How a delivery repoints a reference to a replaced criterion").

## Acceptance criteria

- AC1: `template/backlog/README.md` documents `replaces:` in its frontmatter example and field list as it documents `fixes:`, and, in its rule that a `done` ticket is never rewritten and in its `replaces` field bullet, names two allowed edits: crossing out a criterion that a delivered ticket lists under `replaces:` as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, and replacing a reference `<ID>/AC<n>` to such a criterion, anywhere in the body of a `done` ticket, with a reference to the one live criterion of the delivered ticket that holds all of the replaced behavior, in the same change request and with no other change to the ticket's text; it says that when no single live criterion of the delivered ticket holds all of that behavior (a split criterion, or only a part held), or the reference is in the ticket's `fixes:` list, the delivery stops and asks.
- AC2: `template/playbooks/define.md`, in each place it says a `done` ticket is never rewritten or stays as it is (the apply checklist's item 2, step 4 of mode `change`, and the "Done tickets are never rewritten" checkpoint bullet), names the same two edits, both made when the ticket that lists the criterion under `replaces:` is delivered.
- AC3: `template/playbooks/deliver.md`, in the "Replaced criteria" bullet of step 10, tells the agent, when the ticket lists `replaces:`, to turn each criterion it names into `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` in its `done` ticket in the same change request, then to search the bodies of the `done` tickets for a reference to each crossed-out criterion and repoint it as AC1 says, listing each repoint in the change request; it says these are the two edits a `done` ticket allows and that the repoint, like the crossing out, is an exception to asking before editing a ticket's criteria, only while a single live criterion of the delivered ticket holds all of the replaced behavior.
- AC4: `template/playbooks/deliver.md`, in its "Stop and ask" list, names a reference to a crossed-out criterion when no single live criterion of the delivered ticket holds all of the replaced behavior, or when the reference is in a `fixes:` list.
- AC5: `guide/define.md`, where it now says that crossing out is "the one allowed edit", says that two edits are allowed when the ticket that lists a criterion under `replaces:` is delivered: crossing the criterion out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, so the old line stays visible as history, and repointing a reference to it in a `done` ticket to the live criterion of the delivered ticket that holds the replaced behavior.
- AC6: `guide/why.md`, in the bullet "Done tickets are never rewritten.", where it now says "One edit is allowed", says that two edits are allowed when the ticket that lists a criterion under `replaces:` is delivered: crossing the criterion out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, so the old line stays visible as history, and repointing a reference to it in a `done` ticket to the live criterion of the delivered ticket that holds the replaced behavior.
- AC7: After delivery the root copies equal the `template/` files this task changed (through `init.py update --source .`), and `init.py doctor` passes.

## Notes

- A task whose criteria are prose, not behavior, is untestable (`playbooks/deliver.md`, "Tasks"): it has no step 6. Each plan row says how its criterion is shown. AC1 to AC6 are shown by the final reviewer reading the named text against the criterion, and AC7 by `python3 init.py update --source . --dry-run` listing nothing to add or update and `python3 init.py doctor` printing no failure.
- A reference is repointed only to the one live criterion of the replacing ticket that holds all of the replaced behavior (the person chose this on 2026-12-22 over picking the facet the citing text relies on). Where none does (the replaced criterion was split, or only a part is held), or more than one does, the replacing ticket is wrong or the choice is a person's, and the delivery stops and asks; no other yes is needed. A reference in a `fixes:` list is a fix story's history, so it also stops and asks. Every repoint is listed in the change request.
- The ticket has seven live criteria, one over `split_threshold` (6). The person chose on 2026-12-22 to keep them together: they are one rule across seven texts, delivered once, and the guides (AC5, AC6) are two short lines each. `backlog_check.py --refine` flags stories over the threshold, not tasks.
- AC4 adds a stop reason to the "Stop and ask" list that US-DLV-31/AC1 enumerates, and AC3 adds an exception to the rule of US-DLV-26/AC4 that criteria are not edited without a yes. Neither contradicts those criteria, so they are not listed under `replaces:`; the exception is the person's own approval of 2026-12-22.
- `backlog_check.py` also refuses a draft, ready, or in-progress ticket that cites a crossed-out criterion. The repoint covers `done` tickets only (the cited requirements say so); a reference in another ticket goes through the existing stop for any change to a ticket's criteria.
- `backlog_check.py` scans the whole body of a ticket for a reference to a criterion that is not live, so the repoint covers the whole body (the description, criteria, Notes, and Open questions), not only criteria and Notes.
- This task replaces five criteria of done tickets (listed in `replaces:`), each of which calls crossing out "the one" allowed edit: the only criterion of TASK-DLV-02, the second and third of TASK-DEF-04, and the first and second of TASK-DEF-10. They are crossed out when this task is delivered; AC1 to AC6 restate what each said, with the second edit. The first criterion of TASK-DEF-04 (the warning and `replaces:` in `define.md`) names no edit and stays live.
- The requirements change is DLV-R75, DEF-R57, and DEF-R58, which supersede DLV-R51, DEF-R46, and DEF-R54 (2026-12-22).
- `CONTRIBUTING.md` has no sentence about the edit to change, so no criterion names it (its table row on `gate pr` describes the crossing-out check, which does not change).
- The checker keeps refusing a stale reference: this task changes the rule and the playbooks, not the checker's error. A fixture for it cannot fail first, since the checker already accepts a live reference, so there is none.
- This ticket's own text avoids the full `<ID>/AC<n>` form for the criteria it replaces (it lists them in `replaces:`), as US-INST-29 does.
- US-INST-30 and US-DLV-46 wait for this task.

## Open questions

- None. The rule was decided on 2026-12-10 and 2026-12-22 (decision log), and DLV-R75, DEF-R57, and DEF-R58 state it.
