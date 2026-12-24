---
id: TASK-DLV-12
type: task
title: Add the release command and name it in the framework files
epic: EP-DLV
source_reqs: [DLV-R79, DLV-R78, DLV-R54, INST-R46]
blocked_by: [TASK-DLV-11, US-DLV-47]
owner: TBD
assignee_type: either
status: draft
---

Add the `/release` command that runs `playbooks/release.md` (TASK-DLV-11), have `/deliver all` propose it when a release looks due, and name it where the framework files name `/define` and `/deliver`. Split from TASK-DLV-11 at its refinement on 2026-12-24 (decision-log entry "Release tickets are refined") because the two together had more criteria than `split_threshold`.

## Acceptance criteria

Proposals by the agent, not confirmed; a person settles the criteria in `/define refine` before this task is `ready`.

- AC1: `template/claude/skills/release/SKILL.md` makes `/release` follow `playbooks/release.md` in Claude Code. It tells the agent to read `playbooks/release.md`, `playbooks/deliver.md`, `CONTRIBUTING.md`, `AGENTS.md` (which holds the `Releasing` bullet), and `backlog/README.md` in full first, one file per call and never combined with another command in one shell call (DLV-R54); to run the final diff review of a release through the `ticket-reviewer` subagent; to ask the version question with AskUserQuestion; and, headless, to print the proposal and the question and stop.
- AC2: `template/playbooks/deliver.md` changes the "Stop and ask" bullet "a platform setting change, or a deploy, release, restore, or secret change by hand" to read "a platform setting change, or a deploy, restore, or secret change by hand, or a release outside `/release`", and says that only a person runs `/release`: a helper under `/deliver all` never does (AC3).
- AC3: `template/playbooks/deliver.md` ("Under `/deliver all`" and the hand-off to define) and the Hand-off bullet of `template/claude/skills/deliver/SKILL.md` say that when the run is about to end and `deliver.py next` still prints a `RELEASE` line after the hand-off's rounds, the closing report proposes `/release` once, however many `RELEASE` lines there are, by telling the person to run `/release`; the run never starts it (DLV-R78), `/deliver <ID>` and `/deliver next` never propose it, and headless the proposal is printed with the other questions.
- AC4: `template/AGENTS.md.tmpl` (the `playbooks/` row, the rule "Commit only through the workflow", the workflow section, and the placeholder under `## This project`, which mentions the `Releasing` bullet that `/release` looks for), `template/CLAUDE.md.tmpl`, `template/CONTRIBUTING.md` (its pointer to the playbooks and its summary of the stop list), `README.md`, `guide/agents.md`, and `guide/workflow.md` name `/release` and `playbooks/release.md` where they name `/define` and `/deliver` and their playbooks, and `guide/install.md` lists the new files among the installed files (INST-R46).
- AC5: `CHANGELOG.md` has a `## Unreleased` section (created when absent) with an `### Added` entry for the command and the playbook, a `### Changed` entry for the change to `deliver.md`'s stop list and its closing proposal, and a `### Migration notes` entry saying that a project needs a `Releasing` bullet in `## This project` before its first `/release`.
- AC6: After delivery the files that `init.py update --source .` writes equal their sources in `template/` (the hashes `kitchen.lock` records), and `init.py doctor` passes.

## Notes

- AC1 to AC3 trace to DLV-R79 (running `/release`, and its stop list), DLV-R78 and DLV-R54. AC4 to AC6 are the repository's own rules, not new product behavior: AGENTS.md "Document everything" (the files and the changelog a change must update), INST-R46 (the installed-file list) and the rule that root copies change only through `init.py update`. A person confirms at the next checkpoint that no new requirement is wanted for them.
- AC2 narrows the stop item that US-DLV-31/AC1 and DLV-R39 describe: a release by hand, or a release outside `/release`, still stops, and a release by `/release` does not, so it contradicts no done criterion; the delivery says so in the change request. AC4's pointer in `CONTRIBUTING.md` adds a fourth playbook to the three that DLV-R45 and US-DLV-36/AC1 name; the delivery says so as well.
- AC3's proposal waits for the hand-off: it is made only when `next` still prints a `RELEASE` line after the `DECIDE` and `REFINE` rounds, so a proposal is never stale because a ticket became ready. US-DLV-47 prints one line per complete slice, and a complete slice stays unproposed while another ticket is ready.
- How each criterion is shown is settled in the plan. File presence, the strings of AC1 to AC5, and the hashes of AC6 can be read by a test.
- AC5 creates `## Unreleased` because the changelog has none after release 0.2.0.

## Open questions

- None.
