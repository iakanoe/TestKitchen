# Delivery record: US-GRD-15

- Branch: `us-grd-15-deny-branch-protection-api-writes`
- Ticket: US-GRD-15
- Change request: #42

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-15 Deny branch-protection API writes (requirements GRD-R35). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-15/AC1 | `gh api -X PUT`, `-X DELETE`, `--method PATCH`, `-X POST`, and `-f`/`-F`/`--input` forms (no method) to `repos/o/r/branches/main/protection`, `…/protection/required_status_checks`, `…/required_status_checks/contexts`, `…/enforce_admins`, `…/required_pull_request_reviews`, `…/required_signatures`, `…/restrictions`, `…/restrictions/users`, `…/restrictions/apps`, `…/restrictions/teams`, and with the CLI placeholders (`repos/{owner}/{repo}/branches/{branch}/protection`), and a branch with a slash written encoded (`feature%2Fx`) or plainly (`branches/feature/x/protection`), are denied. Reads stay as they were: `gh api repos/o/r/branches/main/protection`, `-X GET …/protection/required_status_checks`, `repos/o/r/branches/main` (no `protection`), a branch named `protection` (`repos/o/r/branches/protection`), and `repos/o/r/rules/branches/main` are not denied (allowed; a read ends in no ask) |
| US-GRD-15/AC2 | `gh api -X POST repos/o/r/rulesets`, `-X PUT`/`-X PATCH`/`-X DELETE` on `repos/o/r/rulesets/42`, `--input` and field forms, and `repos/{owner}/{repo}/rulesets` are denied; `gh api repos/o/r/rulesets` and `repos/o/r/rulesets/42` (reads) are not denied; `repos/o/r/rules/branches/main` is not |
| US-GRD-15/AC3 | `gh api graphql -f query='mutation { … }'` (also `-F`, `--raw-field`, `--field`, an alias, no spaces, a second mutation in the same query, a named operation) with each of the six mutations (`createBranchProtectionRule`, `updateBranchProtectionRule`, `deleteBranchProtectionRule`, `createRepositoryRuleset`, `updateRepositoryRuleset`, `deleteRepositoryRuleset`) is denied. Other mutations (`addComment`), a name that only starts with a listed one (`deleteBranchProtectionRuleFoo`), a query read from a file (`-F query=@q.graphql`, `--input q.json`, out of reach), and a listed name that only appears in a field of a call that is not a graphql call (`gh api -X POST repos/o/r/issues/1/comments -f body='createBranchProtectionRule'`) still ask |
| US-GRD-15/AC4 | `glab api -X POST projects/:id/protected_branches`, `-X PATCH`/`-X DELETE`/`-X PUT` on `projects/:id/protected_branches/main`, field forms, and `projects/:fullpath/protected_branches` are denied; `glab api projects/:id/protected_branches` and `…/protected_branches/main` (reads) are not; `projects/:id/repository/branches` (a different endpoint, US-GRD-06/AC5) and `projects/:id/merge_requests` writes keep their earlier answers |
| US-GRD-15/AC5 | Every command of AC1 to AC4 with `KITCHEN_GUARD_SANDBOX=1` is still denied (and, for contrast, an ordinary write such as `gh api -X POST repos/o/r/issues -f title=x` is allowed there) |
| US-GRD-15/AC6 | Each address of AC1 to AC4 written as: a leading `/` (`/repos/o/r/rulesets`); a full `https://api.github.com/repos/o/r/rulesets` URL (and `https://api.github.com/graphql` with a mutation); a query string (`…/protection?x=1`, `…/rulesets?per_page=1`); a trailing `/`; a URL-encoded branch name (`branches/feature%2Fx/protection`, the whole path encoded); GitLab with a numeric project id (`projects/123/protected_branches`), a URL-encoded path in place of `:id` (`projects/group%2Fproject/protected_branches`), `:fullpath`, a full `https://gitlab.com/api/v4/projects/123/protected_branches` URL, a leading `/`, a trailing `/`, and a query string; is denied, in sandbox mode too. The same spellings of a read are not denied. The matching rules of the design, one case each: upper and mixed case (`repos/o/r/RuleSets`, `Branches/main/Protection`), a `..` segment (`repos/o/r/issues/../rulesets`) and a `.` segment, a double-encoded path (`%252F`), a `#` fragment, a GitHub Enterprise address (`https://ghe.example.com/api/v3/repos/o/r/rulesets`, `/api/v3/repos/o/r/rulesets`), and `https://api.github.com/graphql`, are denied; reads of the same spellings are not |

