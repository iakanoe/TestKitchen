# Delivery record: US-GRD-21

- Branch: `us-grd-21-fetch-and-pull-only-through-the-configured-remote`
- Ticket: US-GRD-21
- Change request: #85

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

US-GRD-21 Fetch and pull only through the configured remote (requirements GRD-R46, GRD-R43, GRD-R44, GRD-R47, CONF-R34). Status: `done` (set in this change request).

## Plan

All tests go in one new file, `tests/test_guard_configured_remote_fetch.py`, which drives the installed guard the way Claude Code does (a subprocess fed the PreToolUse JSON, in a throwaway project built by `tests/helpers/kitchen_project.py`, with the real `template/scripts/` and the guard from `template/claude/hooks/`). Each test runs with `remote` unset and with `remote: upstream` (`my.remote` for the prefix limit) and asserts the decision and, for a denial, the reason text. Test names carry the tag in the identifier form (`test_us_grd_21_ac1_…`).

| Criterion | Tests |
| --- | --- |
| US-GRD-21/AC1 | Allowed: with `remote: upstream`, `git fetch upstream && git merge upstream/main`, and the same with `git pull --ff-only upstream main`, in a call that also names a merge, goes through (the missing behavior today: the guard only knows `origin`). Denied, each appended to that same call, one by one: a shell (`bash -c`), a wrapper (`env`, `timeout`), an interpreter (`python3 -c`), `rg --pre`, `sort` and `sort -o`, `git -C`, `git merge -s`, `git log --output`, and `git fetch upstream --upload-pack=…` / `git pull upstream --upload-pack=…` / `--upload=…` (an abbreviation) / `--all` / `--depth=1`. Each denial is a `deny`, never an `ask`, and the same shapes are denied with `remote` unset. |
| US-GRD-21/AC2 | Allowed, with `remote` unset (`origin`) and with `remote: upstream`, in a call that names a merge (each call ends in `git merge <remote>/main`, so it names a merge without naming a push: a push to a configured remote other than `origin` is US-GRD-20's): `git fetch <remote>`, `git fetch <remote> main`, `git pull <remote> main`, several branches, `trunk` (a default branch other than `main`), `HEAD`, a branch that does not exist, `feature/a.b_c-d`; each option of the list (`-q`, `--quiet`, `-p`, `--prune`, `--tags`, `--ff-only`, `--no-rebase`) before the remote, between the words, and after the branches; the workflow's own block `git fetch <remote> && git merge <remote>/main`. Denied: bare `git fetch` and `git pull`, options only (`git fetch -q`), `origin` while `remote: upstream` (with and without a branch), `upstream` while the remote is unset, another remote, a branch word with `refs/`, `heads/`, `tags/`, `remotes/`, `origin/`, or `<remote>/` as a prefix, a leading `+`, `-`, or `.`, a refspec (`a:b`), a quoted wildcard (`'a*'`) and a quoted `'~'` (unquoted ones are denied earlier, by the plain-shell rule, with a different message), a word holding `@`, `=`, `+`, or `,` (`a@b`, `a=b`, `a+b`, `a,b`: plain shell characters the branch pattern refuses), a branch word that ends in a newline (`'main⏎'`, quoted, which `plain_commands` accepts and an end-anchored `match` would pass) and an empty word (`''`). The fetch and pull denials' help line reads `git push [-u] <remote> <branch>` with the configured name (`upstream`) and has no `git push [-u] origin` in it; with `remote` unset it reads `origin`. With `remote: my.remote`, `myXremote/x` is allowed and `my.remote/x` is denied. In a call that names neither a push nor a merge, every one of these shapes (bare, another remote, a prefix, `--upload-pack`, `git fetch --all`) goes through. |
| US-GRD-21/AC3 | For each way the project cannot load (an invalid `kitchen.yml`, an invalid `remote` such as `remote: -x`, a missing `kitchen.yml`, a missing `hosts.py`, a broken `kitchen_lib.py`, an unreadable `kitchen.lock`, a `CLAUDE_PROJECT_DIR` without the framework): a push, a merge, `git fetch origin`, `git pull origin main`, a bare `git fetch`, `git -C . fetch origin`, `git -c x=y pull`, `git --no-pager fetch`, `git --git-dir x fetch origin`, `git --git-dir=x fetch`, `git --work-tree x pull`, `git --namespace x fetch`, `git f'e'tch origin` (a subcommand split by quotes), the dashed `git-fetch` and `git-pull`, `env git fetch`, `x=1 git fetch`, and a `git fetch` or `git pull` inside `$(…)`, backticks, `sh -c`, `bash -c`, `eval`, `xargs`, `find -exec`, a heredoc and a pipe to a shell, a function body, `python3 -c`, a subshell, a group, and after a shell keyword (`if true; then git fetch origin; fi`, `for i in 1; do git pull; done`, `while git fetch; do :; done`, `! git fetch`), is denied with a message that names the load error ("do not load" and the error text), also when another rule would deny the call (`git push origin $x`, `git fetch --upload-pack=x .`, `git fe$()tch origin`, `git pu$()sh origin main`). Went through while the project does not load: `ls`, `git status`, `gh pr view 7`, `echo git fetch`, `echo git pull origin main`, `git log --grep=fetch`, `git log --grep=pull`, `git commit -m "fetch and pull"`, a Write call to `src/x.py`, an Edit of `docs/decision-log.md`; asked: an Edit of `docs/x.md` and `scripts/hosts.py`. Positive control once the project loads again: `git fetch origin`, `git pull origin main`, and `git -C . fetch origin` go through; a denied shape above that another rule denies or asks about keeps that rule's decision (`git fe$()tch origin` is denied by the run-time-word rule, `git -c x=y pull` asks). |

Files to add or change: `template/claude/hooks/guard.py` (`guard_fetch` and a branch pattern of its own for fetch and pull, the load check moved to the top of the push, merge, fetch, and pull path, a help line built from a remote name, comments and the module docstring); `tests/test_guard_configured_remote_fetch.py` (new); `CHANGELOG.md`; the installed root copies `.claude/hooks/guard.py` and `kitchen.lock` through `python3 init.py update`; `backlog/GRD-guard/US-GRD-02-…md` and `US-GRD-01-…md` (the two replaced criteria, step 10); the ticket; `docs/decision-log.md`.

Data changes: none. The guard reads `remote` from the loaded configuration (`k.cfg.remote`, CONF-R30); nothing is stored.

Interfaces: the guard hook (a PreToolUse call on a Bash command); no new command, option, or setting.

User-visible parts: the guard's denial texts. A fetch or pull denial in a call that names a push or a merge says it takes only the configured remote and branch names, and prints the help line with the configured remote's name (AC2). The help line of every other denial stays as it is: US-GRD-20/AC2 owns it, for all denials. The load-failure message now says pushes, merges, fetches, and pulls are refused until the project loads.

Constrained by: no accepted ADR (`docs/architecture/` holds only its README). Related DECs: DEC-CONF-04 (name of the git remote), done; no open DEC applies. Related tickets: US-CONF-19 (done, the `remote` key), US-GRD-20 (ready, blocked by this ticket: the push rule, the `git push` help text, the `remote.<remote>.push` check), SPK-DLV-07 (ready: lists the guard texts that still name `origin`).

Design notes (decided here, logged in step 10):

- The load check (`Kitchen.require`) moves to the start of the path for a call that names a push or a merge, and a new `names_fetch` finds a `git fetch` or `git pull` from the lexed commands (after git's global options, through wrappers, nested `$(…)`, `-c` scripts, `eval`, `xargs`, `find -exec`, and the dashed names), plus text a shell or interpreter runs. The program is read past the shell keywords the lexer leaves at the head of a command (`if`, `then`, `else`, `elif`, `while`, `until`, `do`, `!`, `{`); a `git fetch` word in `echo` or in a `--grep` value is data, so it is not a fetch. This makes AC3's denial name the load error before any other rule can deny.
- The help line becomes a function of a remote name (`plain_help(remote)`); only `guard_fetch`'s denials pass the configured remote (AC2), and `PLAIN_HELP`, which every other denial uses, is `plain_help("origin")`, unchanged. US-GRD-20/AC2 owns the help line of all other denials and gives them the configured name.
- Fetch and pull get their own branch pattern, built from the configured remote (`<remote>/` refused with the remote's characters escaped, so `myXremote/x` is not caught by `my.remote`). `BRANCH`, which `guard_push` uses, is not touched.
- The `git push` rules, `guard_push`'s `origin`, its denial text, and the `remote.origin.push` check stay as they are: US-GRD-20 owns them. Until it ships, with `remote: upstream` a push still needs `origin`; US-GRD-20 is blocked by this ticket.
- Boundary to log with US-GRD-20: until it ships, with `remote: upstream` a fetch or pull denial's help line tells the agent to run `git push [-u] upstream <branch>`, which `guard_push` still denies (it demands `origin`); the AC1 denials and the other denials keep `origin` in their help line. The help line of a fetch or pull denial names the configured remote only for AC2's own denials (bare, another remote, a refused branch word); the option denials are AC1's and keep the original line.
- The other texts that name `origin` (comments, the force-push ask, the `glab mr create --push` text) are SPK-DLV-07's.

## Gaps found

- None

## Decisions

- The load check runs first for every call that names a push, a merge, a fetch, or a pull, and `names_fetch` reads fetches and pulls from the lexed commands and the text a shell or interpreter runs (wrappers, keywords, both function forms, argument lists, the dashed names), so `echo git fetch` and `git log --grep=fetch` stay data; the `su -c` and `script -c` shapes are a known limit, not a gap. Log: US-GRD-21 the guard fetches and pulls only through the configured remote
- Branch words are matched with `fullmatch` (a trailing newline is refused) and prefixes are compared case-sensitively; only fetch and pull denials of the bare, other-remote, and branch-word kinds name the configured remote in their help line, and every other denial keeps `origin` there until US-GRD-20 (with `remote: upstream`, that help line names a push the guard still refuses until then). Log: US-GRD-21 the guard fetches and pulls only through the configured remote

## Platform changes

- None

## Test changes

`tests/test_guard_configured_remote_fetch_shapes.py` (new, after the freeze): two tests tagged US-GRD-21/AC3. The final review found a fetch in a `function f { … }` body and in an interpreter argument list (`subprocess.run(["git", "fetch"])`) that the load check did not find; both fail on the guard before the fix. The frozen file `tests/test_guard_configured_remote_fetch.py` did not change, and no criterion lost a tagged test.

## Review report

Plan review (`plan` mode), first run: CRITICAL 1, WARNING 3, SUGGESTION 2. CRITICAL (the plan changed the help line of every denial, which US-GRD-20/AC2 owns): taken; only the fetch and pull denials of AC2 name the configured remote, every other denial keeps `origin`, the plan says so and the decision log records the boundary. WARNING (the AC3 positive control was wrong as written): taken; it now names the shapes that go through once the project loads and says that another rule keeps its own decision for the rest. WARNING (the shared `BRANCH` constant): taken; fetch and pull get their own pattern and `BRANCH`, which `guard_push` uses, is untouched. WARNING (the finder misses shell keywords): taken; the program is read past `if`, `then`, `else`, `elif`, `while`, `until`, `do`, `!`, `{`, and the tests cover them. SUGGESTIONS (state what names a merge in the AC2 allowed calls; three more denied inputs): taken.

Plan review, second run: CRITICAL 0, WARNING 2, SUGGESTION 3. WARNING (a branch word ending in a newline needs `fullmatch`, plus an empty word): taken. WARNING (more global options and a quote-split subcommand for AC3): taken. SUGGESTIONS: the help-line window before US-GRD-20 is logged and in the changelog; the option denial is AC1's, so it keeps the original help line (logged); `gate red` at the freeze confirmed a failing tagged test for each of AC1, AC2, and AC3.

Tests review (`tests` mode): CRITICAL 0, WARNING 2, SUGGESTION 2. WARNING (no real git subcommand outside the list in AC1): taken; `git reset --hard`, `config`, `remote add`, `rebase`, `clean`, `tag`, `cherry-pick`, `revert` added before the freeze. WARNING (tests pin readings the ticket does not state): `git fe$()tch` was dropped from the load-error-first list; the wrapper, keyword, and run-time-word shapes stay under GRD-R43's "every push, merge, fetch, and pull" and the reading is in the decision log. SUGGESTIONS: two tests pass today and are regression guards, kept on purpose (other tests of AC2 and AC3 fail); short unlisted options (`-f`, `-j4`), `--tags=x`, and a wrong remote with an option in front were added; prefix case is not tested because the ticket is silent, and the decision log records that prefixes are case-sensitive. `gate red` reran and passed.

Diff review (`diff` mode), first run, on `ec72fb79d286f1154242ffc92854800ded45db26`: CRITICAL 2, WARNING 1, SUGGESTION 1. CRITICAL (a fetch in a `function f { … }` body is not found): taken; the keyword skip now also skips `function NAME`, and `coproc` is a keyword. CRITICAL (a fetch given as an argument list in a `python3 -c` one-liner is not found): taken; the text scan accepts any run of non-word characters between `git` and the subcommand, and the dashed name. Both are covered by the new test file and fail on the old guard. WARNING (the changelog and the docstring claimed more than the code did): fixed by the two fixes and the docstring now names the limit. SUGGESTION (the option denial's help line names `origin`): kept, AC1's denial; US-GRD-20/AC2 owns it.

Diff review, second run, on `6210826e40a10aa235d9e68fc87dcf0fe9197e98`: CRITICAL 0, WARNING 0, SUGGESTION 2. SUGGESTION (the option denial's help line): kept as above. SUGGESTION (record that `su -c` and `script -c` fetches are not found): recorded in the decision log as a known limit and in the docstring; not a gap, since US-GRD-02/AC6 does not list those places and the guard is no sandbox (`CONTRIBUTING.md`, section 2).

Reviewed commit: 6210826e40a10aa235d9e68fc87dcf0fe9197e98
CRITICAL: 0, WARNING: 0, SUGGESTION: 2

## Checks

`python3 scripts/deliver.py gate red US-GRD-21` before implementing: `PASS red: every live criterion of US-GRD-21 has a failing tagged test` (12 tests; 10 failed on the old guard, each on a decision the old guard gets wrong, no import errors or typos; the 2 that passed pin what must stay: a fetch or pull in a call that names neither a push nor a merge goes through, and the loaded project's own rules keep their decisions). `python3 scripts/deliver.py check` on the branch (the default branch merged, already up to date): `PASS check` (552 passed). `python3 scripts/backlog_check.py`: exit 0. `python3 init.py update --source .` refreshed `.claude/hooks/guard.py` and `kitchen.lock`, and `init.py doctor` passed all checks. By hand: in a fresh install into a temporary folder with `remote: upstream` added to `kitchen.yml`, the installed guard allowed `git fetch upstream main` followed by a merge of `upstream/main`, denied the same with `git fetch origin main` and with a bare `git fetch` (the message names `upstream`), allowed a bare `git fetch origin` in a call that names neither a push nor a merge and `echo git fetch`, and with `remote: -x` appended denied `git fetch origin` with the load error (`ConfigError … remote must be a git remote name`) while `ls` and `echo git fetch` went through.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
