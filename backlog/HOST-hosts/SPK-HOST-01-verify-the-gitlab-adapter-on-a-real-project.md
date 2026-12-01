---
id: SPK-HOST-01
type: spike
title: Verify the GitLab adapter on a real GitLab project
epic: EP-HOST
source_reqs: [HOST-R05, HOST-R10, HOST-R11, HOST-R12, HOST-R13, HOST-R16, HOST-R21, HOST-R22]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-01
---

## Goal

Find out whether the GitLab adapter and the GitLab CI template work end to end against a real `glab` and a real GitLab project: listing open merge requests, reading a merge request with its head pipeline jobs, the merge command, and the `check` job in merge request and branch pipelines. The spike ends when "Done when" is met.

## Context

- The glab commands and flags were checked against the official glab and GitLab documentation (cited in `template/scripts/hosts.py`), but they were never run: glab was not installed on the build machine (decision log, "Script choices made while building v0.1").
- The tests use a fake `glab` that answers from recorded JSON written from the documentation, so they prove the parsing, not the real output shape.
- Points only a real run settles: whether `glab mr list --output json --per-page --page` pages as assumed, and what it prints when the list is empty; whether `glab mr view --output json` includes `head_pipeline` with `id` and `sha`, `detailed_merge_status`, and `draft`, and which state and draft values appear (HOST-R10, HOST-R11); whether `glab api --paginate projects/:fullpath/pipelines/<id>/jobs` resolves the placeholder and prints pages the parser reads, how retried jobs and `allow_failure` show (HOST-R12), and what a head pipeline on another commit looks like (HOST-R13); whether `glab mr merge --sha --auto-merge=false --yes` merges at once and refuses a moved head (HOST-R16); and whether the CI template's workflow rules, draft detection, record checks, and `gate pr --from-record` behave as written (HOST-R21, HOST-R22).
- Set-up the run needs, so it can be repeated: a throwaway GitLab project with merge request pipelines enabled and the installed CI file, holding `kitchen.yml`, `scripts/`, and a ticket with a plan, a freeze commit, a reviewed commit, and a final review, so that `gate pr --from-record` can pass. The GitLab account, the project, and the token are steps for a person.
- Open points other tickets hand to this spike: what `glab` prints for an empty list (US-HOST-13's open question), and whether `glab` ever prints JSON of the wrong shape on exit 0 (DEC-HOST-03). DEC-HOST-01 keeps HOST-R05 marked as observed in code until this spike runs.
- "Never prints a wrong shape" cannot be shown for all inputs, so the answer is limited to the cases tried (see "Done when").
- HOST-R24 (the settings guide) is not covered on purpose, and DEC-HOST-03's `gh` half stays unverified, since this spike covers `glab` only.
- Decided 2026-12-01 by Ianick Noejovich: one spike keeps both halves (the `glab` commands and the CI template), since one GitLab project serves both.

## Done when

- Each command in "Points only a real run settles" has been run against the throwaway project, and its real output or behavior is recorded under Findings, with the glab and GitLab versions used, whether the project is on gitlab.com or self-managed, and where the GitLab version was read (the Help page or `/api/v4/version`). The paging stop (HOST-R05's fewer than 100 entries or 50 pages) is shown with a smaller `--per-page` on raw `glab`: Findings record the page size used and that the real limit was not reached.
- The set-up produces these states, or Findings report each as "not produced" with why: a merge request with no head pipeline; a head pipeline on a different commit (a push after the pipeline started, or merged results pipelines on for one run); a retried job, a failed `allow_failure` job, a manual job, and a canceled or skipped job; a closed and a merged merge request, and a `locked` one if it can be reached; a mergeable one and one with `detailed_merge_status` `checking` or non-mergeable; the project's "Merge commit" method; a merge attempt while the head pipeline is still running, which is what shows that `--auto-merge=false` prevents queueing (HOST-R16); a moved head (a push after the sha was read) on a second merge request, since a merge consumes the first; and an empty list.
- The adapter runs on the real output (`deliver.py status`, `next`, and `gate merge` through `hosts.py`), and Findings record what it did, and whether `sha`, `diff_refs.head_sha`, `draft`, `work_in_progress`, `detailed_merge_status`, and `merge_status` are present in the real output. Its `PER_PAGE` of 100 and its 50-page cap are not shown on a throwaway project.
- Findings list the cases tried for the wrong-shape question: the happy paths and a nonexistent merge request number, a project without access, a merge request with no pipeline, and `glab api` on a missing pipeline id, each with what it printed. The answer to whether `glab` ever prints JSON of the wrong shape on exit 0 is limited to those cases, and Findings answer what an empty list prints.
- For the CI template, both a passing and a failing `gate pr --from-record` are seen; each of the three draft title prefixes (`Draft:`, `[Draft]`, `(Draft)`) is tried, and Findings show the job log's value of `CI_MERGE_REQUEST_DRAFT` and which branch of the script ran (if the variable cannot be separated from the title prefixes, Findings say "not producible" and why); a record that fails `backlog_check.py --pr-body` is seen; Findings report what `CI_MERGE_REQUEST_SOURCE_BRANCH_SHA` and `CI_MERGE_REQUEST_DIFF_BASE_SHA` hold; a push to a branch before and after its merge request is opened is tried with the pipelines counted; and Findings say whether marking a draft ready starts a pipeline.
- Before anything is recorded, anything that identifies the account or project is removed from the output: tokens, project URLs, user names, emails, avatar URLs, numeric user and project ids, runner details, and (for a self-managed instance) the instance hostname. Pipeline, job, and merge request numbers and commit shas are kept, since HOST-R12 and HOST-R13 show up only in them.
- Every difference from what the adapter or the CI template assumes is filed as a follow-up ticket, or the findings say there is none. The answers to the two open points are carried to DEC-HOST-03 and US-HOST-13 by a follow-up ticket, since a person decides there.
- Any `(observed in code)` marker on HOST-R05, HOST-R10, HOST-R11, HOST-R12, HOST-R13, HOST-R16, HOST-R21, or HOST-R22 is proposed as confirmed or corrected, for a person to approve (a change under `docs/` needs one); and SPK-HOST-01 comes off the epic's `## Open` line when the spike is done.

## Findings
