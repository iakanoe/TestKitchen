---
id: SPK-DLV-03
type: spike
title: Trailing newline in the gate merge head option
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out whether `deliver.py gate merge <n> --head=<sha>` accepts a head sha followed by a newline, what the gate does with it, and whether the pattern should match the whole value as HOST-R27 now requires of the merge command's sha check.

## Context

- Found while delivering US-HOST-14 (candidate, not verified by a run): `template/scripts/deliver.py` defines `FULL_SHA = re.compile(r"^[0-9a-f]{40}$")` and `main` dispatches `gate merge <n> --head=<sha>` only when `FULL_SHA.match(...)` succeeds. In Python `$` also matches just before a final newline, so a sha followed by `"\n"` passes this check; the same pattern in `hosts.py` was the cause of US-HOST-14.
- US-HOST-14 changed only `hosts.py`'s `SHA` (HOST-R27 names the merge command's sha check). The final review of that ticket expects `gate merge` to fail closed anyway, because the gate compares the head with the host's head sha, which a newline would not equal; not read or tried.
- The guard runs `deliver.py gate merge` before every merge, with the sha taken from the merge command, which `merge_argv` now refuses when it ends in a newline.

## Done when

- Findings say what `gate merge 7 --head=<sha>\n` prints and returns, with a fake host, and what `merge-command 7 --head=<sha>\n` prints (it reaches `merge_argv`, which now raises).
- If the gate accepts or mishandles it, a DEC (draft) on whether to match the whole value is filed, with its options only from what `docs/` records.

## Findings

