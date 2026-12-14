# Delivery record: docs/replaced-story-readiness

- Branch: `docs/replaced-story-readiness`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Lets a done story whose every criterion was replaced pass the readiness check. US-CONF-20 replaces all four criteria of the done story US-CONF-06, and crossing them out (as `backlog/README.md` requires) leaves a done story with no live criterion, which `backlog_check.py` rejects.

## Plan

The person chose to define and deliver this separately, before finishing US-CONF-20 (relaxing the check inside US-CONF-20 and marking US-CONF-06 `deferred` were the other options, each shown with For and Against lines). What changed:

- Requirements: DEF-R09 marked `(superseded 2026-12-14 by DEF-R56)`; DEF-R56 is DEF-R09 plus one exception: a `done` story or task whose criteria are all crossed out as `(removed YYYY-MM-DD, replaced by <ID>)` is not an error for having no live criterion.
- New story US-DEF-37 (ready, owner the person, `replaces: [US-DEF-06/AC2]`): three criteria, approved by the person on 2026-12-14. It does the check; the story is delivered next.
- New draft story US-DEF-38 for a gap two reviews found: nothing checks from a `replaced by <ID>` placeholder that the named ticket exists, is done, and lists the criterion. It has proposed criteria, no requirement, and an open question for the person.
- US-CONF-20 now has `blocked_by: [US-CONF-19, US-DEF-37]`; its built code waits on its own branch (draft change request #79) until US-DEF-37 is delivered.
- Decision log: "A fully replaced done story passes the readiness check".

No code, test, or template changes.

## Gaps found

- US-DEF-38 (draft): the placeholder-side check, with an open question for the person (which placeholders it covers).
- US-DEF-06 and DEC-DEF-02 still cite the superseded DEF-R09 (done tickets are not rewritten); `--refine` prints a REFINE line for US-DEF-06 until a sweep decides what to do. DEF-R56's owner, release, and `source_reqs` clauses stay proven by US-DEF-06's other criteria.
- Not changed, offered as optional: US-DEF-37's AC1 and AC2 could name examples of what a ticket ID is (a criterion number alone, or a ticket-and-criterion reference, is an error; a well-formed ID of a missing ticket is accepted) and use the same "when `backlog_check.py` runs" shape as AC3. The wording is the person's approved text, so it stays until they ask.

## Decisions

- A fully replaced done story passes the readiness check (DEF-R56, US-DEF-37). Log: A fully replaced done story passes the readiness check

## Platform changes

- None

## Test changes

None

## Review report

Fresh-context ticket reviews of US-DEF-37, two rounds. First round: no CRITICAL, four WARNING (the criteria overlapped and left the empty and mixed cases open; the placeholder form was vague; a note wrongly said US-DEF-33 checks placeholders); the person approved three revised criteria and the note fixes. Second round: no CRITICAL, two WARNING (the notes missed `guide/concepts.md` and the module docstring in the list of texts a delivery updates, fixed; the gap was prose only, now filed as US-DEF-38) and two SUGGESTION (the optional wording above, not taken). Reviewed state: the working tree of this branch before the commit.

CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

`python3 scripts/backlog_check.py`: exit 0, 0 errors, 19 warnings (decided DECs to revisit, the same count as before). `python3 scripts/deliver.py next` no longer names US-CONF-20 and lists US-DEF-37 as ready. Nothing was tried by hand: this change holds no code.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
