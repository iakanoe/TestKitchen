---
id: DEC-DEF-08
type: decision
title: Does a fix made during refine need a new review before refined is set
epic: EP-DEF
source_reqs: [DEF-R34]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Question

When a fix made during `refine` changes a ticket's criteria or open questions after its review, must the ticket be reviewed again before `refined:` is set?

## Context

- `playbooks/define.md`, mode `refine`: step 3 fixes the findings with the person, and step 4 passes a ticket "once its review has no CRITICAL left and every WARNING is settled"; nothing asks for a review of the fixed text. The text after the steps says a refined ticket whose criteria or open questions change "later" is reviewed again (DEF-R34).
- `backlog_check.py` checks only that `refined:` is a date and is present on a ready or in-progress ticket; nothing compares the date with the text.
- Found on 2026-12-26 while listing the rules that only prose enforces.

## Options

None recorded. Proposals:

- (a) A fix to a criterion's meaning or to an open question after a review gets a new review before `refined:` is set; a wording fix that keeps the meaning does not.
  - For: `refined:` always dates reviewed text; it extends the sentence the playbook already has for later changes.
  - Against: more review rounds in every refinement; conflicts with nothing recorded.
- (b) Only a fix to a criterion's behavior gets a new review, not one to an open question or a note.
  - For: fewer rounds.
  - Against: an open question can change what is built (DEF-R10), and `define.md` names open questions as well.
- (c) No new review: the person's yes to the fixes settles it (today's text).
  - For: no extra rounds; the person confirms each fix.
  - Against: `refined:` can date text no reviewer saw, and `--gaps` trusts the date's presence (DEF-R20).

## Recommendation

None yet: a recommendation waits for the round. A person decides.

## Decides

- What `playbooks/define.md`, mode `refine`, says between fixing the findings and setting `refined:`.
