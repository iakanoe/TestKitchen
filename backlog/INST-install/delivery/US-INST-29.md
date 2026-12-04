# Delivery record: US-INST-29

- Branch: `us-inst-29-write-the-host-into-kitchen-yml-on-every-install`
- Ticket: US-INST-29
- Change request: #73

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-INST-29 Write the host into kitchen.yml on every install (requirements INST-R38, INST-R39, CONF-R29). Status: `done`.

## Plan

All tests run the public commands against a throwaway project and a fake source, as `tests/test_init.py` does: `init.py install` and `init.py doctor` as subprocesses, and `scripts/kitchen_lib.py --config` inside the installed project. The fake source from `make_source` carries only stub scripts, so the AC5 tests build their source with `overrides={"template/scripts/kitchen_lib.py": <the real template/scripts/kitchen_lib.py>}` (it imports only the standard library and PyYAML). New tests go in `tests/test_init_host_line.py`, one test per case below, tagged `us_inst_29_ac<n>`.

| Criterion | Tests |
| --- | --- |
| US-INST-29/AC1 | Allowed: with no `--host`, an `origin` of `https://github.com/example/demo.git` gives an uncommented `host: github` line (read with `yaml.safe_load`, and no `# host:` line left), whose comment is on the same line and contains `detected from the origin remote` and the reason the install plan prints for that run (`origin is on github.com`). The same for `git@gitlab.example.com:team/demo.git` (gitlab, `origin is a GitLab URL`), for `https://GitLab.example.com/x.git` (gitlab "in any case"), for `https://git.example.com/x.git` (manual, `origin is neither github.com nor GitLab`), and for no `origin` (manual, `no origin remote`). Edges the Notes pin: a URL with both `github.com` and `gitlab` gives github, and `https://GitHub.com/x.git` gives manual. Existing `kitchen.yml`: the install keeps it byte for byte (US-INST-08/AC2) and the `kitchen.yml.kitchen-new` copy holds the same line and comment. Denied: no `host` line is commented out in the written file, and the comment never says `given with --host`. |
| US-INST-29/AC3 | Allowed: `doctor` on a fresh install (the written `host:` line is there) exits 0 and its configuration check passes. Denied: with the `host:` line deleted from `kitchen.yml`, `doctor` exits 1 with a `FAIL  kitchen.yml:` line that says `host` is required and lists `github`, `gitlab`, and `manual`. The same missing-key failure on a project with no `origin` and on one whose `origin` is another host's, so the check does not depend on the remote (`doctor`'s own host-and-CI check still falls back to detection, INST-R20, unchanged). Boundary, untagged (INST-R23, already true): a `host:` left without a value still fails as an invalid host, so the new message is only for the missing key. |
| US-INST-29/AC4 | Allowed: for each of `--host github`, `--host gitlab`, `--host manual`, on a project whose `origin` is another host's, the written `kitchen.yml` has the uncommented `host: <host>` line with a same-line comment that contains `given with --host`. Denied: that comment does not say `detected from the origin remote`. Existing `kitchen.yml`: the `.kitchen-new` copy has the line and the comment, and `kitchen.yml` is kept byte for byte. |
| US-INST-29/AC5 | Allowed: install on a GitHub origin, set `origin` to `https://gitlab.com/example/demo.git`, run `python3 scripts/kitchen_lib.py --config` in the project: it exits 0 and prints the line `host: 'github'`. The mirror case: install on a GitLab origin, set `origin` to a GitHub URL, it prints `host: 'gitlab'`. Denied: the printed host is not the one the changed `origin` would give. These fail today, because a default install leaves the host line commented and the loader detects it from `origin`. |

