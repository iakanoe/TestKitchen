# Delivery record: TASK-DLV-08

- Branch: `task-dlv-08-let-a-delivery-repoint-references-to-a-replaced-criterion`
- Ticket: TASK-DLV-08
- Change request: #90

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-DLV-08 Let a delivery repoint references to a replaced criterion (requirements DLV-R75, DEF-R57, DEF-R58). Status: `done`.

## Plan

An untestable task (`playbooks/deliver.md`, "Tasks"): its criteria name prose, so there is no step 6, no `gate red`, and no freeze commit. Each row says how its criterion is shown; the final reviewer reads the named text against the criterion.

| Criterion | Tests |
| --- | --- |
| TASK-DLV-08/AC1 | Shown by reading `template/backlog/README.md`: the frontmatter example (line 59) and field list already document `replaces:` as `fixes:` (kept as is); the `replaces` field bullet and the rule "A `done` ticket is never rewritten." (the "Rules" list) are rewritten to name the two allowed edits, with the exact wording of the criterion: the crossing out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, and the replacement of a reference `<ID>/AC<n>` anywhere in the body of a `done` ticket by a reference to the one live criterion of the delivered ticket that holds all of the replaced behavior, in the same change request and with no other change to the ticket's text; and the stop-and-ask when no single live criterion holds all of it (a split criterion, or only a part held) or the reference is in the ticket's `fixes:` list. `grep -n "repoint\|replacing a reference" template/backlog/README.md` prints both places after the edit (it printed nothing before). |
| TASK-DLV-08/AC2 | Shown by reading `template/playbooks/define.md` at its three places: item 2 of the apply checklist (now line 123), the bullet "Done tickets are never rewritten." (line 152), and step 4 of mode `change` (line 184). Each now names the two edits (crossing out; repointing a reference to the live criterion of the delivered ticket that holds the replaced behavior), both made when the ticket that lists the criterion under `replaces:` is delivered, and none still says "the one allowed edit". `grep -n "one allowed edit\|the one edit" template/playbooks/define.md` prints nothing. |
| TASK-DLV-08/AC3 | Shown by reading the "Replaced criteria" bullet of step 10 in `template/playbooks/deliver.md`: when the ticket lists `replaces:`, it turns each criterion into `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` in its `done` ticket in the same change request; then searches the bodies of the `done` tickets for a reference to each crossed-out criterion (a `grep` of `backlog/` that skips `delivery/` records and does not take `AC1` for `AC10`) and repoints each as AC1 says, listing each repoint in the change request (a `## Decisions` bullet ending `Log: <entry title>`, the entry recording it); it says these are the two edits a `done` ticket allows and that the repoint, like the crossing out, is an exception to asking before editing a ticket's criteria, only while a single live criterion of the delivered ticket holds all of the replaced behavior. The sentences on `gate pr` and `backlog_check.py` stay. |
| TASK-DLV-08/AC4 | Shown by reading the "Stop and ask" list of `template/playbooks/deliver.md`: a new bullet names a reference to a crossed-out criterion in a `done` ticket when no single live criterion of the delivered ticket holds all of the replaced behavior, or when the reference is in a `fixes:` list. |
| TASK-DLV-08/AC5 | Shown by reading `guide/define.md` (the Checkpoints paragraph, line 31): "The one allowed edit is crossing out ..." becomes a sentence saying two edits are allowed when the ticket that lists a criterion under `replaces:` is delivered: crossing the criterion out as `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)`, so the old line stays visible as history, and repointing a reference to it in a `done` ticket to the live criterion of the delivered ticket that holds the replaced behavior. |
| TASK-DLV-08/AC6 | Shown by reading `guide/why.md`, the bullet "Done tickets are never rewritten." (line 25): "One edit is allowed: ..." becomes the same two-edit sentence as AC5. |
| TASK-DLV-08/AC7 | Shown by `python3 init.py update --source . --dry-run` listing nothing to add or update (no line starting `add` or `update`, only `keep` and `unchanged`) after `python3 init.py update --source . --yes` is run in a separate `chore:` commit, and by `python3 init.py doctor` printing no failure. The root copies `backlog/README.md`, `playbooks/define.md`, `playbooks/deliver.md`, and `kitchen.lock` are refreshed only that way (AGENTS.md, "This project"). |

Files to change:

- Product, in `template/`: `backlog/README.md`, `playbooks/define.md`, `playbooks/deliver.md`.
- In place: `guide/define.md`, `guide/why.md` (not installed, so no root copy).
- Root copies, through `init.py update --source . --yes` in a `chore:` commit: `backlog/README.md`, `playbooks/define.md`, `playbooks/deliver.md`, and `kitchen.lock` (the update rewrites its hashes).
- Capture: this ticket to `done`; the five replaced criteria crossed out in `TASK-DLV-02`, `TASK-DEF-04`, and `TASK-DEF-10` (`- AC<n>: (removed 2026-12-22, replaced by TASK-DLV-08)`, each only that line); `docs/decision-log.md` (one entry); `CHANGELOG.md` (one entry under `### Changed`: an installed project's playbooks and README say two edits, and `init.py update` brings them; chosen here, since the installed text changes, see the decision entry); the delivery record.
- Repoints: a search of `backlog/` (outside `delivery/` records), `docs/`, and the rest of the repository for each of the five replaced criteria (`TASK-DLV-02/AC1`, `TASK-DEF-04/AC2`, `TASK-DEF-04/AC3`, `TASK-DEF-10/AC1`, `TASK-DEF-10/AC2`) found no reference outside `TASK-DLV-08`'s own `replaces:` line, so there is no repoint to make or list, and no stop. This task's own text names them in `replaces:` only, as its Notes say.

No data changes, no interfaces, no code or test file (`template/scripts/**` is untouched, so no file matches `code` or `tests`). User-visible parts: the new sentences of the README, the two playbooks, and the two guides, written from the criteria's own wording; the new "Stop and ask" bullet and the new step 10 wording.

Reading the agent takes, to be logged: the criteria say "no single live criterion ... holds all of the replaced behavior"; the playbook texts say the repoint goes to "the one live criterion" that holds all of it, and that when none does, or more than one does, the delivery stops and asks, as the ticket's Notes say (more than one is the choice of a person, not the agent's). The README and `define.md` texts carry the same two cases.

