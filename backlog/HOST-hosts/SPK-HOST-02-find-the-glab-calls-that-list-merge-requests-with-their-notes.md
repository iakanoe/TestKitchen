---
id: SPK-HOST-02
type: spike
title: Find the glab calls that list merge requests with their notes
epic: EP-HOST
source_reqs: [HOST-R32]
blocked_by: [SPK-HOST-01]
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-27
---

## Goal

Find which `glab` calls list a project's open merge requests with their notes, so that the GitLab adapter can list them as the GitHub adapter does (HOST-R32). The spike ends when "Done when" is met.

## Context

- Defined 2026-12-27 (decision log, "The hands-free drafts are reviewed again"; reviewed again in "The hands-free drafts are reviewed a third time"). HOST-R32 has the GitLab adapter raise NotSupported until this spike shows the calls, so `deliver.py status` prints a NOTE on GitLab instead of the parked list.
- `glab` is not installed here, so no GitLab command was checked. Not verified: whether `glab mr list --output json` carries notes at all, how notes are paged and in which order they come, whether system notes appear among them, whether the merge request's `iid` and not its `id` is the number a person uses, and whether a multi-line message with a leading `PARKED:` survives unchanged (US-DLV-51 matches on the very start of the text).
- What `glab` prints for an empty list is SPK-HOST-01's finding, not repeated here.
- The run follows SPK-HOST-01's set-up (its throwaway project). The GitLab account, the project and the token are steps for a person.

## Done when

- The candidate calls are run against the throwaway project: `glab mr list --output json` (draft merge requests included), `glab mr view <iid> --output json`, `glab api projects/:fullpath/merge_requests/<iid>/notes` (paged), `glab mr note <n> --message <text>`, and any other the run turns up. Findings say which were tried and why the chosen calls won, with the `glab` and GitLab versions (gitlab.com or self-managed, and where the GitLab version was read), as SPK-HOST-01 does. Before anything is recorded, anything that identifies the account or project is removed, as SPK-HOST-01 says.
- Notes paging is shown on a merge request with more notes than one page holds (a smaller page size on raw `glab`, as SPK-HOST-01 does), or Findings say "not produced" and why.
- Findings answer each point under "Not verified" above. They also state which note types the adapter keeps (the `system` flag and the note type shown on the run, and whether diff notes and thread replies come back), the timestamp field, the default sort direction and whether ties occur, `iid` and `id` for one merge request and which one `glab mr view` and `glab mr note` accept, whether a note body's whitespace is trimmed (bytes compared), and the calls per listing (and whether one call returns notes for many merge requests).
- A message whose first line is `PARKED: <reason>` and which has further lines, a blank line and trailing whitespace is posted with the chosen call (Findings record the exact invocation, quoting included) and read back through the chosen listing call; the bytes are compared with the bytes sent.
- With one open merge request (draft and ready), one closed and one merged, Findings state which the chosen listing call returns, and the field that holds the head branch, used as `branch`.
- Every difference from the park command in the playbook's "Host commands", from DLV-R93 or from TASK-DLV-17 is filed as a follow-up, or Findings say there is none.
- Findings propose the calls and a result shape that maps onto `OpenChangeRequest(number, branch, comments)` (US-HOST-16). A draft story builds the adapter. US-HOST-16 and US-DLV-51 are drafts, so their GitLab criteria are edited in place with the person, and the story lists them under `replaces:` only once they are done. A proposed host requirement replaces the GitLab sentence of HOST-R32, for a person to approve (a change under `docs/` needs one). The story cites SPK-HOST-01's finding on the empty list. If no workable call is found, Findings say so, the NotSupported stays, and Findings record why.

## Findings
