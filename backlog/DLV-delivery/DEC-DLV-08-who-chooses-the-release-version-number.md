---
id: DEC-DLV-08
type: decision
title: Who chooses the release version number
epic: EP-DLV
source_reqs: [DLV-R76]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

Who chooses the version number of a release run by `/release`?

## Context

- The "Releasing" bullet in `AGENTS.md` says a person chooses the number (step 2). Release 0.2.0's number was the agent's choice on the owner's instruction, to be confirmed before the tag.
- A published number cannot be taken back, and whether a change is breaking is a judgement (the 0.2.0 minor bump rested on `host` becoming required).

## Options

- (a) The agent proposes the number from the changelog and its migration notes, and the person confirms or changes it once, before anything is prepared.
  - For: one question, and the number stays a human commitment.
  - Against: it stops a fully unattended release; the agent's "breaking" judgement can be wrong, which the confirmation catches.
- (b) The agent chooses and applies it when `autonomy` is `merge`.
  - For: fully hands-free.
  - Against: a published number is hard to undo, and semantic-versioning judgement is the agent's weakest call.
- (c) The person always names it.
  - For: the strictest and simplest.
  - Against: the agent gives no help from the changelog.

## Recommendation

(a). It beats (b) because a public number is hard to undo, and beats (c) because the agent can read the changelog for the person. Strongest reason against: it is the one pause in an otherwise automatic release.

## Decides

- Who chooses the version number, and whether a person confirms it.

## Outcome

Decided on 2026-12-24 by Ianick Noejovich: option (a). Recorded in DLV-R76, TASK-DLV-11 (draft), and the decision-log entry "Releases run in the same flow as define and deliver".
