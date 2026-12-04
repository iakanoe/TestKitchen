# Delivery record: US-CONF-18

- Branch: `us-conf-18-take-the-host-only-from-kitchen-yml`
- Ticket: US-CONF-18
- Change request: #75 https://github.com/iakanoe/TestKitchen/pull/75

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-CONF-18 Take the host only from kitchen.yml (requirement CONF-R29). Status: `done`.

## Plan

New tests go in `tests/test_conf_host_only_from_kitchen_yml.py`, tagged `us_conf_18_ac<n>`. They use the shared `Project` helper (a throwaway project with the scripts under test copied to `scripts/`, and a bare local `origin`), call `kitchen_lib.load_config` and `parse_config` directly, and run the real scripts as subprocesses (`scripts/kitchen_lib.py --config`, `scripts/deliver.py status`), as the other script tests do.

| Criterion | Tests |
| --- | --- |
| US-CONF-18/AC2 | Denied: a `kitchen.yml` with no `host` key, and one with `host:` left without a value (YAML null), each against an `origin` containing `github.com`, one containing `gitlab`, and no `origin` remote (6 combinations): `load_config` raises `ConfigError` with exactly one line, which says `` `host` is required `` and names `github`, `gitlab`, and `manual`; `parse_config` of a mapping without `host` raises the same; `load_config(root, rev)` on a committed `kitchen.yml` without `host` raises it too (the path `deliver.py gate pr` uses); `scripts/kitchen_lib.py --config` exits 1 and prints that line after `ERROR`; and the scripts that read the configuration stop with the same message and a non-zero exit instead of doing their work: `scripts/deliver.py status` and `scripts/backlog_check.py` (the guard that checks pushes and merges loads it too and refuses on a load failure; the repository's own `kitchen.yml` says `host: github`). Boundaries, untagged (US-CONF-05/AC2 stays live and is not repeated here): `host: ""` and `host: bitbucket` are errors that list the three hosts. |
| US-CONF-18/AC4 | Allowed, the host half (passes before the change): for each `host` of `github`, `gitlab`, `manual` and each `origin` of a `github.com` URL, a GitLab URL, another URL, and no `origin` remote, a project whose `kitchen.yml` says that host loads with `cfg.host` equal to it, and `scripts/kitchen_lib.py --config` prints `host: '<host>'` (the 12 combinations put every host against every kind of origin). Never reads git: with a fake `git` first on `PATH` that logs its calls, loading a project that has `host:` makes no call naming `remote` or `origin`, and a project folder that is not a git repository loads. Denied, the detection half (fails before the change): the `Config` dataclass has no field whose name contains `detect`, `source`, `origin`, or `guess`; the loaded configuration of a project with `host:` set holds no such attribute (`vars(cfg)`); and the `--config` output has no line whose key contains one of those words, so `host_detected` is gone from the field and from the output and a renamed flag fails too. All of these carry the AC4 tag, and the detection tests make the criterion fail first (`gate red` needs one failing test per criterion; the host half already passes, as the decision "Merge US-CONF-18's AC1 and AC3 into AC4" records). |

Reworked existing tests (not frozen, per the ticket's Notes; each fails today only through the host, or tests the behavior this ticket removes):

- `tests/test_kitchen_lib.py`: `BASE` gains `"host": "manual"` so the tests that build a configuration from it keep loading; `test_defaults` and `test_releases_and_options` drop their `host_detected` assertions; `test_required_keys` now expects four problem lines (the host is one more); `test_load_config_reads_the_file_and_reports_yaml_errors` and `test_kitchen_lock_files_are_excluded_from_every_scan` write `host: manual` into their `kitchen.yml`; `test_detect_host_from_origin` is removed with `detect_host` (the cases it covered are the AC1 and AC2 combinations above).
- `tests/test_conf_rooted_globs.py`: `base()` gains `"host": "manual"`.
- The library self-test in `template/scripts/kitchen_lib.py` is code, not a test file, and changes with the implementation: its valid configuration gains `host`, and its invalid one expects six problem lines. `tests/test_agnostic.py`, `tests/test_deliver.py`, and `SelfTest` in `tests/test_kitchen_lib.py` fail today only through that self-test once the host is required, and need no edit.

Found by applying the loader change to a scratch copy of the repository (outside the work folder) and running the whole suite: 15 failures, all in the files above or through the self-test. No test fixture elsewhere writes a `kitchen.yml` without `host` and loads it through these scripts.

Files to add or change:

- `template/scripts/hosts.py`: the `get_host` docstring says the host is detected from the origin URL; it now says it comes from `kitchen.yml`.
- `template/scripts/kitchen_lib.py`: `parse_config` (the host is required; its `root` argument stays but is no longer used, so no outside caller breaks), `Config` (no `host_detected`), `load_config` (its docstring), `detect_host` removed, the self-test.
- `tests/test_conf_host_only_from_kitchen_yml.py` (new), `tests/test_kitchen_lib.py`, `tests/test_conf_rooted_globs.py`.
- `backlog/CONF-configuration/epic.md` (its description names "host detection"; reworded as a wording fix, as the ticket's Notes say), and `kitchen.yml` (the comment on the repository's own `host:` line says `optional`; it becomes `required: github | gitlab | manual; given with --host`, the value stays `github`; the person approved it).
- `guide/configuration.md` (the `host` row: required, never detected by the scripts), `guide/hosts.md` (the paragraph on how the host is chosen, including its sentence that the installer "uses the same detection", which stops being true of the scripts; the step for adding a host no longer says the scripts detect it), `CHANGELOG.md` (a Changed entry and a migration note: a `kitchen.yml` with no `host` no longer loads).
- `scripts/kitchen_lib.py`, `scripts/hosts.py` (its docstring changes too), and `kitchen.lock`: the installed copy of the product at the root, refreshed through `init.py update` in a separate `chore:` commit, as earlier deliveries did (`AGENTS.md`: the root copy changes only that way). Without it the checkout's own `deliver.py check` would keep running the old loader.
- `docs/decision-log.md` (one entry at capture, listing what was found and left as it is: `docs/spec-v0.1.md` with its `host_detected` field and `detect_host`, and the Note in US-HOST-01), `backlog/CONF-configuration/US-CONF-05-detect-the-host.md` (AC1, AC3, AC4, and AC5 crossed out as replaced by this ticket, the one edit a done ticket allows). CONF-R20's wording and the merge of AC1 and AC3 into AC4 were already made and merged (the define change request before this one), so they are not part of this diff.

Data changes: none to stored formats. The configuration no longer has `host_detected`, and a `kitchen.yml` without a `host` key (or with `host:` left empty) is now an error for every script that reads it, and for the merge guard, which loads the configuration too (the accepted cost in the ticket's Notes; the repository's own `kitchen.yml` says `host: github`).

Interfaces: `kitchen_lib.parse_config(data)` and `load_config(root, rev=None)` (every script and the guard call them; `parse_config` keeps its now unused `root` argument, and its only callers are `load_config`, the self-test, and tests), `kitchen_lib.py --config`. `detect_host` is removed from `kitchen_lib`: nothing else in the repository calls it (the installer has its own `detect_host`, unchanged, and `doctor`'s fallback to detection, INST-R20, is not touched).

User-visible parts: the one error text, `` kitchen.yml: `host` is required: one of github, gitlab, manual `` (worded like the existing `` `tests` is required `` and `` `host` must be one of … `` lines; the criterion fixes only that it says `host` is required and lists the three), and the `--config` output without the `host_detected` line.

Constrained by: no accepted ADRs (`docs/architecture/` holds only its README). Related DECs: DEC-CONF-03, done (the host is not guessed; this ticket delivers its option (d)); DEC-CONF-04, draft and open (the name of the git remote). DEC-CONF-04 does not bind here: this change removes the loader's only read of `origin`, so no code in it names a remote, and the tests add no remote-name setting; `origin` stays the fixed name in the installer's `detect_host` and in the helper `hosts.py` calls, both unchanged.

## Gaps found

- None

## Decisions

- The error text for a missing `host` (`` `host` is required: one of github, gitlab, manual ``), the new comment on the repository's own `host:` line (the person approved it before this delivery), and keeping `parse_config`'s `root` argument (unused now, so no caller breaks), which the criteria leave open. Log: Take the host only from kitchen.yml (US-CONF-18)

## Platform changes

- None

## Test changes

None to frozen tests. The existing tests the ticket's Notes name as describing detection (`tests/test_kitchen_lib.py`, `tests/test_conf_rooted_globs.py`, `tests/test_backlog_check.py`) were reworked in the freeze commit, listed under "Reworked existing tests" in the plan; `test_detect_host_from_origin` was removed with `detect_host`.

## Review report

Plan review, second run: CRITICAL: 0, WARNING: 1, SUGGESTION: several. The WARNING (no Decisions bullet for the error text, the `kitchen.yml` comment, and the kept `root` argument) is fixed; the SUGGESTIONs are settled in the plan (a broader detect/source/origin/guess check, a `load_config(root, rev)` test, `hosts.py` in the root refresh, `parse_config` keeps `root`).

Tests review: CRITICAL: 0, WARNING: 0, SUGGESTION: 4.

- SUGGESTION, the "no detection setting" checks are a word blocklist: kept; an exact list of fields would need an edit with every new setting, and the detection half already fails on `host_detected` and any rename containing one of the four words.
- SUGGESTION, the untagged `host: ""` / `host: bitbucket` boundary test has no tag: kept, as the ticket's Notes say US-CONF-05/AC2 covers those values.
- SUGGESTION, `tests/test_backlog_check.py` wrote a `kitchen.yml` without `host`: `host: manual` added in the freeze commit.
- SUGGESTION, no `load_config` test for a folder outside git with no `host`: not added; with detection gone that path has no code of its own.

Diff review: CRITICAL: 0, WARNING: 0, SUGGESTION: 2.

- SUGGESTION, the docstring of the installer's `detect_host` said "by the same rule as scripts/kitchen_lib.py": reworded; logged.
- SUGGESTION, `Config.host`'s `"manual"` default looked like a fallback for a missing host: commented; logged.

Diff review, second run (after the two comment fixes): CRITICAL: 0, WARNING: 1, SUGGESTION: 1.

- WARNING, the Note in US-INST-06 ("Detection follows the same rule as `scripts/kitchen_lib.py`") is now false and was not in the decision log's list of things left as they are: added to the entry (a done ticket's text is not rewritten).
- SUGGESTION, `## Test changes` said "None" although existing tests were reworked: it now points at the plan's list.

Final reviewer's closing lines, quoted exactly:

Reviewed commit: 8b65444265ddd38f653f356b8427554b8fc6ab29
CRITICAL: 0, WARNING: 1, SUGGESTION: 1

## Checks

`python3 scripts/deliver.py gate red US-CONF-18`: PASS at the freeze commit (8 of the 12 tests in the new file failed before the implementation; the 3 given-host tests and the untagged boundary test pass by design, as the decision "Merge US-CONF-18's AC1 and AC3 into AC4" records). `python3 scripts/deliver.py check`: PASS, 474 passed. `python3 scripts/backlog_check.py`: exit 0. `python3 init.py doctor` after the refresh: all checks passed.

By hand, from this checkout: `scripts/kitchen_lib.py --config` printed `host: 'github'` with no `host_detected` line; a copy of the scripts next to a `kitchen.yml` with no `host` printed `` ERROR kitchen.yml: `host` is required: one of github, gitlab, manual `` and exited 1.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
