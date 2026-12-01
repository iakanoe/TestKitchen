---
id: DEC-GRD-06
type: decision
title: Other ways to replace the decision log
epic: EP-GRD
source_reqs: [GRD-R34]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

GRD-R34 lists the writes that ask before `docs/decision-log.md` is replaced or removed. Which of the writes it does not list should ask too, or is the list the whole decision?

## Context

- Found while delivering US-GRD-16 (the guard reads a command's words; it does not run anything). Each of these goes through today, tried against the installed hook on 2026-12-01 (reviewer's probes, not yet re-run by a second person):
  - Code run by an interpreter that names the file: `python3 -c "open('docs/decision-log.md','w')"`. The guard exempts the decision log from the check on code that names a protected path, since it cannot tell an append from a replace there (US-GRD-08, US-GRD-09).
  - In-place writers other than `sed -i` and `perl -i`: `awk -i inplace 1 docs/decision-log.md`, `echo x | sponge docs/decision-log.md`.
  - Git forms that restore it without naming it as a plain path: pathspec magic (`git restore :/docs/decision-log.md`, `git restore ':(top)docs/decision-log.md'`), `git checkout -f`, `git stash`. Other protected files share these forms, which were not checked.
- GRD-R34 names the decided list: a `>` redirect, `cp` or `mv` onto it, `mv` or `rm` of it, `truncate`, `sed -i`, `perl -i`, `git checkout` or `git restore` of it, and a Write call. `EP-GRD`'s boundaries say the guard is not a sandbox: text assembled at run time is out of its reach.
- GRD-R22 asks about code run by a shell or interpreter that names a protected path; the decision log is the one protected path exempted from that check.

## Options

None recorded. Proposals:

- (a) Keep GRD-R34's list as the whole decision; the guard stays a guardrail against mistakes.
  - For: nothing changes; the guard does not grow a list it can never finish.
  - Against: the log can still be replaced or removed unasked by a form nobody listed.
- (b) Ask when code run by an interpreter names the decision log, as it does for every other protected path.
  - For: closes the most likely mistaken form (a script that opens the file for writing) with the rule the other protected paths already follow.
  - Against: a script that only appends or reads the log asks too, so a delivery that records entries through a script would stop unattended runs (the reason the log is exempt, decision log 2026-11-24).
- (c) Also ask for the in-place writers and git forms above (`awk -i inplace`, `sponge`, pathspec magic, `git checkout -f`, `git stash`).
  - For: closes the named gaps.
  - Against: each is a list to maintain, and the same forms stay open for the other protected files unless they are fixed together.

## Recommendation

None yet; a person decides. The agent notes that (b) and (c) are separate: (b) changes what the exemption means, (c) extends a list.

## Decides

US-GRD-16 and US-GRD-18 (their behavior is unchanged by it); a change to the guard would be a new story in this epic.

## Outcome

- Date: 2026-12-01.
- Answer: (a) GRD-R34's list is the whole decision; the guard stays a guardrail against mistakes, and no other way to replace the decision log is added.
- Decided by: Ianick Noejovich.
- Recorded in: GRD-R34 (unchanged); decision log, "How the five open decisions were decided".
