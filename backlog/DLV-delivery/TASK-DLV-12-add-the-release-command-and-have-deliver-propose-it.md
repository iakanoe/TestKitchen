---
id: TASK-DLV-12
type: task
title: Add the release command and have deliver propose it
epic: EP-DLV
source_reqs: [DLV-R79, DLV-R78, DLV-R54]
blocked_by: [TASK-DLV-11, US-DLV-47]
owner: Ianick Noejovich
assignee_type: either
status: draft
---

Add the `/release` command that runs `playbooks/release.md` (TASK-DLV-11), let `playbooks/deliver.md` stop for a release only outside `/release`, and have `/deliver all` propose `/release` when a release looks due. Split from TASK-DLV-11 at its refinement on 2026-12-24 (decision-log entry "Release tickets are refined") because the two together had more criteria than `split_threshold`; the owner then chose to leave the documentation and changelog work to the plan instead of criteria.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `template/claude/skills/release/SKILL.md` has a `name: release` and a `description` that names `/release`, the requests that trigger it (a release, a new version, a tag) and `playbooks/release.md`, and makes `/release` follow `playbooks/release.md` in Claude Code as DLV-R54 says: it tells the agent to read `playbooks/release.md`, `playbooks/deliver.md`, `CONTRIBUTING.md`, `AGENTS.md` (which holds the `Releasing` bullet), and `backlog/README.md` in full first, one file per call and never combined with another command in one shell call, to run the release's final diff review through the `ticket-reviewer` subagent, to ask the version question with AskUserQuestion (headless, as `playbooks/release.md` says), and to keep every push and merge a plain command, with `deliver.py merge-command` run alone and a denial final. `/release` takes no argument.
- AC2: `template/playbooks/deliver.md` changes the "Stop and ask" bullet "a platform setting change, or a deploy, release, restore, or secret change by hand" to read "a platform setting change, or a deploy, restore, or secret change by hand, or a release outside `/release`", and adds a row for `/release` to its Commands table (`Command (Claude Code) | Other agents: ask for | Does`), whose second column says to follow `playbooks/release.md` by name.
- AC3: `template/playbooks/deliver.md` ("Under `/deliver all`" and the hand-off to define) and the Hand-off bullet of `template/claude/skills/deliver/SKILL.md` say that a run of `/deliver all` that has finished its hand-off (the `DECIDE` and `REFINE` rounds and, when `next` printed neither, the question "What should we build next?" answered with nothing to build) and then runs `deliver.py next` again, which still prints `NEXT none` and a `RELEASE` line, proposes `/release` once, however many `RELEASE` lines there are, as the last item before the closing `status`, by telling the person the reason the `RELEASE` line gives and to run `/release` (or, for an agent without slash commands, to follow `playbooks/release.md`). The run never starts it (DLV-R78), and the closing `status` stays the last thing it prints (US-DLV-23/AC3).
- AC4: `template/playbooks/deliver.md` and the Hand-off bullet of `template/claude/skills/deliver/SKILL.md` say that a helper under `/deliver all` neither proposes nor runs `/release`, and that `/deliver <ID>` and `/deliver next` never propose it.
- AC5: `template/playbooks/deliver.md` and the Hand-off bullet of `template/claude/skills/deliver/SKILL.md` say that headless, `/deliver all` runs no rounds, so after it prints the decision briefs and the `REFINE` list (and says, when it printed any, that deciding them may make a ticket ready first) it prints the proposal of AC3 before the closing `status`; and that a run that ends at a stop "Under `/deliver all`" lists (a missing or other `RESULT:` line, the same ticket named again, a failing `next`, a helper that cannot be resumed), or because a person answered the question by naming work to do, makes no proposal.

## Notes

- AC1 traces to DLV-R79 (`/release` in Claude Code) and DLV-R54, which the owner extended on 2026-12-24 to the `/release` skill's reading list, reviewer, question tool and guard lines (decision-log entry "Release tickets are refined again"); that `/release` takes no argument is the agent's proposal, for a person to confirm (a number given with the command is not a confirmation, DLV-R79). AC3 to AC5 trace to DLV-R78 (the proposal). AC2 is the owner's answer at refinement that running `/release` is the request for the release's own steps (decision-log entry "Release tickets are refined", item 5), which DLV-R79 states for the playbook. The headless behavior of the version question is TASK-DLV-11 AC2.
- The documentation and installation work is not a criterion (owner's answer at refinement); the plan carries it under AGENTS.md "Document everything": name `/release` and `playbooks/release.md` where the framework files name `/define`, `/deliver` and their playbooks (`template/AGENTS.md.tmpl` including the placeholder under `## This project`, `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md`, `README.md`, `guide/agents.md`, `guide/workflow.md`, the review modes in `template/playbooks/review.md` and `template/claude/agents/ticket-reviewer.md`), list the new files in `guide/install.md` (INST-R46), add `## Unreleased` entries to `CHANGELOG.md` (created when absent; each ticket of the release flow writes its own, and this one writes the command's, the playbook's and the stop-list change, with a migration note that a project needs a `Releasing` bullet before its first `/release`), and refresh the root copies through `init.py update --source .`.
- AC2 narrows the stop item that US-DLV-31/AC1 and DLV-R39 describe: a release by hand, or outside `/release`, still stops, and a release by `/release` does not, so it contradicts no done criterion. The delivery says so in the change request. DLV-R39's list of stops and DLV-R45's "the three playbooks" (the contributing guide) then drift from the files; the delivery proposes the `docs/` wording to a person.
- The proposal waits for the hand-off: it is made only when `next` still prints a `RELEASE` line after the `DECIDE` and `REFINE` rounds, so it is never stale because a ticket became ready. US-DLV-47 prints one line per complete slice, and a complete slice stays unproposed while another ticket is ready. Where it goes (just before the closing `status`, so US-DLV-23/AC3 and the Commands row of `/deliver all` hold and nothing is replaced) is the owner's answer on 2026-12-24. Change requests waiting at "ready to merge" under `pr` or `supervised` do not stop the proposal; `next` skips their tickets (their branches are taken).
- How each criterion is shown is settled in the plan. The strings of AC1 to AC5 can be read by a test; the order and the "once" of AC3 and the stops of AC5 are shown by the review of the text.

## Open questions

- None.
