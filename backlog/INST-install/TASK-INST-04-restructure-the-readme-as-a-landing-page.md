---
id: TASK-INST-04
type: task
title: Restructure the README as a landing page
epic: EP-INST
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-26
---

Make `README.md` read like the front page of an open-source framework instead of a wall of text: a badge row, a two-sentence description, a diagram of how Test Kitchen works, short feature bullets, the install instructions, and a short "why". Asked for by the owner on 2026-12-23 ("a better readme with a mermaid graph or something"), on 2026-12-24 ("I want shields.io badges in the readme"), and on 2026-12-26 ("more akin to the ones on other open source projects … with shields.io badges, installing instructions, etc. the current one is just a wall of text").

## Acceptance criteria

Confirmed by the owner on 2026-12-26 at `/define refine` (decision-log entry "TASK-INST-04 is confirmed and ready"), AC1 to AC6 as written, including the agent's readings named in the notes. The owner had chosen the scope the same day (the layout, the short summaries in place of the long paragraphs, and the badges CI, version, and licence). A "sentence" is prose outside code blocks, from its first word to the next period followed by a space or the end of the paragraph, with its inline code (the dot in a path such as `guide/why.md` ends nothing). A "paragraph" is a run of lines of prose between blank lines; each bullet item and each table row counts as one.

- AC1: Given `README.md`, when a person reads everything before its first `##` heading, then it holds, in this order, the title, the tagline (unchanged), a row of three shields.io badges, and a description of at most two sentences. The badges show the status of the workflow `.github/workflows/ci.yml`, the latest release tag, and the licence (Apache-2.0), and each is an image inside a link to where the fact lives (the workflow's Actions page, the repository's tags page, and `LICENSE`).
- AC2: Given `README.md`, when a person reads the section headed `## How it works`, then it holds one Mermaid flowchart (a `mermaid` code block) of five nodes joined by arrows in this order: definition, delivery, review, gates, merge. The definition node names `playbooks/define.md`; the delivery node lists plan, failing tests, implementation, and check, and names `playbooks/deliver.md`; the review node names `playbooks/review.md`; the gates and merge nodes each name `scripts/deliver.py`. A back-edge (for example from review to implementation) is allowed and not required. The diagram renders on GitHub, which is checked on the draft change request.
- AC3: Given `README.md`, when a person lists its `##` headings, then they are, in order: `How it works`, `Features`, `Why`, `Install`, `Usage`, `Works with any agent`, `Requirements`, `Documentation`, `License`.
- AC4: Given `README.md`, when a person reads `## Features` and `## Why`, then `## Features` is a bullet list with one bullet for each of today's six (the definition workflow, the delivery workflow, the scripts, the merge guard, CI, the playbooks and installer), each at most two sentences, and `## Why` is one to three bullets followed by a link to `guide/why.md`. No paragraph of `README.md` outside the `## Install` section has more than three sentences.
- AC5: Given the `## Install` section of `README.md` (from `## Install` to the next `##`), when this task is delivered, then it is the same, word for word and code block for code block, as on the default branch when the change request is opened; US-INST-32 changes its commands and pins.
- AC6: Given the delivered `README.md`, when `python3 -m unittest tests.test_release` runs, then it passes unchanged, every relative link in the file points to a file or folder that exists, and neither the text nor the diagram uses a word of the banned list in `docs/spec-v0.1.md` ("recipe", "chef", "cook", "taste", "serve", "ingredients") or another kitchen metaphor; the name `Test Kitchen`, the tagline, and file names such as `kitchen.yml` are allowed.

## Notes

- Owner confirmed on 2026-12-26, in the layout the agent showed (title, tagline, and badges; a short description; a diagram; features; install and quick start; usage; works with any agent and requirements; documentation; license, with "Why" cut to a few bullets that link `guide/why.md`): that layout, the cut of the intro and "Why" to short summaries, and the three badges (decision-log entry "The README becomes a landing page"). The agent's reading, which the owner then confirmed with the criteria: the exact headings and order of AC3 (the `Why` and `Works with any agent` headings and where they stand), and one flowchart (not two) under `## How it works`.
- A shields.io badge is an image loaded from a third-party host and carries no secret. Proposed addresses, to be checked when the file is written: `https://img.shields.io/github/actions/workflow/status/iakanoe/TestKitchen/ci.yml?branch=main`, `https://img.shields.io/github/v/tag/iakanoe/TestKitchen?sort=semver`, and `https://img.shields.io/github/license/iakanoe/TestKitchen`. Each links to `https://github.com/iakanoe/TestKitchen/actions/workflows/ci.yml`, `https://github.com/iakanoe/TestKitchen/tags`, and `LICENSE`. `ci.yml` (the workflow named `CI`, the product tests on Python 3.9 and 3.14) is the badge's workflow; `check.yml` is the installed gate. There is no GitHub release, only tags, so the version badge reads tags; once the tag `latest` exists (TASK-INST-05) the badge must still show the highest `vX.Y.Z`, which `sort=semver` is meant to do and the delivery checks.
- `README.md` is also the subject of US-INST-32, which edits the Install section's commands and pins; its AC1 and AC5 read that section from `## Install` to the next `##`, so AC5 keeps the heading and the words, and the INST-R49 sentence "`init.py` is not copied into your project" stays inside it. The two can merge in either order: AC5 holds the section as the default branch has it.
- `README.md` is scanned by `tests/test_release.py`, so every link in it pinned to a tag must name the version in `init.py`; the badge addresses carry no tag.
- The repository's rule against kitchen metaphors (anywhere except the name and the tagline) applies to the diagram and its text.
- This is documentation: no test can show AC1 to AC5, so the final review verifies each by reading the file. GitHub renders Mermaid, but nothing here can render it locally: keep the flowchart to plain `flowchart TD` syntax with simple labels, and look at the rendered file on the draft change request.
- The full reasoning the old "Why" paragraphs gave is in `guide/why.md` ("Every rule in Test Kitchen answers one question: how can a person trust work they did not watch being done?"), so cutting them to bullets loses nothing.

## Open questions

None.
