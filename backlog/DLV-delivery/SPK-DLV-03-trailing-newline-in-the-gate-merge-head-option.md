---
id: SPK-DLV-03
type: spike
title: Trailing newline in the gate merge head option
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: in-progress
refined: 2026-12-01
---

## Goal

Find out whether `deliver.py gate merge <n> --head=<sha>` accepts a head sha followed by a newline (a trailing newline only), what the gate does with it, and whether the pattern should match the whole value as HOST-R27 now requires of the merge command's sha check. The guard is out of scope. The spike ends when "Done when" is met.

## Context

- Found while delivering US-HOST-14 (candidate, not verified by a run): `template/scripts/deliver.py` defines `FULL_SHA = re.compile(r"^[0-9a-f]{40}$")` and `main` dispatches `gate merge <n> --head=<sha>` only when `FULL_SHA.match(...)` succeeds. In Python `$` also matches just before a final newline, so a sha followed by `"\n"` passes this check; the same pattern in `hosts.py` was the cause of US-HOST-14.
- US-HOST-14 changed only `hosts.py`'s `SHA` (HOST-R27 names the merge command's sha check). The final review of that ticket expects `gate merge` to fail closed anyway, because the gate compares the head with the host's head sha, which a newline would not equal; not read or tried.
- The guard runs `deliver.py gate merge` before every merge, with the sha taken from the merge command, which `merge_argv` now refuses when it ends in a newline (from the US-HOST-14 delivery; the guard was not re-read or run for this ticket).
- Candidate, read in `template/scripts/deliver.py` and not run: the gate's refusal prints only the first 8 characters of each sha, so a sha with a trailing newline and the same sha without one would print identically, and the message would not say why the merge was refused.

## Done when

- Findings say what `gate merge 7 --head=<sha>` followed by a real newline character prints and returns (its exit code). The run uses the fake host of the `gate merge` tests in `tests/test_deliver.py`, from a script outside the repository (the spike edits no test), with the newline inside the argument itself (an argument list, not the two characters backslash and n). Findings record the commit of the checkout and that standard output and standard error were both captured. The fake host's head sha is `<sha>` without the newline, the checkout is at that sha and clean, and `origin` can be fetched, so the newline is the only odd thing.
- Findings say which steps of the gate ran and which reported a failure: the gate also reads the change request, checks that the head descends from `origin`'s, checks the backlog and the description, and runs `gate pr`.
- Findings say what `merge-command 7 --head=<sha>` followed by a newline prints, and that only the gate uses the looser `FULL_SHA` check (`merge-command` takes any non-empty `--head` and relies on `merge_argv`).
- Findings put the result in one of four cases. (a) Lets it through: exit 0. (b) Crashes: a traceback. (c) Refuses and says why: a non-zero exit, and the output makes the extra character visible (it names the trailing newline, or quotes or escapes the value; a full value printed unquoted does not count). (d) Refuses without saying why: a non-zero exit, and the output does not make the difference visible (for example two identical 8-character prefixes). In cases (a), (b), and (d) a draft DEC on whether the gate matches the whole value is filed, with its options only from what `docs/` records. In case (c) Findings say that `FULL_SHA` is looser than HOST-R27's whole-value rule and that the refusal makes it harmless, so no change is proposed and no DEC is filed; a person may still file one.

## Findings

