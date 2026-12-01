---
id: SPK-HOST-01
type: spike
title: Verify the GitLab adapter on a real GitLab project
epic: EP-HOST
source_reqs: [HOST-R05, HOST-R10, HOST-R11, HOST-R12, HOST-R13, HOST-R16, HOST-R21, HOST-R22]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: draft
---

## Goal

Find out whether the GitLab adapter and the GitLab CI template work end to end against a real `glab` and a real GitLab project: listing open merge requests, reading a merge request with its head pipeline jobs, the merge command, and the `check` job in merge request and branch pipelines. The spike ends when "Done when" is met.

## Context

- The glab commands and flags were checked against the official glab and GitLab documentation (cited in `template/scripts/hosts.py`), but they were never run: glab was not installed on the build machine (decision log, "Script choices made while building v0.1").
- The tests use a fake `glab` that answers from recorded JSON written from the documentation, so they prove the parsing, not the real output shape.
- Points only a real run settles: whether `glab mr list --output json --per-page --page` pages as assumed, and what it prints when the list is empty; whether `glab mr view --output json` includes `head_pipeline` with `id` and `sha`, `detailed_merge_status`, and `draft`, and which state and draft values appear (HOST-R10, HOST-R11); whether `glab api --paginate projects/:fullpath/pipelines/<id>/jobs` resolves the placeholder and prints pages the parser reads, how retried jobs and `allow_failure` show (HOST-R12), and what a head pipeline on another commit looks like (HOST-R13); whether `glab mr merge --sha --auto-merge=false --yes` merges at once and refuses a moved head; and whether the CI template's workflow rules, draft detection, record checks, and `gate pr --from-record` behave as written (HOST-R21, HOST-R22).
- Set-up the run needs, so it can be repeated: a throwaway GitLab project with merge request pipelines enabled and the installed CI file; for the CI template, a draft merge request, a ready one, a branch with no merge request, and a delivery record committed on the branch. The GitLab account, the project, and the token are steps for a person.
- Open points other tickets hand to this spike: what `glab` prints for an empty list (US-HOST-13's open question), and whether `glab` ever prints JSON of the wrong shape on exit 0 (DEC-HOST-03). DEC-HOST-01 keeps HOST-R05 marked as observed in code until this spike runs.

## Done when

- Each command in "Points only a real run settles" has been run against the throwaway project, and its real output or behavior is recorded under Findings, with the glab and GitLab versions used. The paging stop (HOST-R05's fewer than 100 entries or 50 pages) is shown with a smaller `--per-page`: Findings record the page size used and that the real limit was not reached.
- Findings answer the two open points above: what an empty list prints, and whether `glab` ever prints JSON of the wrong shape on exit 0.
- Before anything is recorded, tokens, project URLs, and user names are removed from the output.
- Every difference from what the adapter or the CI template assumes is filed as a follow-up ticket, or the findings say there is none.
- Any `(observed in code)` marker on HOST-R05, HOST-R10, HOST-R11, HOST-R12, HOST-R13, HOST-R16, HOST-R21, or HOST-R22 is proposed as confirmed or corrected, for a person to approve (a change under `docs/` needs one); and SPK-HOST-01 comes off the epic's `## Open` line when the spike is done.

## Findings