Wording the agent chooses, to be logged: where each sentence goes in the three `define.md` places (the same sentence in the same place as the old one, extended); the `grep` hint in step 10; where the repoints are listed in the change request (`## Decisions`, each bullet ending `Log:`, since the section is the one the checker reads for bullets that end with a log entry or a done DEC and the entry records them); the CHANGELOG entry (under `### Changed`, citing DLV-R75, DEF-R57, DEF-R58, and TASK-DLV-08, ending `Migration: none.` as the neighboring entries do). The `## Decisions` section carries one bullet per choice, each ending `Log: <the entry's title>`, filled at capture.

Constrained by: no accepted ADR binds a text task (`deliver.py context` lists none); the decision log entries "A delivery may repoint a reference to a replaced criterion" (2026-12-10) and "How a delivery repoints a reference to a replaced criterion" (2026-12-22), both decided by the person; DLV-R75, DEF-R57, DEF-R58. Open DECs checked (`deliver.py status`): DEC-DLV-06 (how to close a criterion that names `origin`, draft) does not touch any of these texts or the wording chosen here; no other open DEC bears on them.

## Gaps found

- The docstring of `_replaces` in `template/scripts/backlog_check.py` still calls crossing out "the one allowed edit of a done ticket", which this task makes false. No criterion of this task lets it touch a code file, so US-DEF-38 (draft, changes the same function) holds it as a note; its criteria are not edited.

## Decisions

- Where the criteria say a repoint goes to the live criterion that "holds all of the replaced behavior" and stops when "no single" one does, the texts say "the one live criterion" and that the delivery stops and asks when none does or more than one does (the ticket's Notes; more than one is a person's choice). Decided by the agent. Log: TASK-DLV-08 is delivered
- Step 10 gives a search (`grep -rnE '<replaced ID>/AC<n>([^0-9]|$)' backlog`) and says the `delivery/` records are not edited; each repoint is listed in the change request as a `## Decisions` bullet ending `Log:`; each new sentence sits where the old one sat. Decided by the agent. Log: TASK-DLV-08 is delivered
- `CHANGELOG.md` has an entry under `### Changed` (no criterion asks for it; the installed playbooks and README change). Decided by the agent. Log: TASK-DLV-08 is delivered
- No reference to the five replaced criteria exists in a `done` ticket (a search of the repository found none outside this ticket's `replaces:` line and the `delivery/` records), so no repoint was made or is listed here. Log: TASK-DLV-08 is delivered

## Platform changes

- None

## Test changes

None: an untestable task, no test file.

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 2, SUGGESTION 3. All settled.

- WARNING, the stale docstring of `_replaces` in `backlog_check.py`, made false by this task and unfiled: filed as a note on US-DEF-38 (see Gaps found).
- WARNING, the case where two live criteria each hold all the replaced behavior was not in the plan: the plan and the texts now say the delivery stops and asks when none does or more than one does, listed as a reading the agent took.
- SUGGESTION, `## Decisions` said None while the plan lists wording choices: filled at capture.
- SUGGESTION, the CHANGELOG entry: it cites DLV-R75, DEF-R57, DEF-R58, and TASK-DLV-08 and ends `Migration: none.`
- SUGGESTION, the AC1 check (`grep "replaced by"`) already matched before the edit: the plan now greps for the new repoint wording.

Final review (diff mode, step 9): no CRITICAL; AC1 to AC7 verified by reading each named text against its criterion, the three root copies are byte-identical to `template/`, `init.py update --source . --dry-run` lists nothing to add or update, and `init.py doctor` passes.

- WARNING, no capture items in the diff yet (decision-log entry, ticket `done`, the five criteria crossed out, the record): done in step 10, after the review (entry "TASK-DLV-08 is delivered", ticket `done`, TASK-DLV-02/AC1, TASK-DEF-04/AC2 and AC3, TASK-DEF-10/AC1 and AC2 crossed out as replaced by TASK-DLV-08, this record).
- WARNING, the stale `_replaces` docstring not yet filed: filed on US-DEF-38 (see Gaps found).
- SUGGESTION, `template/playbooks/define.md` step 4 of mode `change` says "the live criterion of that ticket that holds the replaced behavior", shorter than the other places: left as is; AC2 asks for "the same two edits", the full statement is in the apply checklist and the checkpoint bullet of the same file, and the guides use the same short form that AC5 and AC6 require.
- SUGGESTION, the `replaces` bullet of `template/backlog/README.md` does not repeat "no other change to the ticket's text" or "same change request": left as is; it points to "Rules", which has both.

Reviewed commit: 7aac6bb2d6164701d2c0f8ff3c027c8612bb9e37
CRITICAL: 0, WARNING: 2, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py check`: PASS, 583 tests passed (on the reviewed commit, before the CHANGELOG entry; `tests/test_release.py` passed after it); `python3 scripts/backlog_check.py`: 0 errors after the capture edits.
- `gate red`: not run; an untestable task has no tests (Variants, Tasks). Each criterion was verified by the final review reading the named texts.
- By hand: `python3 init.py update --source . --dry-run` lists nothing to add or update; `python3 init.py doctor` prints "doctor: all checks passed"; `diff` of the three root copies against `template/` shows no difference.
