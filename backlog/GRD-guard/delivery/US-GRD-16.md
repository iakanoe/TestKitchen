# Delivery record: US-GRD-16

- Branch: `us-grd-16-ask-before-the-decision-log-is-replaced-or-removed`
- Ticket: US-GRD-16
- Change request: #43

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-16 Ask before the decision log is replaced or removed (requirements GRD-R34). Status: `done` at merge.

## Plan

| Criterion | Tests |
| --- | --- |
| US-GRD-16/AC3 | A Write call on `docs/decision-log.md` and on `Docs/Decision-Log.md` (relative and absolute path) asks, and the reason names the decision log |
| US-GRD-16/AC4 | Each asks, and the reason names the decision log: `echo x > docs/decision-log.md`; `cat > docs/decision-log.md` with a heredoc; `echo x > decision-log.md` with the call's folder `docs/`; the forms the ticket Notes add (`>\|`, `&>`, a numbered descriptor `2>`) and `>&` to a file; `echo x \| tee docs/decision-log.md` (no `-a`); `cp new.md docs/decision-log.md`; `mv new.md docs/decision-log.md`; `truncate -s 0 docs/decision-log.md`; `sed -i s/a/b/ docs/decision-log.md` (also `sed -i ''`, `-Ei`, `--in-place`); `perl -pi -e s/a/b/ docs/decision-log.md`; `bash -c 'echo x > docs/decision-log.md'`; the same with `Docs/Decision-Log.md`, after `cd docs`, and after an append in one chain (`echo x >> docs/decision-log.md && echo y > docs/decision-log.md`) |
| US-GRD-16/AC5 | Each asks, and the reason names the decision log: `rm docs/decision-log.md` (also `rm -f`, `Docs/Decision-Log.md`, `cd docs && rm decision-log.md`); `mv docs/decision-log.md /tmp/old.md` and `mv docs/decision-log.md docs/old.md`; `git checkout -- docs/decision-log.md`; `git checkout HEAD -- docs/decision-log.md`; `git restore docs/decision-log.md`; `git restore --source=HEAD~1 docs/decision-log.md`; `unlink`, `git rm`, `git mv` of it, and `find docs/decision-log.md -delete`. A Write call asks with no `kitchen.lock` in the project too |

AC1 and AC2 (appends and Edit or MultiEdit calls go through) already held, so `gate red` refused them; with the owner's yes (the 2026-11-29 rule "Criteria that already hold move to an adopted story", applied here), they moved to the new done story US-GRD-18 (`adopted: true`), and US-GRD-16 keeps placeholders. Their tests are tagged `us_grd_18_ac1` and `us_grd_18_ac2` in `tests/test_guard_decision_log.py` and are listed here as the cases the replace and remove asks must not touch:

- Through the installed hook, in a project whose `kitchen.lock` lists the decision log, each is allowed outright (no ask at all): `echo x >> docs/decision-log.md`; a `cat >> docs/decision-log.md` heredoc; `echo x \
- An Edit call and a MultiEdit call on `docs/decision-log.md` and on `Docs/Decision-Log.md` (relative and absolute path) are allowed

Not criteria, kept so the fix stays narrow (these few cases carry no criterion tag, as the earlier guard tickets' did): reading it (`cat`, `grep`, and `cp docs/decision-log.md /tmp/backup.md`, whose source is only read) stays allowed, as do the writers that neither replace nor remove it (`touch`, `chmod`); a lookalike (`docs/decision-log.md.bak`, by `>`, `>>`, and Write) and every other protected file (`>> docs/product.md`, `tee -a docs/product.md`, `>> kitchen.lock`) keep asking; `echo x > notes.txt` is allowed; with `KITCHEN_GUARD_SANDBOX=1` the asks of AC3 to AC5 are allowed (a normal, non-firm ask, as the other asks are) and the appends stay allowed.

Changes to existing tests, made in the freeze commit because they pin what US-GRD-16 replaces (the owner's decision of 2026-11-26 lists US-GRD-08/AC3 and US-GRD-09/AC6 as replaced): in `tests/test_guard.py`, `EDIT_ALLOW` no longer lists `docs/decision-log.md` and `Docs/Decision-Log.md` (it is checked with a Write call, which now asks; the Edit exemption keeps its own test), and `test_writes_resolve_against_the_call_cwd` expects `echo x >> decision-log.md` from `docs/` to be allowed and `echo x > decision-log.md` to ask. Each of the two appears under `## Test changes`.

