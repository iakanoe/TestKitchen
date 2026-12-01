# Delivery record: US-HOST-14

- Branch: `us-host-14-refuse-a-merge-sha-with-a-trailing-newline`
- Ticket: US-HOST-14
- Change request: #45

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-HOST-14 Refuse a merge sha with a trailing newline (requirements HOST-R27). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-HOST-14/AC1 | Through `get_host(cfg("github"), root).merge_argv(7, sha)` and the same for `"gitlab"`, with the fake `gh` and `glab` first on PATH: a 40-lowercase-hex sha followed by `"\n"` raises `ValueError`, and the fake CLI log is empty (no host CLI ran). The same refusal for the other shapes the pattern must not let through: the sha followed by `"\n\n"`, `" \n"`, `"\r\n"`, and `"\r"`, a newline before it, an embedded newline, 39 and 41 characters, uppercase, and an empty string (these already raise today; they stay in the same test so a fix cannot loosen them). Not changed: the exact 40-character sha still builds `["gh", "pr", "merge", "7", "--merge", "--match-head-commit", sha]` and `["glab", "mr", "merge", "7", "--sha", sha, "--auto-merge=false", "--yes"]` (US-HOST-07/AC1, AC2) |

The test is named `test_us_host_14_ac1_…`, so it carries the criterion's tag. No other test is added: the change request number is not part of this ticket (`_merge_args` strips it, so `"7\n"` is accepted, as HOST-R14 says, and stays so), and the manual host's `None` is already tested in `tests/test_hosts.py`.

Design: in `template/scripts/hosts.py`, `SHA` ends in `\Z` instead of `$`. In Python `$` also matches just before a final newline, so `SHA.match("a"*40 + "\n")` succeeded and `_merge_args` accepted the value; `\Z` matches only at the very end of the string. `_merge_args` is the one function behind both hosts' `merge_argv`, so the single pattern change covers GitHub and GitLab. A comment says why `\Z` and not `$`. The same `^…$` pattern in `deliver.py` (`FULL_SHA`, the `gate merge --head` option) is outside this ticket's criteria and requirement: filed at capture as SPK-DLV-03. The guard's merge check calls `merge_argv`, so a merge command whose sha word ends in a newline is also refused by it, with no change to the guard (a consequence, not tested here: no criterion asks for it).

Files: add `tests/test_host_merge_sha_newline.py`; change `template/scripts/hosts.py` (the pattern and its comment); reinstall `scripts/hosts.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a fix and a migration note); `docs/decision-log.md` (the step-10 entry). No data changes, no new interfaces, no new texts (the existing ValueError message is used).

Constrained by: no accepted ADR. DEC-HOST-02 (done, the fix decided 2026-11-25), US-HOST-07 (done; its AC1, AC2 and AC4 stay true: this story makes the code meet AC4 for a trailing newline).

## Gaps found

- `deliver.py` checks the `gate merge --head` option with the same `^[0-9a-f]{40}$` pattern (`FULL_SHA`), which also accepts a trailing newline; not in HOST-R27 or this ticket's criterion. SPK-DLV-03 (draft) holds it.

## Decisions

- The pattern form (`\Z`, one change for both hosts), leaving the change request number and the guard untouched. Log: How US-HOST-14 was delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (before the claim): CRITICAL 1, WARNING 2, SUGGESTION 2.
- CRITICAL, scope creep: a planned test said a change request number with a trailing newline raises `ValueError`, but `_merge_args` strips the number, so `"7\n"` is accepted (as HOST-R14 says); the test would have forced a change to number validation. Done: the test is dropped and the plan says the number is untouched.
- WARNING, the plan's Design said the `deliver.py` pattern gap would be filed while "Gaps found" said None. Done: listed, and filed as SPK-DLV-03.
- WARNING, two "not criteria" tests carried no tag (the manual host is already tested in `tests/test_hosts.py`). Done: both dropped.
- SUGGESTION, the guard sentence was untested. Done: marked as a consequence, not tested here.
- SUGGESTION, the tag in the test names. Done: stated in the plan.

Tests review (before the freeze): CRITICAL 0, WARNING 0, SUGGESTION 2.
- SUGGESTION, the empty fake-CLI log can never fail today (`merge_argv` runs nothing). Done: the docstring says it is a guard against a future change.
- SUGGESTION, the exact-sha test passes before the fix. Kept as a regression guard for US-HOST-07/AC1 and AC2.

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 0, SUGGESTION 1.
- SUGGESTION, `deliver.py`'s `FULL_SHA` (the `gate merge --head` option) has the same looseness. Filed as SPK-DLV-03.

Reviewed commit: b2663da190c30e1a553982e07a31439dc7693f7d
CRITICAL: 0, WARNING: 0, SUGGESTION: 1

## Checks

- `python3 scripts/deliver.py gate red US-HOST-14` before implementing: `PASS red: every live criterion of US-HOST-14 has a failing tagged test` (the refusal test failed on the sha followed by a newline, for GitHub and GitLab; the exact-sha test passed).
- `python3 scripts/deliver.py check`: `PASS check`, 409 passed in 105 s.
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, with the installed `scripts/hosts.py`: an exact 40-character sha built `gh pr merge 7 --merge --match-head-commit <sha>` and `glab mr merge 7 --sha <sha> --auto-merge=false --yes`; the same sha followed by a newline raised `ValueError` ("head sha must be the full 40-character commit sha") on both hosts.
