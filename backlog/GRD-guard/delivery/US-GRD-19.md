# Delivery record: US-GRD-19

- Branch: `us-grd-19-deny-organization-and-group-branch-rule-writes`
- Ticket: US-GRD-19
- Change request: #63

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-19 Deny organization and group branch-rule writes (requirements GRD-R37). Status: `done`.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-19/AC1 | New `tests/test_guard_org_rules.py`, through the hook as a subprocess (`run_hook`, as `tests/test_guard_protection_api.py`). Denied: every write form of `GH_WRITES` (method PUT, DELETE, PATCH, POST, fields, form, `--input`, the method after the address) on `orgs/o/rulesets`, `orgs/o/rulesets/42`, `orgs/{org}/rulesets`; the shell shapes (quoted, after `cd &&`, `;`, `\|\|`, a pipeline, a variable assignment, `bash -c`) on two addresses. The denial reason is asserted to cite GRD-R37 in one GitHub and one GitLab case. Limit: a path that only starts like it stays out (`orgs/o/rulesetsx`, `orgs/o/rules`) and keeps asking. |
| US-GRD-19/AC2 | Same file. Denied: every write form of `GLAB_WRITES` on `groups/:id/protected_branches`, `groups/:id/protected_branches/main`, `groups/12/protected_branches`; the shell shapes on two addresses. Limit: `groups/12/protected_branchesx` and `groups/:id/members` keep asking. |
| US-GRD-19/AC3 | Same file. Every command of AC1 and AC2 and of the AC4 spellings run with `sandbox=True` is still `deny`; contrast: an ordinary host write is allowed in sandbox mode. |
| US-GRD-19/AC4 | Same file. Spellings of both addresses, each with a few write forms: leading `/`; full URL on `api.github.com`, `gitlab.com/api/v4`, and a self-hosted `https://host/api/v4`; GitHub Enterprise `/api/v3`; query string; trailing `/`; URL-encoded segment (`orgs%2Fo%2Frulesets`, `groups/12/protected_branches/feature%2Fx`); GitLab numeric id, `:id`, and URL-encoded group path (`groups/a%2Fb/protected_branches`); case and dot segments, carried over from US-GRD-15/AC6's matching. |
| US-GRD-19/AC5 | Same file. `allow` asserted outright (not `!= deny`) for a GET of each address in every spelling of AC4 and with `-X GET`; no sandbox. This passes before the change (a read is allowed today), so it fails only if the fix over-denies. |
| US-GRD-19/AC6 | Same file. `ask` asserted for `glab api graphql` with a branch-rule mutation in the forms a query comes in (inline `-f query=...`, `-F`, a multi-line query, and a query read from a file with `-F query=@file` or `--input`, which cannot be read and keeps asking), and for write calls to `https://host/gitlab/api/v4/groups/12/protected_branches` (and under it, and a `/gitlab/api/v4/` path), so a relative root is not read as the plain address. This passes before the change; it fails only if the fix is too wide. |

Files: `template/claude/hooks/guard.py` (the product's guard; `PROTECTION_PATHS` gains `orgs/[^/]+/rulesets(?:/|$)` for `gh` and `groups/.+/protected_branches(?:/|$)` for `glab`, both compiled with `re.I` as the existing patterns are (the fail-closed side), and matched from the start of the address so a relative-root path is not matched; the module docstring and the comment above `PROTECTION_PATHS`, which say organization rulesets and groups are "not matched here", are corrected; the denial text cites GRD-R37 too), the new test file, `template/CONTRIBUTING.md` (the guard row names the organization and group addresses), `CHANGELOG.md` (Unreleased, Changed), and the decision-log entry "US-GRD-19 is delivered". The root copies of the guard and `CONTRIBUTING.md` come through `init.py update --source .`, which also refreshes `kitchen.lock`. No data, interface, or new command changes; the only user-visible text is the denial message and the two doc lines.

Constrained by: no accepted ADR applies. Related DECs: DEC-GRD-07 (done, option (a)) and DEC-GRD-08 (done, option (b)), both decided 2026-12-02, so the plan builds nothing at an open DEC's seam; DEC-GRD-03 (done) keeps GitLab GraphQL mutations asking, which AC6 tests.

## Gaps found

- None

## Decisions

- Built where no criterion settles it, decided by the agent and logged: both patterns use `re.I`; `groups/.+` takes any group path (fail closed, as `projects/.+` does); the relative-root case asks through the existing address stripping with no new code; the denial text cites GRD-R35 and GRD-R37; the docstring, comment, `template/CONTRIBUTING.md`, and `CHANGELOG.md` say what is now denied. Log: US-GRD-19 is delivered

## Platform changes

- None

## Review report

Plan review: CRITICAL 0, WARNING 1, SUGGESTION 2. All settled in the plan: the patterns are stated as `re.I` (WARNING); AC6 names the query forms (SUGGESTION); AC1 asserts the denial cites GRD-R37 (SUGGESTION).

Tests review: CRITICAL 0, WARNING 0, SUGGESTION 1, settled: the AC4 and AC6 lists now include the `-X POST` form (`GH_WRITES[:5]`); `gate red` rerun and passing before the freeze commit.

Final review (diff mode, step 9): no findings. Each of AC1 to AC6 has a tagged test that would fail without the behavior; the patterns, the relative-root case, the docstring and comment, and the docs were read and found coherent; nothing filed was missing. The reviewer ran the full suite (441 passed) and `deliver.py check` (`PASS check`).

Reviewed commit: e95b1a65015c417fd6036bbd108f35115322d23f
CRITICAL: 0, WARNING: 0, SUGGESTION: 0

## Test changes

None: `tests/test_guard_org_rules.py` is new, and no frozen test changed after the freeze commit.

## Checks

- `gate red` before implementing: PASS, every live criterion of US-GRD-19 has a failing tagged test (all six fail on the old guard; AC5 and AC6 through their contrast assertions).
- `python3 scripts/deliver.py check`: PASS, 441 tests passed, on the reviewed commit; `python3 scripts/backlog_check.py`: 0 errors after the capture edits.
- By hand: `python3 -m unittest tests.test_guard_org_rules tests.test_guard_protection_api` passes (13 tests); `init.py update --source .` ran doctor with all checks passing, and the root `.claude/hooks/guard.py` equals `template/claude/hooks/guard.py`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