Design: in `template/claude/hooks/guard.py`, the decision-log exemption in `protected()` now holds only for an append: `protected(rel, lock, replace=False)` still returns None for the decision log, but with `replace=True` it returns a reason naming it (a person approves before it is replaced or removed). `replace` is threaded through `path_reason` and `target_reason`. In `guard_writes`, a redirect replaces unless its operator is `>>` or `&>>` (`<>`, which opens the file for reading and writing in place, is treated as replacing, the fail-closed side, and is not tested); a write target named by a program replaces unless the program is `tee` with `-a` or `--append` (any short-option cluster holding `a`, as tee reads it), the program only changes metadata (`touch`, `chmod`, `chown`, `chgrp`), or the target is a source of `cp`, `install`, `rsync`, or `scp` (every positional but the last, or all of them with `-t`/`--target-directory`), which the program only reads. In `guard_edit`, a Write call replaces, and an Edit, MultiEdit, or NotebookEdit call does not. Every other protected path is unchanged: `replace` only matters for the decision log. Code run by an interpreter that names the decision log is unchanged (the text pattern already exempts it; the guard cannot tell an append from a replace there, and GRD-R34 lists no such form): that limit is filed at capture as DEC-GRD-06 (draft), not decided here. The reason names the file: `docs/decision-log.md` and what a person approves.

Files: add `tests/test_guard_decision_log.py` and the done story `backlog/GRD-guard/US-GRD-18-let-appends-to-the-decision-log-through.md`; change `tests/test_guard.py` (the two cases above); change `template/claude/hooks/guard.py` (the functions above and the docstring lines about the decision log); reinstall `.claude/hooks/guard.py` and `kitchen.lock` through `init.py update`; `CHANGELOG.md` (a change and a migration note); `guide/agents.md`, `template/CONTRIBUTING.md` (lines 41 and 65; reinstalled to `CONTRIBUTING.md`), `template/playbooks/deliver.md` (step 10: the paragraph saying the guard does not protect the decision log), and `template/claude/skills/deliver/SKILL.md` (the guard bullet), the last two reinstalled to `playbooks/deliver.md` and `.claude/skills/deliver/SKILL.md` through `init.py update`; `docs/decision-log.md` (the step-10 entry); the done tickets US-GRD-08 and US-GRD-09 (their replaced criteria crossed out as `(removed 2026-12-01, replaced by US-GRD-16)`, the one allowed edit); `replaces: [US-GRD-08/AC3, US-GRD-09/AC6]` added to this ticket's frontmatter at the claim, as the owner decided on 2026-11-26 ("A new definition retires a done ticket's criterion through replaces"). No data changes, no new interfaces, one new ask text.

Constrained by: no accepted ADR. DEC-GRD-04 (done, option (a), second part), US-GRD-08 and US-GRD-09 (done; their AC3 and AC6 are replaced here), US-GRD-14 (done, the same decision's first part), US-GRD-17 (done; a subagent's ask is denied, GRD-R36), US-DEF-33 (done).

## Gaps found

- Writes the guard does not list and cannot read go through: interpreter code naming the decision log, `awk -i inplace`, `sponge`, git pathspec magic (`git restore :/docs/decision-log.md`), `git checkout -f`, `git stash`. DEC-GRD-06 (draft) holds them.

## Decisions

- AC1 and AC2 already held, so with the owner's yes they moved to the new done adopted story US-GRD-18; US-GRD-16 keeps placeholders; US-GRD-08's AC3 and US-GRD-09's AC6 are crossed out as replaced by US-GRD-16. Log: How US-GRD-16 was delivered
- The writers that ask or do not for the decision log beyond GRD-R34's list (`<>` asks; `touch`, `chmod`, `chown`, `chgrp`, and a copy's source stay allowed), the sandbox reading, and the ask text. Log: How US-GRD-16 was delivered

