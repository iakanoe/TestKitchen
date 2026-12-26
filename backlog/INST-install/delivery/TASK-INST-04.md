# Delivery record: TASK-INST-04

- Branch: `task-inst-04-restructure-the-readme-as-a-landing-page`
- Ticket: TASK-INST-04
- Change request: #110 https://github.com/iakanoe/TestKitchen/pull/110

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

TASK-INST-04 Restructure the README as a landing page (requirements none). Status: `done`.

## Plan

This is a documentation task: no tagged test can prove a layout, so step 6 is skipped as the playbook's Tasks variant says, and each row says how its criterion is shown. The shown-by checks are a throwaway script outside the repository (it reads `README.md` and `git show origin/main:README.md`) and the diff; the script's output, and the `grep` outputs, are pasted into `## Checks` so the record shows what was shown, and the final reviewer confirms each by reading the file. AC6's first part is the existing test, run unchanged.

The new `README.md`, section by section (the text is written at step 7 and reviewed in the diff):

- Top: `# Test Kitchen`, the tagline line unchanged, three badges on one line (CI: `https://img.shields.io/github/actions/workflow/status/iakanoe/TestKitchen/ci.yml?branch=main&label=CI` linking to `https://github.com/iakanoe/TestKitchen/actions/workflows/ci.yml`; version: `https://img.shields.io/github/v/tag/iakanoe/TestKitchen?sort=semver&filter=v*&label=version` linking to `https://github.com/iakanoe/TestKitchen/tags`; licence: `https://img.shields.io/github/license/iakanoe/TestKitchen` linking to `LICENSE`), then two sentences: what it is, and that the requirements, tickets, tests, reviews, and decisions live in the repository as plain markdown and nothing merges unless the gates pass. The three addresses were fetched on 2026-12-26 and show `CI: passing`, `version: v0.2.0`, and `license: Apache-2.0`; `filter=v*` is added so that the tag `latest` (TASK-INST-05) can never be the number shown.
- `## How it works`: one Mermaid flowchart block (written `flowchart TD`; the owner asked after looking at the render for `flowchart LR`, see the Review report), five quoted-label nodes in order (definition, delivery, review, gates, merge) with the names the criterion gives, and one back-edge from review to delivery.
- `## Features`: six bullets, one per capability of today's "What you get", each one or two sentences.
- `## Why`: three bullets (evidence, records, a person decides) and a link to `guide/why.md`.
- `## Install`: today's section, moved and not edited.
- `## Usage`: today's "Quick tour", its code block and its sentence about other agents kept.
- `## Works with any agent`, `## Requirements`, `## Documentation`, `## License`: today's text, kept, with the Documentation table unchanged.

