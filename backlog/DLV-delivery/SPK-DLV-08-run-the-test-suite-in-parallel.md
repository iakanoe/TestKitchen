---
id: SPK-DLV-08
type: spike
title: Run the test suite in parallel
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out whether this repository's test suite passes when run in parallel (`pytest-xdist`, `-n`), and how much wall time that saves, so a follow-up task can shorten the checks (`Check` and `CI` take 5 to 8 minutes per pull request).

## Context

- Measured 2026-12-23 on one local machine: 622 tests in 185 seconds, run serially with `pytest tests --durations=15`. The slowest test takes 16 seconds and the 15 slowest add up to about 85 seconds, mostly guard tests that run the guard as a subprocess; the other tests take well under a second each, so no few tests dominate.
- CI today: `.github/workflows/check.yml` runs `deliver.py check` (backlog check, self-tests, the full suite through pytest) in one job, and `.github/workflows/ci.yml` runs unittest on Python 3.9 and 3.14, so a pull request runs the suite three times side by side; `Check` also runs again when a description is edited or a draft is made ready.
- The tests build throwaway git repositories and put fake `gh` and `glab` on `PATH`, with no network (`AGENTS.md`). Not verified: that none shares a fixed path, port, or environment variable.
- `kitchen.yml`'s `test_command` is `python3 -m pytest {files} -q --junitxml={report}`; `deliver.py gate red` runs it on a ticket's test files. `kitchen.yml` and the toolchain step of `check.yml` ask a person before an agent edits them, and `check.yml` is a framework file changed through `init.py update`.
- Not known: how many cores a GitHub-hosted runner gives this repository.

## Done when

- **Setup.** A throwaway virtual environment outside the repository with pytest and pytest-xdist; the repository is not changed.
- **Runs.** The suite serial (the baseline), `-n 2`, `-n 4`, and `-n auto`, on the same machine, each with its passed and failed counts and its wall time.
- **Failures.** For each test that fails in parallel and passes serially, Findings name the test and the shared resource it collides on.
- **JUnit XML.** One report comes out of a parallel run, and `deliver.py gate red` on an existing ticket's tests gives the same result with and without `-n`.
- **Follow-ups.** A draft task to adopt it when the suite passes, naming the files it would change (`kitchen.yml`, the toolchain step of `check.yml`) and the options of dropping the duplicate Python job and skipping the full suite on description edits, none decided; a draft ticket for each colliding test.

## Findings

(empty until the spike runs)