## Platform changes

- None

## Test changes

None after the freeze. The freeze commit itself changed two cases of `tests/test_guard.py` that pin what US-GRD-16 replaces (`EDIT_ALLOW` no longer lists the decision log, which is checked with a Write call; `test_writes_resolve_against_the_call_cwd` expects an append from `docs/` to be allowed and a `>` to ask).

## Review report

Plan review (before the claim): CRITICAL 0, WARNING 3, SUGGESTION 2.
- WARNING, AC4/AC5: unlisted ask-or-allow choices were made while Decisions said "None" (a copy's source asks, `<>`, the new text). Done: a copy's source and the metadata writers stay allowed; `<>` is dropped from the tests and kept as a logged decision; Decisions names them.
- WARNING, Files: `template/playbooks/deliver.md` step 10 and the deliver skill still said the guard does not protect the decision log. Done: both added to the plan and updated, with `template/CONTRIBUTING.md` line 65.
- WARNING, Gaps: interpreter code that names the log still replaces it unasked. Done: filed as DEC-GRD-06.
- SUGGESTION, Test changes wording. Done: "None after the freeze", with the freeze commit's two changes named.
- SUGGESTION, more cases (`unlink`, `git rm`, `git mv`, `find -delete`, `bash -c`, `>&`, no lock). Done: added.

Tests review (before the freeze): CRITICAL 0, WARNING 2, SUGGESTION 3.
- WARNING, the reason must name the log even where another protected file is named (`mv … docs/old.md`, any call from inside `docs/`). Done: the destination is now unprotected, and the reason is asserted only for calls run from the project root.
- WARNING, the `-i.bak` forms of `sed` and `perl`. Done: added.
- SUGGESTION, a stale `US-GRD-16/AC1` in a comment. Done: US-GRD-18/AC1.
- SUGGESTION, absolute-path and `git` forms from inside `docs/`. Done: added.
- SUGGESTION, the sandbox test pins an unstated reading. Done: commented as intended and logged.

Also, `gate red` refused AC1 and AC2 (they already held). Done: with the owner's yes they moved to US-GRD-18 (see Decisions).

Final review (diff `origin/main...HEAD`): CRITICAL 0, WARNING 3, SUGGESTION 3.
- WARNING, interpreter code and in-place writers go through (`python3 -c`, `awk -i inplace`, `sponge`). Filed in DEC-GRD-06.
- WARNING, no decision-log entry yet (step 10). Done: "How US-GRD-16 was delivered".
- WARNING, git pathspec magic restores the log unasked. Filed in DEC-GRD-06.
- SUGGESTION, comment the last line of `read_only_operands`. Noted, not applied (the code stays as reviewed); logged.
- SUGGESTION, the reason text is asserted only from the project root. Noted; the comment in the tests explains it.
- SUGGESTION, `git checkout -f` and `git stash`. Filed in DEC-GRD-06.

Reviewed commit: e1b17f6fcc780e47b6c6cadb1e6d285371046ded
CRITICAL: 0, WARNING: 3, SUGGESTION: 3

## Checks

- `python3 scripts/deliver.py gate red US-GRD-16` before implementing: `PASS red: every live criterion of US-GRD-16 has a failing tagged test` (AC3 to AC5 failed, 49 subtests expected an ask and got an allow; none errored). It had first refused AC1 and AC2, which moved to US-GRD-18.
- `python3 scripts/deliver.py check`: `PASS check`, 400 passed in 107 s (the new file: 7 tests, OK).
- `python3 scripts/backlog_check.py`: exit 0.
- By hand, with `KITCHEN_GUARD_SANDBOX` unset: the installed `.claude/hooks/guard.py` asked for a Write call on `docs/decision-log.md` and for `rm docs/decision-log.md`, and let an Edit call and `echo x >> docs/decision-log.md` through. The installed guard matches `template/claude/hooks/guard.py` (`init.py update` ran, and its `doctor` printed `all checks passed`).
