---
id: DEC-DEF-06
type: decision
title: Refined wording for in-progress tickets
epic: EP-DEF
source_reqs: [DEF-R20, DEF-R44]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

Should the "Done" texts say that in-progress tickets, not only ready ones, need a `refined:` date?

## Context

- Found on 2026-11-26 while delivering TASK-DEF-03: the "Done" paragraph of `playbooks/define.md` and `guide/define.md`, "Done means no gaps", say "every ready ticket refined", while `backlog_check.py --gaps` (DEF-R20) lists every `ready` or `in-progress` story, task, or spike without `refined:`.
- TASK-DEF-03's plan review held the change outside its criteria (DEF-R44 names observed requirements, drafts, and coverage only), so it was left out.
- The difference rarely shows: a ticket becomes `in-progress` from `ready`, so it was normally refined before.

## Options

None recorded. Proposals:

- (a) Say "every ready or in-progress ticket refined" in both texts, matching `--gaps`.
  - For: the texts then describe exactly what `--gaps` checks, as DEF-R44 promises; two words in two files.
  - Against: a follow-up task for a case that rarely shows, since a ticket reaches `in-progress` from `ready`.
- (b) Keep the wording; the in-progress case follows from the ready one.
  - For: no work, and in practice an in-progress ticket was refined while it was ready.
  - Against: the texts stay different from `--gaps`, which DEF-R44 says they describe exactly.

## Recommendation

(a): the texts promise to describe exactly what `--gaps` checks (DEF-R44), and the change is two words in two files.

## Decides

A follow-up documentation task under EP-DEF on (a); nothing on (b).

## Outcome

- Date: 2026-12-01.
- Answer: (a) The "Done" texts say "every ready or in-progress ticket refined", matching `--gaps`.
- Decided by: Ianick Noejovich.
- Recorded in: requirement DEF-R53; TASK-DEF-09; decision log, "How the five open decisions were decided".
