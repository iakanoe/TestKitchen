---
id: SPK-DLV-03
type: spike
title: Trailing newline in the gate merge head option
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: either
status: done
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

Run on 2026-12-01 by the delivering agent, on the checkout `c59921784a9a` (the spike's branch; the scripts are `main` at `6622791`). A script outside the repository built the fixture of `MergeGateTest` in `tests/test_deliver.py` (its `setUp`, then `github()`: a fake `gh` whose head sha is `<sha>` without a newline; the checkout is at that sha and clean, and `origin` can be fetched) and ran `scripts/deliver.py` with each `--head` value passed as one argument of an argument list. Standard output and standard error were captured separately; no repository file or test was edited.

- **`gate merge 7 --head=<sha>` (control, no newline):** exit 0. Standard output: `pull request 7 head 75320a9f`, `PASS pr: US-PAY-99`, `PASS merge 7`; standard error empty.
- **`gate merge 7 --head=<sha>` followed by a real newline:** exit 1, standard error empty. Standard output:
  ```
  pull request 7 head 75320a9f
  PASS pr: US-PAY-99
  FAIL the merge pins 75320a9f, but the pull request's head is 75320a9f: wait for the checks on the new head, then merge with its sha
  ```
  The value passed `FULL_SHA` (so `$` accepting a final newline was confirmed), reached `gate_merge`, and was compared with the host's head sha, which it does not equal.
- **Which steps ran:** all of them. The gate read the change request (one `gh pr view 7` call), compared the pinned head with the host's (the one failure reported), fetched `origin/main`, checked that the checkout is the clean head, checked the head descends from `origin/main`, ran the backlog and description checks, and ran `gate pr`, which printed `PASS pr: US-PAY-99`. Only the head comparison reported a failure.
- **`merge-command 7 --head=<sha>` followed by a newline:** exit 1, standard output `FAIL head sha must be the full 40-character commit sha, got '<sha>\n'` (the value is quoted, so the newline shows as `\n`), no host call. It is refused by `merge_argv`, as US-HOST-14 made it. The control (no newline) prints `gh pr merge 7 --merge --match-head-commit <sha>`.
- **Only the gate takes the looser check:** `FULL_SHA` is used in one place in `template/scripts/deliver.py` (the dispatch of `gate merge`); `merge-command` takes any non-empty `--head` and relies on `merge_argv`.
- **For contrast (outside this spike's scope):** a sha followed by `\r\n` does not pass `FULL_SHA`, and `gate merge` prints its usage text on standard error and exits 2, with no host call.
- **Result: case (d).** The gate refuses, so a merge cannot happen with a newline sha, but the message does not say why: it prints the pinned and the host's head as the same 8 characters (`75320a9f`), and no output makes the newline visible. A draft DEC is filed: DEC-DLV-05. In practice the guard runs the gate with the sha taken from the merge command, which `merge_argv` refuses first (from the US-HOST-14 delivery; the guard was not read or run for this ticket).