Reworked existing tests (not frozen, per the ticket's Notes): the default-install test in `tests/test_init.py` (the `yaml.safe_load` equality on `{"tests", "code", "test_command"}`) now also expects `"host": "github"`; `test_host_is_detected_from_origin` in `tests/test_init.py` asserts `host` is not in `kitchen.yml`, so it now asserts `host` is `gitlab`; `test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix` in `tests/test_init_host_switch.py` relies on the commented line, so it deletes the `host:` line first, and the stale docstring and comment about `set_host` and the commented line are corrected. A helper test checks that `config_values` writes the uncommented line with each of the two comments, so the template stays valid YAML.

Files to add or change:

- `init.py`: `config_values` (the host line), the `doctor` configuration check, the `--host` help text.
- `tests/test_init_host_line.py` (new), `tests/test_init.py`, `tests/test_init_host_switch.py`.
- `guide/install.md` (what an install writes for the host, the `--host` row), `CHANGELOG.md` (Unreleased: a Changed entry, and a bullet under Unreleased's `### Migration notes`: a project installed before this change has a commented `# host:` line, so `init.py doctor` now fails its configuration check until `host: github|gitlab|manual` is added to `kitchen.yml`; `update` does not write `kitchen.yml`).
- `docs/decision-log.md` (one entry at capture: the wording choices below, the replaced `US-INST-06/AC2` behavior, and the places left describing the host as optional or detected that the delivery does not edit: `docs/spec-v0.1.md`, and the loader-side files that US-CONF-18 owns).

Data changes: the installed `kitchen.yml` always has an uncommented `host: <host>` line, followed on the same line by `# required: github | gitlab | manual; ` and either `given with --host` or `detected from the origin remote (<the plan's reason>)`. No schema, migration, or stored format besides that. Existing installs are not fixed (Notes).

Interfaces: `init.py install` (anyone; the written file changes), `init.py doctor` (anyone; one new failure message). `scripts/kitchen_lib.py --config` does not change here (US-CONF-18 changes how the loader reads the host).

User-visible parts: the two comment texts above, and the `doctor` message `kitchen.yml: host is required; it must be one of github, gitlab, manual`. Wording the criteria leave to the delivery, to be logged: `required:` replaces the old `optional:` in the comment, because the host is required (CONF-R29); the `doctor` message wording.

Constrained by: no accepted ADRs (`docs/architecture/` holds only its README). Related DECs, all done: DEC-INST-01 (a host switch leaves `kitchen.yml`'s `host:` to the person, unchanged), DEC-INST-02, DEC-INST-03, DEC-INST-04, and DEC-CONF-03 (the host is not guessed by the loader). No open DEC applies.

## Gaps found

- `guide/configuration.md` and `guide/hosts.md` still say `host` is optional and detected when absent, and `docs/spec-v0.1.md` (approved, not edited) shows the commented `# host:` line and `host_detected`: held by US-CONF-18, whose Notes list them. The loader still detects the host until that ticket lands.

## Decisions

- The `required:` wording of the comment (it said `optional:`), the `doctor` message `host is required; it must be one of github, gitlab, manual`, and the `--host` help text, which the criteria leave open. Log: Write the host into kitchen.yml on every install (US-INST-29)

## Platform changes

- None

## Test changes

None

## Review report

Plan review: CRITICAL: 0, WARNING: 4, SUGGESTION: 1.

- WARNING, the AC5 tests could not run on the fake source (it has no `kitchen_lib.py`): the plan now builds the source with the real `template/scripts/kitchen_lib.py`.
- WARNING, the default-install test in `tests/test_init.py` was not in the list of tests to rework: added.
- WARNING, wording "to be logged" but no decision or decision-log file in the plan: `## Decisions` and the file list now name them.
- WARNING, no migration note for projects installed before: a bullet under Unreleased's migration notes in `CHANGELOG.md`.
- SUGGESTION, run the missing-key `doctor` case with no origin and with another host's origin: added.

Tests review, first run: CRITICAL: 1, WARNING: 2, SUGGESTION: 2.

- CRITICAL, the `FAIL` line filter did not match `doctor`'s indented lines, so the AC3 tests could never pass: fixed (`lstrip()`).
- WARNING, the blank-`host:` test and the fresh-install test used the same filter: fixed with it.
- SUGGESTION, no AC5 test for a `manual` install: added. SUGGESTION, the plan reason is checked only after the line assertions: noted, it is exercised once the line exists.

Tests review, second run: CRITICAL: 0, WARNING: 0, SUGGESTION: 3.

- SUGGESTION, the AC3 test required the literal `host is required` while the criterion writes `` `host` ``: the test now accepts both forms.
- SUGGESTION, no AC5 test with `--host`: not added; the loader path is the same and a test would already pass before the change. SUGGESTION, a stray blank line: cosmetic.

Diff review: CRITICAL: 0, WARNING: 2, SUGGESTION: 1.

- WARNING, no decision-log entry yet: written (step 10).
- WARNING, US-INST-06's AC2 still live: crossed out as `(removed 2026-12-04, replaced by US-INST-29)`.
- SUGGESTION, `guide/configuration.md` and `guide/hosts.md` half stale: filed with US-CONF-18 under Gaps found.

Final reviewer's closing lines, quoted exactly:

Reviewed commit: 3ded93932b94c103a91a9212e3d1cb9f528edf96
CRITICAL: 0, WARNING: 2, SUGGESTION: 1

## Checks

`python3 scripts/deliver.py gate red US-INST-29`: PASS (18 of the 19 tagged tests failed before the implementation; the fresh-install guard passes by design). `python3 scripts/deliver.py check`: PASS, 463 passed (the installer test files alone: 73 passed). `python3 scripts/backlog_check.py`: exit 0.

By hand, from this checkout: an install into a new git repository with an `origin` of a GitLab URL wrote `host: gitlab   # required: github | gitlab | manual; detected from the origin remote (origin is a GitLab URL)`, and `doctor` reported 0 failed. After `origin` was set to a GitHub URL, `scripts/kitchen_lib.py --config` still printed `host: 'gitlab'`. With the `host:` line deleted, `doctor` printed `FAIL  kitchen.yml: host is required; it must be one of github, gitlab, manual`.
