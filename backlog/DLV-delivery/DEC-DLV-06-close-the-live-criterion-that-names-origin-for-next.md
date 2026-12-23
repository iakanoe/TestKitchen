---
id: DEC-DLV-06
type: decision
title: Close the live criterion that names origin for deliver.py next
epic: EP-DLV
source_reqs: [DLV-R01]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

US-DLV-01 AC4 says `deliver.py next` does not offer a ticket "has a branch held by an open change request or pushed to origin". The behavior already follows the configured remote (US-HOST-15 made the host adapters list the branches pushed to it, and `deliver.py` builds its host from the loaded configuration), so only the criterion's wording names `origin`. How should it be closed?

## Context

- Found by SPK-DLV-07 (Findings): it is the one live criterion of a done ticket that names `origin` that no story replaces and whose code already works for a configured remote. `template/scripts/deliver.py` prints `WAIT <ID>: branch `x` is taken (open change request or pushed branch)`, with no remote named.
- DLV-R01, the requirement behind it, says "has its branch taken (an open change request or a pushed branch)" and does not name `origin`; CONF-R34 names "the pushed branches" among the places the configured remote applies. No requirement change is needed.
- US-DLV-01 is `adopted: true` and has no tagged test for any criterion (`backlog_check.py --test-debt`). No ticket cites US-DLV-01 AC4 except the Context of SPK-DLV-07, in the `<ID>/AC<n>` form, which the delivery that crosses the criterion out repoints (TASK-DLV-08).
- `backlog/README.md` allows one edit to a done ticket, crossing out a criterion that a delivered ticket lists under `replaces:`, and says wording fixes that keep a criterion's meaning are fine while changing what it means is a removal plus a new criterion.
- A story that replaces the criterion needs a test that fails before the change (`deliver.py gate red`); a test of `next` with `remote: upstream` passes today, so such a story has nothing to fail first unless it also changes what `next` prints.
- The other uncovered criteria SPK-DLV-07 found (US-DLV-23 AC2, US-DLV-26 AC2, US-DLV-33 AC1) are playbook text and are proposed for TASK-DLV-09, a task with no tagged tests.

## Options

None recorded. Proposals:

- (a) Add US-DLV-01 AC4 to TASK-DLV-09's `replaces:`, with a criterion that `deliver.py next` treats a branch pushed to the configured remote as taken, shown by the output of `next` with `remote: upstream` in the task's plan row.
  - For: uses the documented replacement path, leaves the done ticket's text alone, and needs no failing test; the other three uncovered criteria are closed the same way.
  - Against: a replacement whose proof passes before any change is shown by a command's output only, not by a test that fails first; it widens a task about playbook text to one script behavior.
- (b) A new story replaces it, and `next`'s WAIT line is changed to name the remote (for example `pushed to upstream`) so that a test fails first.
  - For: the criterion is proven by a tagged test that fails first and then passes.
  - Against: it adds user-visible behavior that no requirement asks for (DLV-R01 names no remote in the line), which is a person's decision of its own.
- (c) Edit the wording of US-DLV-01 AC4 in place, from "pushed to origin" to "pushed to the configured remote", with the person's yes.
  - For: one line changes and no ticket is added.
  - Against: `backlog/README.md` says a done ticket is never rewritten apart from the crossing out, and the wording fix is only allowed when the meaning stays, which for a remote other than `origin` it does not.
- (d) Leave the criterion as it is, read together with CONF-R34.
  - For: nothing to build or edit; the behavior is already right.
  - Against: a live criterion that names `origin` stays in a done ticket and contradicts CONF-R34 for any other remote, which is the gap SPK-DLV-07 was opened to end.

## Recommendation

Proposal, not decided: (a). It closes the criterion through the replacement path the repository already uses, without rewriting a done ticket or inventing behavior. (b) adds a message change nobody asked for, (c) edits a done ticket against its README, and (d) leaves the contradiction. If the person prefers a test, (b) is the way, with the message wording decided first. A person decides.

## Decides

- Whether TASK-DLV-09 carries the replacement of US-DLV-01 AC4, or another ticket does, or the criterion stays.

## Outcome

2026-12-23. Option (a): TASK-DLV-09 carries the replacement of US-DLV-01 AC4, as a proposed `replaces:` entry and a new criterion (AC5) that restates all four reasons with the configured remote. Decided by Ianick Noejovich. Recorded in TASK-DLV-09 and the decision log entry "How US-DLV-01 AC4 is closed". No requirement changes.
