---
id: SPK-DLV-07
type: spike
title: Find every place the workflow text names origin
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
refined: 2026-12-11
---

## Goal

List every place that names `origin` as the git remote the workflow uses, in the workflow's own text (the playbooks, the guide, the skills and agent files, the CI and change-request templates, the `AGENTS.md` and `CONTRIBUTING.md` templates), in the messages, comments, docstrings, and code of the guard and the scripts, in tests, and in live criteria of done tickets, so that stories can make them follow `kitchen.yml`'s `remote` (CONF-R30). The spike is time-boxed to one pass of the search below and ends when its Findings are written and the follow-ups are filed.

## Context

- DEC-CONF-04 was decided as option (b) on 2026-12-04: an optional `remote` key, default `origin`. Its Context says the requirements were searched, not DLV, and the DLV-side text was not searched.
- Found at the ticket reviews of US-DLV-46 and US-GRD-20 (2026-12-04 and 2026-12-10), as examples and not a full list: `template/playbooks/deliver.md` names `origin` in its commands (a fetch in its commands part, the pull in step 1, `git push -u origin <branch>` in step 5, the fetch and merge in step 8, and others), `template/playbooks/review.md` names `origin/<default>`, and three live criteria of done tickets name it: TASK-DLV-09/AC5 ("pushed to origin"), TASK-DLV-09/AC6 ("fetches origin"), and TASK-DLV-09/AC7 ("fetches and merges `origin/<default>`"). Also expected: `template/playbooks/define.md` (the `--refine` branch check), `template/CONTRIBUTING.md` and `guide/agents.md` (the guard's push rule), a live criterion TASK-DLV-09/AC2 that names the diff range `origin/<default>...HEAD` with no replacing story, and history that stays as written (`CHANGELOG.md`, delivery records, the decision log, the approved spec). `AGENTS.md` at the root names a bare local `origin` as a test fixture.
- The guard's own texts name `origin` too: messages (the push help, the force-push ask, the `glab mr create --push` text), comments and docstrings, and code that hard-codes the name (its branch pattern, its remote check, the `remote.origin.push` setting). US-GRD-20 covers the push denial message, the help text, and the push rules (US-GRD-21 the fetch and pull rules); no story covers the guard's comments and docstrings.
- Code outside the guard hard-codes it too: `git ls-remote --heads origin` in `hosts.py` (US-HOST-15), the lookups of `deliver.py` (US-DLV-46, US-CONF-20), and `backlog_check.py` (US-DEF-36).
- With `remote: upstream`, an agent that follows the playbooks runs `git push -u origin <branch>`, which the guard denies (GRD-R46), so the text and the guard disagree until a story fixes it.
- The root copies of the framework files (`playbooks/`, `CONTRIBUTING.md`, `scripts/`, `.claude/`) are an installed release and change only through `init.py update` from `template/` (see `AGENTS.md`, "This project"). `guide/` exists only at the repository root and is edited directly, so the follow-ups differ by route.
- Deliberately kept: the installer detects the host from `origin` at install (INST-R38, unchanged, DEC-CONF-04's Outcome). The lines of `guide/hosts.md`, `guide/install.md`, `guide/configuration.md`, and `AGENT-INSTALL.md` that describe that detection are exempt by line, not by file; the other `origin` lines of those pages describe the gates, the guard, the default branch, or the pushed branches, and belong to the stories named below.
- Already owned: US-DLV-46 covers the delivery scripts and `status` (and `guide/hosts.md` line 42), US-HOST-15 covers the pushed branches (and `guide/hosts.md` line 38), US-CONF-20 covers the default-branch lookup (and `guide/configuration.md` line 72), US-GRD-20 and US-GRD-21 cover the guard's rules, US-DEF-36 covers `--refine`, and US-INST-30 covers `doctor`. None covers the playbook text or the rest listed above.

## Done when

- The search is `grep -rniw origin` (whole word, any case) over `template/`, `guide/`, `docs/`, `backlog/`, `tests/`, `examples/`, `tools/`, `init.py`, `README.md`, `CHANGELOG.md`, `AGENTS.md`, `AGENT-INSTALL.md`, and the root framework files. The findings record the command and a count per file, give each hit in `template/`, `guide/`, `init.py`, and the root files as a file and line with the tree it belongs to (a `template/` and root pair that is identical is listed once with its mapping), and give `tests/` and `backlog/` hits per file with a count and what they pin. Where the search finds nothing (the skills, agents, CI templates, change-request templates, `AGENTS.md.tmpl`), the findings say "none".
- The findings group the hits as: a command an agent runs, a statement of behavior, a message the guard or a script prints, a comment or docstring, code that hard-codes the remote (with the owning story), a test or fixture, an example, and history left as written (delivery records, the decision log, the approved spec, superseded requirements, removed criteria, `CHANGELOG.md`).
- Every live criterion of a done ticket that names `origin` is listed with one disposition: replaced by a story (the criterion is named in that story's `replaces:`; give the ID), kept because the installer detects the host from `origin` (INST-R38), not the workflow's remote (a fixture that contrasts `origin` with the configured remote, or a statement that `host` is never read from the URL), or uncovered. For each uncovered one, the findings name the ticket's `source_reqs`, say whether the requirement's own text names `origin` or CONF-R34 already covers it, and say which places need a requirement change in `docs/` (a person decides it).
- Each follow-up is filed as a draft story, task, or decision, never decided here, and the findings name each one and its route (`template/` plus `init.py update`, or `guide/` in place). The findings also list the frozen tests that pin `origin` text and that a follow-up must change. Changes outside this ticket are limited to those drafts, this ticket's delivery record, and the `## Open` line of this epic and of each epic that gets a follow-up. When the Findings are written, the ticket is `done` and leaves the epic's `## Open` line.

## Findings

Run on 2026-12-21 by the delivering agent, from `main` at `0d8852b` plus the claim commit of this ticket's branch, before any of these Findings or the follow-ups were written. Criteria below are cited as `<ID> AC<n>` with a space, not a slash, so that a later delivery that crosses one out leaves this done spike valid (TASK-DLV-08 is not delivered yet).

### The search

```
grep -rniw origin template guide docs backlog tests examples tools init.py README.md CHANGELOG.md AGENTS.md AGENT-INSTALL.md \
  playbooks scripts .claude .github CONTRIBUTING.md CLAUDE.md kitchen.yml kitchen.lock
```

`-w` matches the whole word in any case, so `origin/main`, `remote.origin.push`, `` `origin` ``, and `origin=True` match, while identifiers with an underscore do not (`origin_branches` and `origin_tracking` in the scripts, `ON_ORIGIN` in a test, `origin.git` file names). It counts lines. The root framework files are `playbooks/`, `scripts/`, `.claude/`, `.github/`, `CONTRIBUTING.md`, `CLAUDE.md`, `kitchen.yml`, `kitchen.lock`, and `backlog/README.md` (inside `backlog/`). 754 matching lines in 119 files:

| Tree | Files | Lines |
| --- | --- | --- |
| `template/` | 9 | 68 |
| root copies of framework files (`playbooks/` 3 files, 11 lines; `scripts/` 4 files, 35 lines; `.claude/hooks/guard.py`, 21 lines; `CONTRIBUTING.md`, 1 line) | 9 | 68 |
| `guide/` | 4 | 10 |
| `docs/` | 8 | 58 |
| `backlog/` | 67 | 202 |
| `tests/` | 18 | 328 |
| `init.py`, `CHANGELOG.md` (8), `AGENTS.md` (1), `AGENT-INSTALL.md` (1) | 4 | 20 |

**None** (the search finds nothing): the skills (`template/claude/skills/`, `.claude/skills/`), the agent files (`template/claude/agents/`, `.claude/agents/`), `template/claude/settings.json`, the CI templates (`template/github/workflows/`, `template/gitlab/gitlab-ci.yml`, `.github/workflows/check.yml`), the change-request templates (`template/github/pull_request_template.md`, `template/gitlab/merge_request_templates/`, `.github/pull_request_template.md`), `template/AGENTS.md.tmpl`, `template/CLAUDE.md.tmpl`, `template/kitchen.yml.tmpl`, `template/backlog/README.md` and `backlog/README.md`, `template/docs/`, `CLAUDE.md`, `kitchen.yml`, `kitchen.lock`, `README.md`, `examples/`, `tools/`, and the guide pages `concepts.md`, `define.md`, `test-runners.md`, `why.md`, and `workflow.md`.

**The trees.** `template/` is the product. Each of these `template/` files is byte-identical (`cmp`) to its installed root copy, so it is listed once below: `template/playbooks/{deliver,review,define}.md` to `playbooks/`, `template/scripts/{deliver,kitchen_lib,backlog_check,hosts}.py` to `scripts/`, `template/claude/hooks/guard.py` to `.claude/hooks/guard.py`, and `template/CONTRIBUTING.md` to `CONTRIBUTING.md`. Root only: `init.py`, `guide/`, `AGENT-INSTALL.md`, `CHANGELOG.md`, `AGENTS.md` (its `## This project` part), `tests/`, `docs/`, `backlog/`. Template only: none. The follow-up route follows from the tree: a `template/` file changes in `template/` and the root copy through `init.py update --source .`; `guide/` and the other root-only files change in place.

Group letters below: **C** a command an agent runs, **S** a statement of behavior, **M** a message a script or the guard prints (or text it writes), **D** a comment or docstring, **H** code that hard-codes the remote, **T** a test or fixture, **X** history left as written. No example project names `origin` (`examples/`: none). The owner is the story that already covers the line, a follow-up filed here, or "kept" with the reason.

### Hits in `template/` (and the identical root copy)

`template/playbooks/deliver.md` (9 lines; root `playbooks/deliver.md`):

| Line | Group | Text | Owner |
| --- | --- | --- | --- |
| 32 | C | `git fetch origin` in "Picking" | TASK-DLV-09 |
| 118 | C | `git pull --ff-only origin <default>` in step 1 | TASK-DLV-09 |
| 188 | C | `git push -u origin <branch>` in step 5 | TASK-DLV-09 |
| 228, 229 | C | `git fetch origin`, `git merge origin/<default>` in step 8 | TASK-DLV-09 |
| 288 | C | `git push origin <branch>` in step 11 | TASK-DLV-09 |
| 317 | C | the same pull, inside the "ready to merge" paragraph of step 12 | TASK-DLV-09 |
| 332 | C | the same pull, in step 14.1 | TASK-DLV-09 |
| 432 | S | the diff range `origin/<default>...HEAD` in "Reviews" | TASK-DLV-09 |

`template/playbooks/review.md` (1; root `playbooks/review.md`): line 21, S, the `diff` mode's range `origin/<default>...HEAD`: TASK-DLV-09. `template/playbooks/define.md` (1; root `playbooks/define.md`): line 208, S, `--refine` lists "tickets `in-progress` with no branch on origin": TASK-DLV-09 (US-DEF-36 changes the script, and its notes do not list this text). `template/CONTRIBUTING.md` (1; root `CONTRIBUTING.md`): line 40, S, the guard's push rule `git push [-u] origin <branch>` and `remote.origin.push`: TASK-DLV-09 (US-GRD-20's notes do not list it).

`template/claude/hooks/guard.py` (21 lines; root `.claude/hooks/guard.py`):

| Line | Group | Text | Owner |
| --- | --- | --- | --- |
| 28, 30 | D | module docstring: the push shape `... origin <branch>` and `remote.origin.push` | US-GRD-22 |
| 128 | D | comment on `TIMEOUT`: the merge gate "fetches origin" | US-GRD-22 |
| 308 | D | comment: remote-free denials keep `origin` in the help line (stale once US-GRD-20 ships) | US-GRD-22 |
| 311 | H | `PLAIN_HELP = plain_help("origin")` | US-GRD-20 AC2 |
| 412 | D | comment on `BRANCH`: the refused `origin/` prefix | kept: GRD-R47 still refuses it |
| 413 | H | `BRANCH` regex refuses an `origin/` prefix | kept: GRD-R47, US-GRD-20 AC2 |
| 466 | D | docstring of the fetch-branch rule: the refused prefixes, `origin/` among them | kept: as above |
| 473 | H | the fetch-branch regex adds `origin` to the refused prefixes | kept: as above |
| 495 | M | fetch and pull denial lists the refused prefixes | kept: correct, US-GRD-21 is done |
| 565 | H | `rest[0] != "origin"` in the push rule | US-GRD-20 AC1, AC2 |
| 566 | M | denial "Push one branch to origin by name: `git push [-u] origin <branch>`" | US-GRD-20 AC2 |
| 580 | H | `^remote\.origin\.(push|mirror)$` | US-GRD-20 AC3 |
| 581 | M | denial "remote.origin.push or remote.origin.mirror is set" | US-GRD-20 AC3 |
| 584 | M | force-push ask "rewrites the branch on origin" | US-GRD-22 AC1 |
| 1009 | D | comment: `remote.origin.push=…` as one example of a loose match | kept: any remote's setting matches |
| 1291 | D | docstring of `guard_glab_create`: "a push is only `git push [-u] origin <branch>`" | US-GRD-22 |
| 1296, 1300 | M | `glab mr create --push` and `--fill` denials name `git push [-u] origin <branch>` | US-GRD-22 AC2 |
| 1336 | M | `gh repo sync` denial names the same push | US-GRD-22 AC2 |
| 1344 | M | host-API merge denial: "the only push is `git push [-u] origin <branch>`" | US-GRD-22 AC2 |

`template/scripts/deliver.py` (20 lines; root `scripts/deliver.py`); every line is owned by US-DLV-46, whose notes name "the usage text and docstrings in `deliver.py` that name `origin`" and `status`'s output text:

| Line | Group | Text | US-DLV-46 criterion |
| --- | --- | --- | --- |
| 23, 24 | D | usage docstring: `gate pr` measures from `origin/<default branch>` | AC1 |
| 820, 822, 823 | D | docstring of the base lookup | AC1 |
| 826, 827 | H | `refs/remotes/origin/{default}` and the returned `origin/{default}` | AC1 |
| 829, 831 | M | `NOTE origin/<default> does not exist: …` and the Stop asking for `--base` | AC1 |
| 848 | M | "merge origin/<default> into the branch" when the host says it cannot be merged | AC4 |
| 873 | H | `git fetch -q origin <default>` | AC3 |
| 874 | M | "could not fetch origin/<default>" | AC3 |
| 883 | H | `merge-base --is-ancestor origin/<default>` | AC2 |
| 884 | M | "the branch is behind origin/<default>" | AC2 |
| 889 | H | `gate_pr(…, f"origin/{default}", …)`: `gate merge` runs `gate pr` against it | AC1 |
| 941 | D | docstring of `origin_tracking`: "Branches origin had at the last fetch" | AC5, AC6 |
| 942, 943 | H | `for-each-ref refs/remotes/origin/` and the prefix cut | AC5, AC6 |
| 974 | D | comment in `status`: the branches origin had at the last fetch | AC5, AC6 |
| 987 | M | `status` prints `on origin` or `not on origin` | AC5 |

`template/scripts/kitchen_lib.py` (10 lines; root `scripts/kitchen_lib.py`): 220 H `DEFAULT_REMOTE = "origin"` (kept: it is the CONF-R30 default); 235 D comment on `Config.remote` ("the scripts and the guard read this field in later stories"), stale once the stories ship: TASK-CONF-04; 325 D the host is not read from the `origin` remote (kept: CONF-R29); 333 D `remote` absent means `origin` (kept: CONF-R30); 511, 513, 515, 516 D docstring of `default_branch`: the default, and an `origin` that points elsewhere (kept: US-CONF-20); 685 T the self-test's expectation of the default (kept); 707 D self-test comment (kept).

`template/scripts/backlog_check.py` (3 lines; root `scripts/backlog_check.py`): 723 M `in-progress, but branch … is not on origin`, 728 D docstring of `origin_branches`, 814 M the `("origin", "branches not checked: …")` warning label: all US-DEF-36 (its notes list `refine`, `origin_branches`, and the label). Line 731, `hosts.Host(root)`, holds no `origin` word but is the hard-coding: a host built with no configuration reads `origin`; US-DEF-36 owns it ("the host must be built with the loaded configuration").

`template/scripts/hosts.py` (2 lines; root `scripts/hosts.py`): 122 D docstring of `Host.remote`: a host built with no configuration reads `origin`, "as `backlog_check.py` still builds one" (the second half goes stale when US-DEF-36 ships): TASK-CONF-04; 130 D docstring of `pushed_branches`: an `origin` does not stand in for a configured remote (kept: US-HOST-15 AC4).

### Hits in `guide/`, `init.py`, and the other root-only files

| File and line | Group | Text | Owner |
| --- | --- | --- | --- |
| `guide/agents.md` 22 | S | the guard's push rule: exactly `git push [-u] origin <branch>` | US-GRD-22 (in place) |
| `guide/agents.md` 24 | S | fetch and pull go through the `remote` of `kitchen.yml` (`origin` when it is not set) | kept: follows `remote` (US-GRD-21, done) |
| `guide/configuration.md` 41 | S | `host`: never read from `origin`; the installer detects it once from `origin` | kept: CONF-R29, INST-R38 |
| `guide/configuration.md` 42 | S | the `remote` row: default `origin`; "the scripts, the guard, and `doctor` start using it as their stories ship" | TASK-CONF-04 (the default stays) |
| `guide/configuration.md` 73 | S | the default branch is detected from `<remote>/HEAD`, `origin` unless `remote` is set | kept: follows `remote` (US-CONF-20, done); the ticket's "line 72" is now line 73 |
| `guide/hosts.md` 7 | S | the scripts never read the `origin` remote to choose the host | kept: CONF-R29 |
| `guide/hosts.md` 9 | S | the installer detects the host from `git remote get-url origin` | kept: INST-R38 |
| `guide/hosts.md` 38 | S | manual host: pushed branches of the configured remote (`origin` when not set) | kept: follows `remote` (US-HOST-15, done) |
| `guide/hosts.md` 42 | S | `gate merge` refuses a branch "behind `origin/<default>`" | US-DLV-46 |
| `guide/install.md` 26 | S | the host comes from `--host` or the `origin` remote; the comment says "detected from the origin remote" | kept: INST-R38 |
| `AGENT-INSTALL.md` 27 | S | `git remote get-url origin` decides the host at install | kept: INST-R38 |
| `AGENTS.md` 67 | T | root only (`## This project`): tests use "a bare local `origin`" | kept: a fixture note; `template/AGENTS.md.tmpl` has none |
| `init.py` 818 | D | docstring: the host from the origin remote, "the one place that detects a host" | kept: INST-R38 |
| `init.py` 823 | H | `git remote get-url origin` | kept: INST-R38 |
| `init.py` 826, 828, 830, 831 | M | the reasons the install plan prints (`no origin remote`, `origin is on github.com`, …) | kept: INST-R38 |
| `init.py` 957 | D | comment on the host line | kept: INST-R38, INST-R11 |
| `init.py` 962 | M | the comment written into `kitchen.yml`: "detected from the origin remote (…)" | kept: INST-R38, INST-R11 |
| `init.py` 1452 | M | `doctor`: "kitchen.yml or the origin remote says host …, but the CI files installed are for …" | US-INST-30 (INST-R42) |
| `init.py` 1559 | M | `--host` help: "default: detected from the origin remote" | kept: INST-R38 |

`CHANGELOG.md` (8 lines: 9, 14, 15, 16, 18, 19, 45, 46) is history (X): released entries stay as written, and each follow-up adds its own entry.

### `docs/`

58 lines in 8 files, all X or kept: `docs/decision-log.md` 33 and `docs/spec-v0.1.md` 7 (lines 99, 203, 226, 274, 305, 318, 379: the approved spec) are history; the requirement files hold 18 lines (`INST-install.md` 4, `CONF-configuration.md` 4, `GRD-guard.md` 4, `DLV-delivery.md` 3, `HOST-hosts.md` 2, `DEF-definition.md` 1). Fourteen of them are superseded requirements (INST-R08, R25, R31; CONF-R09, R10; GRD-R05, R06, R07; HOST-R02, R03; DLV-R21, R23, R26; DEF-R22) and stay as written. Four are live and kept: INST-R38 (the installer detects the host from `origin`), CONF-R29 (the loader never reads the `origin` remote), CONF-R30 (the default is `origin`), and GRD-R47 (a branch word with an `origin/` prefix is refused). No live requirement names `origin` as the workflow's remote. `docs/product.md` and `docs/architecture/` hold none.

### `tests/` (18 files, 328 lines)

No frozen test reads the text of a playbook, `CONTRIBUTING.md`, a guide page, a comment, or the guard messages the follow-ups change: the tests that name `playbooks/deliver.md` or `CONTRIBUTING.md` use the paths as protected or locked files only, and no assertion matches the guard's texts at `guard.py` lines 584, 1296, 1300, 1336, or 1344 (searched for each phrase).

| File | Lines | What the `origin` lines pin | Changed by |
| --- | --- | --- | --- |
| `test_guard.py` | 146 | the guard's allow and deny lists with `origin`: the workflow's command blocks (lines 98 to 192: `git fetch origin`, `git pull --ff-only origin main`, `git push -u origin <branch>`, `git merge origin/main`), the push-shape denials and force pushes (306 to 496), `remote.origin.push` (210, 346, 351, 997 to 1004), and a bare local `origin` fixture. Line 1002 asserts the text `remote.origin.push or remote.origin.mirror` | US-GRD-20 (line 1002 and the tests tagged to its replaced criteria; the lists stay true for the default remote) |
| `test_guard_configured_remote_fetch.py`, `test_guard_configured_remote_fetch_shapes.py` | 31, 2 | the fetch and pull rules with `origin` and `upstream`; line 151 asserts a denial under another remote does not say `push [-u] origin` | none: done (US-GRD-21) and still true after US-GRD-20 |
| `test_guard_subagent.py` | 2 | force-push shapes in the ask and deny matrix (lines 211, 212) | none |
| `test_deliver.py` | 23 | a bare local `origin` fixture; line 851 asserts `behind origin/main`, line 984 the `on origin` status line, line 1040 `NOTE origin/main does not exist: measuring from the local main branch` | US-DLV-46 (the three texts, with `remote: upstream` cases beside them) |
| `test_backlog_check.py` | 5 | the fixture flag `origin=True`; line 469 asserts `in-progress, but branch … is not on origin` | US-DEF-36 |
| `test_init_host_switch.py` | 3 | lines 39, 174, 178: the `origin` remote decides the `doctor` host warning (the test at line 172 relies on it) | US-INST-30 (its notes name these tests) |
| `test_conf_default_branch_remote.py`, `test_conf_remote_setting.py`, `test_host_configured_remote.py`, `test_hosts.py`, `test_kitchen_lib.py` | 22, 12, 14, 4, 3 | `origin` as the default remote and as the remote a configured `upstream` must ignore (fixtures that contrast the two) | none: kept |
| `test_conf_host_only_from_kitchen_yml.py` | 21 | the loader never reads the `origin` URL for the host | none: kept (CONF-R29) |
| `test_init_host_line.py`, `test_init.py` | 17, 7 | the installer detects the host from `origin` and writes "detected from the origin remote" | none: kept (INST-R38, INST-R11) |
| `test_agnostic.py`, `helpers/kitchen_project.py` | 6, 8 | the bare local `origin` fixture, and `--base=origin/main` | none: kept (fixture) |
| `test_usage_report.py` | 2 | sample commands that the usage report classifies as git | none: unrelated to the workflow's remote |

So the frozen tests that pin `origin` text and that a follow-up must change all belong to stories that already exist (US-GRD-20, US-DLV-46, US-DEF-36, US-INST-30). The follow-ups filed here change no frozen test. The text pins of US-GRD-20, US-DLV-46, and US-DEF-36 stay true for a project with no `remote` key, so those stories can add `remote: upstream` cases next to them rather than remove them; US-INST-30 reworks the test at line 172, as its notes say.

### `backlog/` (67 files, 202 lines, counted before these Findings and the new drafts)

Live tickets (38 files, 115 lines): DEC-CONF-03 2, DEC-CONF-04 9, DEC-INST-01 2, SPK-DLV-02 1, SPK-DLV-03 4, SPK-DLV-04 3, SPK-DLV-05 1, SPK-DLV-06 1, SPK-DLV-07 11 (this ticket's own text), US-CONF-05 2, US-CONF-06 1, US-CONF-18 4, US-CONF-19 3, US-CONF-20 9, US-CONF-21 3, US-DEF-16 1, US-DEF-36 6, US-DLV-01 1, US-DLV-15 1, US-DLV-17 2, US-DLV-20 2, US-DLV-23 1, US-DLV-26 1, US-DLV-33 1, US-DLV-46 6, US-GRD-02 1, US-GRD-03 4, US-GRD-20 5, US-GRD-21 3, US-HOST-01 1, US-HOST-02 2, US-HOST-15 6, US-INST-16 1, US-INST-20 1, US-INST-29 5, US-INST-30 6, US-INST-31 1, and the HOST `epic.md` 1. What they pin:

- The remote design (the contrast between `origin` and the configured remote): DEC-CONF-04, US-CONF-19, US-CONF-20, US-CONF-21 (a draft), US-DEF-36, US-DLV-46, US-GRD-20, US-GRD-21, US-HOST-15, US-INST-30 (56 lines).
- The host detection from the `origin` URL, which stays (INST-R38, CONF-R29): DEC-CONF-03, DEC-INST-01, US-CONF-05 (its criteria are crossed out), US-CONF-18, US-INST-16, US-INST-20, US-INST-29, the HOST `epic.md`, US-HOST-01 (a note), and US-INST-31 (a draft: whether `gh` and `glab` read the configured remote, owned by SPK-INST-01).
- Behavior of the replaced and uncovered criteria, and their notes: US-CONF-06 (a note), US-DEF-16, US-DLV-01, US-DLV-15, US-DLV-17, US-DLV-20, US-DLV-23, US-DLV-26, US-DLV-33, US-GRD-02, US-GRD-03, US-HOST-02 (two notes). Listed one by one in the next section.
- Spike records that describe a throwaway project with a bare local `origin` or a command run against it (history): SPK-DLV-02, SPK-DLV-03, SPK-DLV-04, SPK-DLV-05, SPK-DLV-06.

Delivery records (29 files, 87 lines; history, left as written): `CONF-configuration/delivery/` US-CONF-18 6, US-CONF-19 4, US-CONF-20 10; `DEF-definition/delivery/` TASK-DEF-05 1, TASK-DEF-06 1, TASK-DEF-08 1, US-DEF-35 1; `DLV-delivery/delivery/` TASK-DLV-04 1, TASK-DLV-05 1, US-DLV-38 1, US-DLV-39 1, US-DLV-40 1; `GRD-guard/delivery/` US-GRD-15 1, US-GRD-16 1, US-GRD-17 3, US-GRD-21 12; `HOST-hosts/delivery/` US-HOST-13 1, US-HOST-14 1, US-HOST-15 12; `INST-install/delivery/` US-INST-25 3, US-INST-27 1, US-INST-29 7; `backlog/delivery/` docs-dec-conf-04-name-of-the-git-remote 5, docs-define-conf-18-merge-criteria 1, docs-define-conf-requirements 2, docs-define-host-requirements 2, docs-define-refine-host-tickets 3, docs-refine-remote-stories 2, spk-dlv-02-verify-the-guard-in-a-nested-subagent 1.

### Live criteria of done tickets that name `origin`

Thirty-three live criteria of tickets name `origin`; eight belong to tickets that are not done (US-DEF-36, US-DLV-46, US-GRD-20, and US-INST-30, which are `ready`, and the draft US-CONF-21), which leaves 25 criteria of done tickets. A removed criterion is not counted. Each has one disposition:

**Replaced** by a story that names it in `replaces:` (10):

| Criterion | Replaced by |
| --- | --- |
| US-DEF-16 AC6 | US-DEF-36 |
| US-DLV-15 AC3, US-DLV-17 AC2, US-DLV-17 AC6, US-DLV-20 AC3 | US-DLV-46 |
| US-GRD-02 AC4, US-GRD-03 AC1, US-GRD-03 AC2, US-GRD-03 AC4 | US-GRD-20 |
| US-INST-20 AC1 | US-INST-30 |

**Kept** (11):

| Criterion | Why it is kept |
| --- | --- |
| US-INST-16 AC1, US-INST-29 AC1 | the installer detects the host from `origin` (INST-R38) |
| US-CONF-18 AC2, US-CONF-18 AC4, US-INST-29 AC5 | a statement that `host` is never read from the URL, whatever `origin` is (CONF-R29) |
| US-CONF-20 AC5, US-CONF-20 AC6, US-GRD-21 AC2, US-HOST-15 AC4, US-HOST-15 AC6 | fixtures that contrast `origin` with the configured remote |
| US-CONF-19 AC1 | states the default of `remote`, `origin` (CONF-R30), not a hard-coded remote; this is a reading beyond the three kept reasons the ticket lists, for a person to confirm |

**Uncovered** (4). None has a tagged test (`backlog_check.py --test-debt` lists them all as adopted behavior with no tagged test), and no test cites them. The only ticket that cites them is this spike's own Context, in the `<ID>/AC<n>` form, so the delivery that crosses one out repoints that reference (TASK-DLV-08, which TASK-DLV-09 waits for):

| Criterion | `source_reqs` | Requirement text and CONF-R34 | Follow-up |
| --- | --- | --- | --- |
| US-DLV-01 AC4 ("a branch … pushed to origin") | DLV-R01, DLV-R02, DLV-R04 | DLV-R01 says "an open change request or a pushed branch" and does not name `origin`; CONF-R34 names "the pushed branches" | DEC-DLV-06 |
| US-DLV-23 AC2 ("fetches origin") | DLV-R30, DLV-R31 | neither names `origin` or a fetch; CONF-R34 names "fetching the default branch" | TASK-DLV-09 (proposed `replaces:`) |
| US-DLV-26 AC2 ("fetches and merges `origin/<default>`") | DLV-R34 | "merge the default branch" does not name `origin`; CONF-R34 covers the fetch, and its first sentence the merge | TASK-DLV-09 (proposed `replaces:`) |
| US-DLV-33 AC1 (the diff range `origin/<default>...HEAD`) | DLV-R41, DLV-R42 | DLV-R41 says "diff range" and does not name `origin`; CONF-R34's list does not name the diff range, its first sentence covers it | TASK-DLV-09 (proposed `replaces:`) |

US-DLV-01 AC4 differs from the other three: the behavior already follows the configured remote. A throwaway project with `remote: upstream` (built with the test helpers, 2026-12-21) still offered a ticket whose branch was pushed only to `origin`, and printed `WAIT US-PAY-01: branch `us-pay-01-a` is taken (open change request or pushed branch)` once the branch was pushed to `upstream`, so only the criterion's wording names `origin`, and a replacing story would have no test that fails first. DEC-DLV-06 asks how to close it.

**Requirement changes in `docs/`:** none is needed. No live requirement names `origin` as the workflow's remote (the four that name it are kept above), and CONF-R34's first sentence ("Wherever the workflow names a git remote, it means the configured remote") covers the playbooks' commands and the review's diff range, as US-DLV-46's notes already read it for the gate messages. The one optional change is for a person to decide through `/define change`: CONF-R34's list could name the playbooks' commands and the review's diff range, so that the list matches the sentence. No ticket waits on it, so no decision is filed for it. Because the playbook text and the guard's messages are not in a requirement's own words, TASK-DLV-09 and US-GRD-22 cite CONF-R34 as the source of their criteria, which a person confirms when they are refined.

### Follow-ups filed (all `draft`; nothing is decided here)

| ID | What | Route | Waits for |
| --- | --- | --- | --- |
| TASK-DLV-09 | the playbooks' commands and diff range, `define.md`'s `--refine` sentence, and `CONTRIBUTING.md`'s guard row use `<remote>` (12 lines in `template/`: `deliver.md` 9, `review.md` 1, `define.md` 1, `CONTRIBUTING.md` 1); proposed `replaces:` US-DLV-23 AC2, US-DLV-26 AC2, US-DLV-33 AC1 | `template/` plus `init.py update` for the root copies | US-GRD-20, TASK-DLV-08 |
| US-GRD-22 | the guard's force-push ask, the `glab mr create --push` and `--fill` denials, the `gh repo sync` denial, and the host-API-merge denial name the configured remote; the guard's stale comments and docstrings (lines 28, 30, 128, 308, 1291); the push rule in `guide/agents.md` line 22 | `template/claude/hooks/guard.py` plus `init.py update` for `.claude/hooks/guard.py`; `guide/` in place | US-GRD-20 |
| TASK-CONF-04 | three texts that call the setting unread or partly read: `kitchen_lib.py` line 235, `hosts.py` line 122, `guide/configuration.md` line 42 | `template/scripts/` plus `init.py update`; `guide/` in place | US-DLV-46, US-DEF-36, US-GRD-20, US-INST-30 |
| DEC-DLV-06 | how to close US-DLV-01 AC4, whose behavior already follows the configured remote: (a) a replacement carried by TASK-DLV-09, (b) a story that also changes `next`'s WAIT line so a test can fail first, (c) a wording edit in place, (d) leave it | none until decided | none |

Already owned and unchanged: US-DLV-46 (all of `deliver.py`, `status`, `guide/hosts.md` line 42), US-GRD-20 (the guard's push rules, its help line, and the `remote.<remote>.push` setting), US-DEF-36 (`backlog_check.py --refine`), US-INST-30 (`doctor`'s warning, `init.py` line 1452), US-HOST-15 and US-CONF-20 (done). The gaps in what those stories' notes list are the ones the follow-ups above close: `CONTRIBUTING.md` line 40, `guide/agents.md` line 22, `define.md` line 208, and the guard's other messages.

Epic `## Open` lines: EP-DLV drops SPK-DLV-07 and adds DEC-DLV-06; EP-GRD and EP-CONF each get a story or task, which their `## Open` lines (DEC and SPK IDs only) do not list, so they stay as they were. Besides the drafts, this ticket's record, and the `## Open` line, the delivery adds the decision-log entry that `playbooks/deliver.md` step 10 requires, and sets this ticket `done`.

### What this search does not cover

- Identifiers with an underscore (`origin_branches`, `origin_tracking`, `ON_ORIGIN`) and file names such as `origin.git`: US-DEF-36 renames `origin_branches`; the others hold no workflow text.
- A remote spelled in another way, for example the `refs/remotes/` prefix without the name, or `FETCH_HEAD`: none was found in the scripts or the guard.
- Text outside the listed paths, such as a project's own `kitchen.yml`.

