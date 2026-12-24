---
id: TASK-DLV-12
type: task
title: Add the release command and have deliver propose it
epic: EP-DLV
source_reqs: [DLV-R79, DLV-R78, DLV-R54]
blocked_by: [TASK-DLV-11, US-DLV-47]
owner: TBD
assignee_type: either
status: draft
---

Add the `/release` command that runs `playbooks/release.md` (TASK-DLV-11), let `playbooks/deliver.md` stop for a release only outside `/release`, and have `/deliver all` propose `/release` when a release looks due. Split from TASK-DLV-11 at its refinement on 2026-12-24 (decision-log entry "Release tickets are refined") because the two together had more criteria than `split_threshold`; the owner then chose to leave the documentation and changelog work to the plan instead of criteria.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `template/claude/skills/release/SKILL.md` has a `name: release` and a `description` that names `/release`, the requests that trigger it (a release, a new version, a tag) and `playbooks/release.md`, and makes `/release` follow `playbooks/release.md` in Claude Code: it tells the agent to read `playbooks/release.md`, `playbooks/deliver.md`, `CONTRIBUTING.md`, `AGENTS.md` (which holds the `Releasing` bullet), and `backlog/README.md` in full first, one file per call and never combined with another command in one shell call, as the skills of `/define` and `/deliver` do, to run the release's final diff review through the `ticket-reviewer` subagent, and to ask the version question with AskUserQuestion (headless, as `playbooks/release.md` says); it carries the guard lines of the `deliver` skill (pushes and merges are plain commands, `merge-command` runs alone, a denial is final).
- AC2: `template/playbooks/deliver.md` changes the "Stop and ask" bullet "a platform setting change, or a deploy, release, restore, or secret change by hand" to read "a platform setting change, or a deploy, restore, or secret change by hand, or a release outside `/release`", and adds a row for `/release` to its Commands table (`Command (Claude Code) | Other agents: ask for | Does`), whose second column says to follow `playbooks/release.md` by name.
- AC3: `template/playbooks/deliver.md` ("Under `/deliver all`" and the hand-off to define) and the Hand-off bullet of `template/claude/skills/deliver/SKILL.md` say that a run of `/deliver all` that is about to end, with `deliver.py next` run again after the hand-off's rounds still printing `NEXT none` and a `RELEASE` line, proposes `/release` once, as the last item of the run's final message (after the hand-off, including its question "What should we build next?", and after the closing `status`), however many `RELEASE` lines there are, by telling the person to run `/release` (or, for an agent without slash commands, to follow `playbooks/release.md`). The run never starts it (DLV-R78), a helper under `/deliver all` neither proposes nor runs it, and `/deliver <ID>` and `/deliver next` never propose it. Headless runs no rounds, so it prints the proposal last, after any decision briefs and the `REFINE` list, and says that deciding them may make a ticket ready first. A run that stops early (a helper's `RESULT: question`, a missing `RESULT:` line, a failing `next`) makes no proposal.

## Notes

- AC1 and AC3 trace to DLV-R79 (`/release` in Claude Code) and DLV-R78 (the proposal). AC2 is the owner's answer at refinement that running `/release` is the request for the release's own steps (decision-log entry "Release tickets are refined", item 5), which DLV-R79 states for the playbook. AC1's reading list, the `ticket-reviewer` instruction and the guard lines follow the skills of `/define` and `/deliver` (DLV-R54) and are the agent's proposals, for a person to confirm. The headless behavior of the version question is TASK-DLV-11 AC2.
- The documentation and installation work is not a criterion (owner's answer at refinement); the plan carries it under AGENTS.md "Document everything": name `/release` and `playbooks/release.md` where the framework files name `/define`, `/deliver` and their playbooks (`template/AGENTS.md.tmpl` including the placeholder under `## This project`, `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md`, `README.md`, `guide/agents.md`, `guide/workflow.md`, the review modes in `template/playbooks/review.md` and `template/claude/agents/ticket-reviewer.md`), list the new files in `guide/install.md` (INST-R46), add `## Unreleased` entries to `CHANGELOG.md` (created when absent; each ticket of the release flow writes its own, and this one writes the command's, the playbook's and the stop-list change, with a migration note that a project needs a `Releasing` bullet before its first `/release`), and refresh the root copies through `init.py update --source .`.
- AC2 narrows the stop item that US-DLV-31/AC1 and DLV-R39 describe: a release by hand, or outside `/release`, still stops, and a release by `/release` does not, so it contradicts no done criterion. The delivery says so in the change request. DLV-R39's list of stops and DLV-R45's "the three playbooks" (the contributing guide) then drift from the files; the delivery proposes the `docs/` wording to a person.
- The proposal waits for the hand-off: it is made only when `next` still prints a `RELEASE` line after the `DECIDE` and `REFINE` rounds, so it is never stale because a ticket became ready. US-DLV-47 prints one line per complete slice, and a complete slice stays unproposed while another ticket is ready.
- How each criterion is shown is settled in the plan. The strings of AC1 to AC3 can be read by a test.

## Open questions

- None.
