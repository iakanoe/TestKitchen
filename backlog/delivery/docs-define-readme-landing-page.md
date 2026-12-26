# Delivery record: docs/define-readme-landing-page

- Branch: `docs/define-readme-landing-page`
- Ticket: None
- Change request: #109 https://github.com/iakanoe/TestKitchen/pull/109

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Defines TASK-INST-04 as "Restructure the README as a landing page", after the owner widened its scope, and marks it `ready` once the owner confirmed its criteria and named the owner.

## Plan

No ticket is delivered, so no criterion rows. At `/define refine` on 2026-12-26 the owner answered, option (a) of each: restructure `README.md` into the layout the agent showed (title, tagline and badges; a short description; a diagram; features; install and quick start; usage; works with any agent and requirements; documentation; license), cut the intro and "Why" to short summaries linking `guide/why.md`, and show three badges (CI status of `ci.yml`, the latest tag, the licence). The owner then confirmed AC1 to AC6 as written, named themself the owner, and the task is `ready` with `refined: 2026-12-26`.

What is written: TASK-INST-04 is retitled and its file renamed (`git mv` to `TASK-INST-04-restructure-the-readme-as-a-landing-page.md`), its criteria rewritten from two proposals (a diagram, badges) to six, and its open questions closed; US-INST-32's note about this task is reworded, because the task no longer only adds a diagram and badges; two decision-log entries.

The task keeps US-INST-32's Install section as it is (its AC5), so the two merge in either order.

Constrained by: INST-R49 (the Install section keeps the sentence that `init.py` is not copied), the repository's rule against kitchen metaphors. No ADR applies, and no DEC is open for it.

## Gaps found

- TASK-INST-04: its delivery cannot render the Mermaid diagram locally, so AC2 is checked on the rendered file of its draft change request; the ticket says so.
- TASK-INST-05: once the tag `latest` exists, the version badge (`sort=semver`) must still show the highest `vX.Y.Z`; TASK-INST-04's delivery checks it, and could not be checked here (no network from the review).
- TASK-DLV-11, TASK-DLV-12, TASK-DLV-10, US-INST-32, TASK-INST-05, TASK-INST-06, US-DLV-47: still `draft`, with criteria that are the agent's proposals, until the owner confirms them.

## Decisions

- The README becomes a landing page: the layout, the short summaries in place of the long paragraphs, and the three badges. Log: The README becomes a landing page
- TASK-INST-04's six criteria, with the agent's readings (the headings and order of AC3, one flowchart of five nodes, the banned-word list of AC6), are confirmed and the task is `ready`. Log: TASK-INST-04 is confirmed and ready

## Platform changes

- None

## Test changes

None

## Review report

Ticket review of TASK-INST-04 (CRITICAL: 0, WARNING: 5, SUGGESTION: 5):
- WARNING, Notes named a layout that does not match AC3: the note names the layout in the words the agent showed and marks the headings and order of AC3 as the agent's reading, which the owner then confirmed.
- WARNING, no decision-log entry for the owner's choices: added, "The README becomes a landing page".
- WARNING, AC2 had two readings: it now fixes five nodes in order, what each names, that a back-edge is allowed and not required, and that the diagram renders on GitHub.
- WARNING, "no kitchen metaphor" had no testable definition: AC6 cites the banned list of `docs/spec-v0.1.md` and allows the name, the tagline, and file names such as `kitchen.yml`.
- WARNING, the owner was TBD: Ianick Noejovich.
- SUGGESTIONS: AC2 requires that the diagram renders; the sentence rule uses US-INST-32's wording and says a bullet item or table row is a paragraph; `## Why` is one to three bullets; AC5 says "when the change request is opened"; the link targets of the badges are in the notes. All made.
The fixes were not reviewed again.

## Checks

- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings, all "DEC-… is decided; revisit this seam"; `deliver.py next` now names TASK-INST-04.
- `python3 scripts/deliver.py check`: PASS (660 passed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
