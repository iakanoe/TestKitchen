---
id: SPK-HOST-02
type: spike
title: Find the glab calls that list merge requests with their notes
epic: EP-HOST
source_reqs: [HOST-R31]
blocked_by: []
owner: TBD
assignee_type: human
status: draft
---

## Goal

Find which `glab` calls list a project's open merge requests with their notes, so that the GitLab adapter can list them as the GitHub adapter does (HOST-R31). The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"). HOST-R31 has the GitLab adapter raise NotSupported until this spike shows the calls, so `deliver.py status` prints a NOTE on GitLab instead of the parked list.
- `glab` is not installed here, so no GitLab command was checked. Not verified: whether `glab mr list --output json` carries notes at all, how notes are paged and in which order they come, whether system notes appear among them, whether the merge request's `iid` and not its `id` is the number a person uses, and whether a multi-line message with a leading `PARKED:` survives unchanged (US-DLV-51 matches on the very start of the text).
- What `glab` prints for an empty list is SPK-HOST-01's finding, not repeated here.
- The run follows SPK-HOST-01's set-up (its throwaway project). The GitLab account, the project and the token are steps for a person.

## Done when

- The candidate calls are run against the throwaway project: `glab mr list --output json` (draft merge requests included), `glab mr view <iid> --output json`, `glab api projects/:fullpath/merge_requests/<iid>/notes` (paged), `glab mr note <n> --message <text>`, and any other the run turns up. Findings say which were tried and why the chosen calls won, with the `glab` and GitLab versions. Before anything is recorded, anything that identifies the account or project is removed, as SPK-HOST-01 says.
- Notes paging is shown on a merge request with more notes than one page holds (a smaller page size on raw `glab`, as SPK-HOST-01 does), or Findings say "not produced" and why.
- Findings answer each point under "Not verified" above.
- Findings propose the calls and the result shape for the GitLab adapter. A draft story builds the adapter and lists US-HOST-16's GitLab criterion and US-DLV-51/AC5 under `replaces:` where they change, and a proposed host requirement replaces the GitLab sentence of HOST-R31, for a person to approve (a change under `docs/` needs one).

## Findings