Not criteria, kept so the fix stays narrow (these few cases carry no criterion tag, as the earlier guard tickets' did, and the tests review is told so): the `gh`/`glab` split (`glab api -X POST repos/o/r/rulesets` still asks), reads (GET, no fields) of every address above are not denied (US-GRD-06/AC1); other written `gh api` and `glab api` calls still ask and, with the sandbox opt-in, run; and `repos/o/r/branches/main/protection-x` is not denied (the path must end at `protection` or continue after a `/`). Organization rulesets (`orgs/o/rulesets`) and GitLab group protected branches are not decided by GRD-R35 and stay out of the tests, so a later decision changes no frozen test.

Design: in `template/claude/hooks/guard.py`, beside `MERGE_API`, a new `PROTECTION_API` check used in `guard_host` after `api_writes(api)` is true and the merge check has not denied. REST addresses are read word by word (never inside field values): a word is cut at `?` or `#`, URL-decoded until stable, stripped of an `https://host` prefix, leading slashes, and `api/v3/` or `api/v4/`, then matched anchored at its start (`repos/<o>/<r>/branches/<branch…>/protection`, `repos/<o>/<r>/rulesets`, `projects/<id…>/protected_branches`, each with `/…` allowed after), both as written and with `.` and `..` segments collapsed, case-insensitively. The GitLab project part may contain slashes because a decoded `group%2Fproject` has one. The GitHub patterns apply to `gh` and the GitLab one to `glab`, as GRD-R35 words it. The six GraphQL mutation names are matched with word boundaries in the call text, as `MERGE_API` does, for `gh`, and only when the call's address is `graphql` (as a path word or the end of an `https://…/graphql` URL), so a name mentioned in a field of another call does not deny it. The denial text names branch protection and rulesets and points to doing it yourself, outside the agent. A denial never relaxes in sandbox mode (the existing `deny`).

Files: add `tests/test_guard_protection_api.py`; change `template/claude/hooks/guard.py` (the check, its call, the docstring paragraph on host API calls); reinstall `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `guide/agents.md` (line 24 says host API writes ask) and `template/CONTRIBUTING.md` (the guard row of the enforcement table; reinstalled to the root `CONTRIBUTING.md` through `init.py update`); `docs/decision-log.md` (the step-10 entry). No data changes, no new interfaces, one new denial text.

Constrained by: no accepted ADR. DEC-GRD-04 (done, option (a), third part), US-GRD-06 (done; its AC4 is narrowed for these calls, the ticket stays as the record), US-GRD-16 (ready, another part of DEC-GRD-04, not touched here).

## Gaps found

- Addresses GRD-R35 does not list and that were not checked against the hosts: GitHub `/repositories/<id>/…` routes, GitLab graphql mutations, and a host installed under a path prefix (`https://example.com/gitlab/api/v4/…`). SPK-GRD-01 (draft) holds them.

## Decisions

- How the guard reads an address (decoding, prefixes, dot segments, case), the graphql-only condition for the mutation names, the `gh`/`glab` split, and the denial wording. Log: How US-GRD-15 was delivered

## Platform changes

- None

## Test changes

None

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 3, SUGGESTION 3.
- WARNING, AC6: the design promised matching rules (case, dot segments, double encoding, fragment, Enterprise prefix, `gh`/`glab` split) no row tested. Done: a case for each added to the AC6 row; the split kept as a non-criterion case.
- WARNING, AC3: the mutation names were to be matched in any written call, so an issue comment that mentions one would be denied. Done: the names count only in a graphql call; a case added.
- WARNING, Files: `guide/agents.md` and `template/CONTRIBUTING.md` say host API writes ask. Done: both added to the plan and updated.
- SUGGESTION, AC1/AC6: `restrictions/apps`, `restrictions/teams`, and a plainly written slash branch. Done: added.
- SUGGESTION, the "not criteria" paragraph: untagged cases. Done: kept untagged, noted in the plan and the log; `orgs/o/rulesets` is not pinned.
- SUGGESTION, gaps: GitLab graphql and `repositories/<id>/…`. Done: filed as SPK-GRD-01.

Tests review (before the freeze): CRITICAL 0, WARNING 5, SUGGESTION 2.
- WARNING, AC1/AC2/AC4: the method only before the address. Done: methods after the address (`-X DELETE`, `--method=PUT`, `-XPUT`, `-X put`) and `-X GET` with fields added.
- WARNING, all: no quoted address or compound command. Done: quoted, after `&&`, `;`, `||`, in a pipeline, behind `VAR=1`, and in `bash -c` added.
- WARNING, AC3: only the inline mutation form. Done: variable and multi-line forms added.
- WARNING, AC6 GitLab: no encoded branch under `protected_branches`. Done: added.
- WARNING, the untagged test pinned the `gh`/`glab` split. Done: the two cross-CLI lines removed; the test keeps the narrowness cases, untagged by design.
- SUGGESTION, arbitrary reads (`RuleSets`, `issues/../rulesets`, Enterprise). Done: removed.
- SUGGESTION, `-X GET` with fields. Done: added as a write.

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 1, SUGGESTION 2.
- WARNING, capture: no decision-log entry yet (written in step 10). Done: "How US-GRD-15 was delivered".
- SUGGESTION, a host under a path prefix (`…/gitlab/api/v4/…`, `…/prefix/api/v3/…`) asks rather than denies. Filed in SPK-GRD-01; the code is unchanged, so the review stays valid.
- SUGGESTION, `/repositories/<id>/…` routes. Filed in SPK-GRD-01.

Reviewed commit: b113683cfc0c59e9732eb1890c03aede2005ebd8
CRITICAL: 0, WARNING: 1, SUGGESTION: 2

## Checks

- `python3 scripts/deliver.py gate red US-GRD-15` before implementing: `PASS red: every live criterion of US-GRD-15 has a failing tagged test` (six tagged tests failed: 1056 subtests expected a denial and got an ask, or an allow in sandbox mode; none errored).
- `python3 scripts/deliver.py check`: `PASS check`, 393 passed in 105 s (the new file: 7 tests, OK).
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, with `KITCHEN_GUARD_SANDBOX` unset: the installed `.claude/hooks/guard.py` denied `gh api -X PUT repos/o/r/rulesets/42 -f name=x` and `glab api -X DELETE projects/12/protected_branches/main`, and let `gh api repos/o/r/rulesets` (a read) through. The installed guard is byte-identical to `template/claude/hooks/guard.py` (`init.py update` ran, and its `doctor` printed `all checks passed`).