| Criterion | Tests |
| --- | --- |
| TASK-INST-04/AC1 | No tagged test (a layout). Shown by the throwaway script: the text before the first `## ` is, in order, `# Test Kitchen`, the tagline line equal to the one on `origin/main`, one line holding three `[![…](https://img.shields.io/…)](…)` badges whose images are the three addresses of this plan and whose link targets are the Actions page of `ci.yml`, the tags page, and `LICENSE`, and a paragraph of two sentences (counted as TASK-INST-04's own criteria define a sentence: from its first word to the next period followed by a space or the end of the paragraph). The three image addresses were fetched and render. The final reviewer confirms. |
| TASK-INST-04/AC2 | No tagged test (a diagram). Shown by the script: `## How it works` holds one ` ```mermaid ` block of five nodes in the order definition, delivery, review, gates, merge, with `playbooks/define.md`, `playbooks/deliver.md`, `playbooks/review.md` in the first three, `scripts/deliver.py` in each of the last two, and the delivery node listing plan, failing tests, implementation, and check. That GitHub renders it is checked on the draft change request's rendered `README.md` (the branch's file view), and the result is reported as it is; if it cannot be looked at, the report says "not verified" and the person is asked. |
| TASK-INST-04/AC3 | No tagged test. Shown by `grep -n '^## ' README.md`, which prints exactly: How it works, Features, Why, Install, Usage, Works with any agent, Requirements, Documentation, License, in that order. |
| TASK-INST-04/AC4 | No tagged test. Shown by the script: `## Features` is a bullet list of six items each of at most two sentences, one per capability named in the criterion; `## Why` is three bullets and a line linking `guide/why.md`; and no paragraph (a run of prose lines between blank lines, a bullet item or a table row each counting as one) outside the Install section has more than three sentences. |
| TASK-INST-04/AC5 | No tagged test. Shown by the script: the text from `## Install` up to the next `## ` of `README.md` equals, byte for byte, the same span of `git show origin/main:README.md` (after a `git fetch`, and run again just before the merge in case US-INST-32 landed in between); the INST-R49 sentence "`init.py` is not copied into your project" is inside it. |
| TASK-INST-04/AC6 | `python3 -m unittest tests.test_release` run unchanged (it passes before and after); the script checks that every relative link target of `README.md` exists, and `grep -inE 'recipe|chef|cook|taste|serv(e|ing)|ingredient|menu|oven|stir|bake|flavo|dish|meal|season' README.md` and `grep -in 'kitchen' README.md` list every hit, which are only the tagline line, the name `Test Kitchen`, the file names `kitchen.yml` and `.kitchen-new` (the last is in the Install section, which is unchanged), and `TestKitchen` in the repository's own URLs. The final reviewer confirms by reading the lists. |

Files to change: `README.md`; the ticket file (status `done`); `backlog/INST-install/TASK-INST-05-move-the-latest-tag-with-a-workflow.md` (one note, not a criterion, saying that its delivery checks that the README's version badge still shows the highest `vX.Y.Z` once `latest` exists); `docs/decision-log.md` (one entry); `CHANGELOG.md` (one `## Unreleased` entry: the README is restructured, `Migration: none`); the delivery record. No code and no test file changes, so there is no freeze and no `gate red`.

Data changes: none. Interfaces: none. User-visible parts: `README.md` (the whole page).

Constrained by: no accepted ADR (`docs/architecture/` holds only its README). INST-R49 (the Install section keeps the sentence that `init.py` is not copied) and the repository's rule against kitchen metaphors. No open DEC applies. Related tickets: US-INST-32 (draft; edits the Install section's commands later) and TASK-INST-05 (draft; creates the tag `latest`).

## Gaps found

- TASK-INST-05: once `latest` exists, the version badge must still show the highest `vX.Y.Z`; the badge address filters to tags that start with `v` and sorts by semver, so it should, and this change adds a note to TASK-INST-05 that its delivery checks it.

## Decisions

- Built choices the ticket left open, and the owner's change of the diagram's direction to left to right after looking at the rendered page: the badges' extra parameters (`label=CI`, `label=version`, and `filter=v*` so that only tags starting with `v` count, which keeps the tag `latest` from ever being the version shown); the diagram's one back-edge from review to delivery; and the three themes of `## Why` (evidence, records, a person decides). Log: TASK-INST-04 the README landing page is built

## Platform changes

- None

## Test changes

None

## Review report

Plan review (CRITICAL: 0, WARNING: 2, SUGGESTION: 4):
- WARNING, `## Decisions` said "None" while the plan makes built choices: it now lists them and ends with `Log: TASK-INST-04 the README landing page is built`.
- WARNING, the badge follow-up was filed in a ticket that did not hold it: a note (not a criterion) is added to TASK-INST-05 and the plan lists that file.
- SUGGESTION, the AC6 word check missed inflections and had no list of `kitchen` hits: the plan and the checks below use a wider word list without `-w` and list every hit.
- SUGGESTION, the plan cited US-INST-32's sentence definition: it now cites TASK-INST-04's own.
- SUGGESTION, the AC5 baseline may be stale: the comparison runs after a `git fetch` and again before the merge.
- SUGGESTION, the script lives outside the repository: its output is pasted under Checks.

Diff review (CRITICAL: 0, WARNING: 0, SUGGESTION: 1):
- SUGGESTION, `filter=v*` was added to the ticket's proposed badge address and should be logged: it is, in the decision-log entry above, with the reason.

Reviewed commit: 256de6935775187ebd81c23a52e4a314d49b2794
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

After the diff review, at the owner's request (they looked at the rendered page, said it renders, and asked for the order to be horizontal), the flowchart's direction changed from `flowchart TD` to `flowchart LR` and its labels were wrapped with more `<br/>` to fit the page width. Nothing else in `README.md` changed. The AC1 to AC6 checks and the Mermaid parse were rerun and pass; this change was not reviewed again.

## Checks

- `python3 scripts/deliver.py check`: PASS (660 passed), on the commit the diff review read; the changes since are the decision-log entry, the ticket's `status: done`, and the delivery record.
- `python3 -m unittest tests.test_release`: OK (2 tests), unchanged.
- `python3 scripts/backlog_check.py`: 0 errors, 19 warnings (each "DEC-… is decided; revisit this seam", unchanged).
- No `gate red` and no freeze: no tagged test exists for a documentation task, as the plan says.
- The three badge addresses, fetched on 2026-12-26: `CI: passing`, `version: v0.2.0`, `license: Apache-2.0`.
- The Mermaid block parses as a `flowchart-v2` diagram with Mermaid 13.0.0 (`mermaid.parse`), and a deliberately broken block fails with "Unclosed node label". That proves the syntax and not what GitHub draws: the browser tool was not connected, so that GitHub renders it (AC2's last sentence) is not verified by the agent and is the person's to look at on this change request's file view.
- After the change to `flowchart LR` the Mermaid block still parses as `flowchart-v2`, and the script below passes (its output is of the final file). The owner saw the top-to-bottom version render; that the left-to-right version renders is theirs to confirm.
- The throwaway script that reads `README.md` and `origin/main:README.md` (outside the repository), its output:

```
PASS AC1 title
PASS AC1 tagline equals main's
PASS AC1 three badges in one block
PASS AC1 badge addresses and links
PASS AC1 description of at most two sentences
   description sentences: 2
PASS AC2 one mermaid block
PASS AC2 five nodes in order
PASS AC2 names
PASS AC2 delivery lists plan, failing tests, implementation, check
PASS AC2 arrows join the five in order
   edges: [('A', 'B'), ('B', 'C'), ('C', 'B'), ('C', 'D'), ('D', 'E')]
PASS AC3 headings
PASS AC4 six feature bullets
PASS AC4 each feature bullet at most two sentences
PASS AC4 Why has one to three bullets and links guide/why.md
PASS AC4 no paragraph outside Install over three sentences
   paragraph sentence counts, max: 2
PASS AC5 Install section equals main's byte for byte
PASS AC5 INST-R49 sentence inside it
PASS AC6 relative links exist
   relative links: ['CHANGELOG.md', 'LICENSE', 'examples/', 'guide/agents.md', 'guide/concepts.md', 'guide/configuration.md', 'guide/define.md', 'guide/hosts.md', 'guide/install.md', 'guide/test-runners.md', 'guide/why.md', 'guide/workflow.md']
   banned-word hits: ['*Let the agents cook (then taste the food) AKA vibecoding for devs wit']
PASS AC6 banned words only in the tagline
   'kitchen' hits: ['# Test Kitchen', '[![CI](https://img.shields.io/github/actions/workflow/status', 'Test Kitchen is a small framework you install into a reposit', "Run it from the root of the project's git repository. All th", 'curl -fsSL https://raw.githubusercontent.com/iakanoe/TestKit', 'git clone --branch v0.2.0 https://github.com/iakanoe/TestKit', 'python3 TestKitchen/init.py --target path/to/your/project', 'Install Test Kitchen v0.2.0 in this repository by following', 'https://github.com/iakanoe/TestKitchen/blob/v0.2.0/AGENT-INS', '`init.py` is not copied into your project. To check the inst', 'In agents other than Claude Code, ask the agent to "follow `', '**Claude Code is recommended:** Test Kitchen was developed a', '| [guide/configuration.md](guide/configuration.md) | Every `', '| [guide/workflow.md](guide/workflow.md) | A day with Test K', '[examples/](examples/) holds `kitchen.yml` files for several']
RESULT: ALL PASS
```

- `grep -n '^## ' README.md`:

```
9:## How it works
20:## Features
29:## Why
37:## Install
66:## Usage
76:## Works with any agent
82:## Requirements
88:## Documentation
104:## License
```

- `grep -in kitchen README.md` (the name, the tagline, the file names `kitchen.yml` and `.kitchen-new`, and `TestKitchen` in the repository's own URLs):

```
1:# Test Kitchen
5:[![CI](https://img.shields.io/github/actions/workflow/status/iakanoe/TestKitchen/ci.yml?
7:Test Kitchen is a small framework you install into a repository so AI agents can define 
39:Run it from the root of the project's git repository. All three paths install the same 
44:curl -fsSL https://raw.githubusercontent.com/iakanoe/TestKitchen/v0.2.0/init.py | pytho
52:git clone --branch v0.2.0 https://github.com/iakanoe/TestKitchen.git
53:python3 TestKitchen/init.py --target path/to/your/project
59:Install Test Kitchen v0.2.0 in this repository by following
60:https://github.com/iakanoe/TestKitchen/blob/v0.2.0/AGENT-INSTALL.md
64:`init.py` is not copied into your project. To check the install any time, run `curl -fs
74:In agents other than Claude Code, ask the agent to "follow `playbooks/define.md`" or "f
80:**Claude Code is recommended:** Test Kitchen was developed and tested there, and it is 
93:| [guide/configuration.md](guide/configuration.md) | Every `kitchen.yml` key, with exam
94:| [guide/workflow.md](guide/workflow.md) | A day with Test Kitchen: define, deliver, st
102:[examples/](examples/) holds `kitchen.yml` files for several stacks. [CHANGELOG.md](CH
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)
