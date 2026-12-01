---
id: DEC-DLV-05
type: decision
title: Gate merge head sha with a trailing newline
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

`deliver.py gate merge <n> --head=<sha>` accepts a head sha followed by a newline (its `FULL_SHA` check uses `$`) and then refuses it with a message that shows two identical-looking shas. Should the gate match the whole value, as HOST-R27 requires of the merge command's sha check, or say why it refuses, or stay as it is?

## Context

- Found by SPK-DLV-03 (run on 2026-12-01, case (d) of its Done when): `gate merge 7 --head=<sha>` followed by a newline exits 1 with `FAIL the merge pins 75320a9f, but the pull request's head is 75320a9f: wait for the checks on the new head, then merge with its sha`. The two prefixes are the same, and no output makes the newline visible. A sha followed by `\r\n` does not pass `FULL_SHA`, and the gate prints its usage text and exits 2.
- The refusal is safe: the head comparison fails, so a merge cannot happen with that value. The only effect is a confusing message.
- `merge-command 7 --head=<sha>` followed by a newline is refused by `merge_argv` with `FAIL head sha must be the full 40-character commit sha, got '<sha>\n'` (HOST-R27, US-HOST-14).
- DEC-HOST-02 (done) decided that the merge command's sha check matches the whole value. `FULL_SHA` in `template/scripts/deliver.py` is used only to dispatch `gate merge`.

## Options

None recorded. Proposals:

- (a) Make `FULL_SHA` match the whole value (`\Z` instead of `$`), as `hosts.py`'s `SHA` does.
  - For: one rule for both checks (HOST-R27); a newline sha never reaches the comparison.
  - Against: the refusal becomes the script's usage text on standard error with exit 2, which also does not say why; a new story for one pattern.
- (b) Keep the pattern, and make the refusal say why: print the pinned and the host's head in full, or quoted, when they differ.
  - For: any odd value (not only a newline) shows in the message.
  - Against: the pattern stays looser than HOST-R27's whole-value rule; a new story.
- (c) Leave the gate as it is.
  - For: it already fails closed and the guard reaches `merge_argv` first; nothing to build.
  - Against: a person reading the message sees two identical shas and cannot tell why the merge is refused.

## Recommendation

Proposal: (b). The only problem found is what a reader sees, and (b) fixes it for every odd value; (a) alone would swap one unhelpful message (the usage text) for another. A person decides.

## Decides

A change to `deliver.py` would be a new story in this epic; nothing on (c).

## Outcome

- Date: 2026-12-01.
- Answer: (c) Leave the gate as it is. It already fails closed, the guard reaches the merge command's check first, and the confusing message shows only when a person types the command by hand with an extra newline after the sha. No story is written, and no requirement changes.
- Decided by: Ianick Noejovich.
- Recorded in: decision log, "DEC-DLV-05 leaves the gate merge sha check as it is"; SPK-DLV-03 (Findings).
