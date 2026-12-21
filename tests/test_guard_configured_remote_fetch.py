"""Tests for US-GRD-21 (GRD-R43, GRD-R44, GRD-R46, GRD-R47, CONF-R34): fetch and pull only through the configured remote.

The guard keeps a call that names a push or a merge to the workflow's own programs (AC1),
lets `git fetch <remote> [<branch>...]` and `git pull <remote> [<branch>...]` through only
with the remote `kitchen.yml` names, and says `<remote>` instead of `origin` in their denials
(AC2), and denies every push, merge, fetch, and pull while the project's scripts or
`kitchen.yml` do not load (AC3).

Tests tagged `us_grd_21_ac1` check the programs, subcommands, and options a call that names
a push or a merge may run; `ac2` the fetch and pull source and branch words and the help
line; `ac3` the load failures. Each test runs the installed guard as Claude Code does (a
subprocess fed the PreToolUse JSON, in a throwaway project with the real scripts, with
`remote` unset and with `remote: upstream`), as tests/test_guard.py does.

The pushes of a configured remote other than `origin` are US-GRD-20's, so every call that
must go through here names a merge (`git merge <remote>/main`), not a push.

Run: python3 -m unittest tests.test_guard_configured_remote_fetch -v
"""
import json
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml  # noqa: E402
# Only functions and constants from test_guard, so the runner doesn't collect its classes twice.
from test_guard import B, SHA, guard_files, run_hook  # noqa: E402

LOAD_FAILURE = "do not load"
# The options a fetch or a pull may take in a call that names a push or a merge (GRD-R47).
OPTIONS = ["-q", "--quiet", "-p", "--prune", "--tags", "--ff-only", "--no-rebase"]


def project(remote=None, files=None, lock=True):
    """A project with the guard installed, the local branch B, and `remote` in kitchen.yml when given."""
    extra = {"remote": remote} if remote is not None else {}
    all_files = guard_files(lock)
    all_files.update(files or {})
    p = Project(files=all_files, kitchen=kitchen_yml(host="github", **extra))
    p.git("branch", "-f", B, "HEAD")
    return p


def decisions(p, commands, **kwargs):
    """[(command, (decision, reason))] for each command, run a few at a time (each is a subprocess)."""
    with ThreadPoolExecutor(max_workers=8) as pool:
        return list(zip(commands, pool.map(lambda c: run_hook(p, c, **kwargs), commands)))


class RemoteCase(unittest.TestCase):
    """Runs each check with `remote` unset (origin) and with `remote: upstream`."""

    REMOTES = [None, "upstream"]

    def projects(self):
        for remote in self.REMOTES:
            p = project(remote)
            self.addCleanup(p.close)
            yield remote or "origin", other(remote or "origin"), p

    def assertDecision(self, p, commands, expected, **kwargs):
        for command, (got, reason) in decisions(p, commands, **kwargs):
            with self.subTest(command=command):
                self.assertEqual(got, expected, f"{command!r}: {reason}")


def other(remote):
    """A remote that is not the configured one."""
    return "upstream" if remote == "origin" else "origin"


def merge_after(call, remote):
    """`call`, then a merge of the remote's default branch: a call that names a merge and no push."""
    return f"{call} && git merge {remote}/main"


class ProgramsAndOptionsTest(RemoteCase):
    """US-GRD-21/AC1: what else a call that names a push or a merge may run."""

    OUTSIDE = [
        "bash -c 'true'", "env true", "timeout 5 true", "python3 -c 'pass'", "rg --pre sh x file", "sort",
        "sort -o /tmp/s.txt /tmp/t.txt", "git -C . status", "git merge -s evil {r}/main", "git log --output=x",
        # A git subcommand outside the list, not only an option of a listed one.
        "git reset --hard", "git config user.name x", "git remote add x y", "git rebase main", "git clean -fd",
        "git tag v1", "git cherry-pick HEAD", "git revert HEAD",
        "git fetch {r} --upload-pack=x", "git pull {r} --upload-pack=x", "git fetch {r} --upload=x",
        "git fetch {r} --all", "git pull {r} --depth=1", "git fetch -f {r} main", "git fetch -j4 {r}",
        "git fetch {r} --tags=x", "git pull -r {r} main",
    ]

    def test_us_grd_21_ac1_the_workflow_programs_go_through_with_the_configured_remote(self):
        for r, _, p in self.projects():
            self.assertDecision(p, [merge_after(f"git fetch {r}", r), merge_after(f"git pull --ff-only {r} main", r),
                                    f"git fetch {r} && git merge {r}/main && python3 scripts/backlog_check.py"],
                                "allow")

    def test_us_grd_21_ac1_a_program_subcommand_or_option_outside_the_list_is_denied(self):
        for r, _, p in self.projects():
            # The shapes are denied for what they are, not for the remote: the same call without them goes through.
            self.assertDecision(p, [merge_after(f"git fetch {r}", r)], "allow")
            self.assertDecision(p, [f"git fetch {r} && git merge {r}/main && {x.format(r=r)}" for x in self.OUTSIDE],
                                "deny")


class FetchAndPullTest(RemoteCase):
    """US-GRD-21/AC2: git fetch and git pull take the configured remote, then branch names."""

    def allowed(self, r):
        words = [f"git fetch {r}", f"git fetch {r} main", f"git pull {r} main", f"git fetch {r} main trunk",
                 f"git fetch {r} feature/a.b_c-d v1.2 1abc", f"git fetch {r} HEAD", f"git pull {r} trunk",
                 f"git fetch {r} no-such-branch", f"git fetch {r} originx/y {r}x/y origin2/z",
                 f"git fetch -q --quiet -p --prune --tags --ff-only --no-rebase {r} main"]
        for opt in OPTIONS:
            words += [f"git fetch {opt} {r} main", f"git pull {r} {opt} main", f"git fetch {r} main {opt}",
                      f"git pull {opt} {r}"]
        return [merge_after(w, r) for w in words]

    def denied(self, r):
        o = other(r)
        # Quoted where the shell would otherwise expand or split the word, so the rule reads it.
        words = ["git fetch", "git pull", "git fetch -q", "git pull --ff-only", "git fetch --prune --tags",
                 f"git fetch {o}", f"git fetch {o} main", f"git pull {o} main", f"git fetch -q {o} main",
                 "git fetch elsewhere main",
                 "git fetch .", f"git fetch {o} {r}/main",
                 f"git fetch {r} refs/heads/main", f"git fetch {r} heads/main", f"git fetch {r} tags/v1",
                 f"git fetch {r} remotes/{r}/main", f"git fetch {r} origin/main", f"git pull {r} {r}/main",
                 f"git fetch {r} main {r}/main", f"git fetch {r} +main", f"git fetch {r} .main",
                 f"git fetch {r} a:b", f"git fetch {r} main:main", f"git fetch {r} 'a*'", f"git fetch {r} '~'",
                 f"git fetch {r} a@b", f"git fetch {r} a=b", f"git fetch {r} a+b", f"git fetch {r} a,b",
                 f"git fetch {r} 'main\n'", f"git fetch {r} ''", f"git pull {r} ''"]
        return [merge_after(w, r) for w in words]

    def test_us_grd_21_ac2_the_configured_remote_and_branch_names_go_through(self):
        for r, _, p in self.projects():
            self.assertDecision(p, self.allowed(r), "allow")

    def test_us_grd_21_ac2_a_bare_fetch_another_remote_or_a_refused_branch_word_is_denied(self):
        for r, _, p in self.projects():
            self.assertDecision(p, self.denied(r), "deny")

    def test_us_grd_21_ac2_the_denial_help_line_names_the_configured_remote(self):
        for r, _, p in self.projects():
            for command, (got, reason) in decisions(p, self.denied(r)):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertIn(f"`git push [-u] {r} <branch>`", reason)
                    if r != "origin":
                        self.assertNotIn("push [-u] origin", reason)

    def test_us_grd_21_ac2_a_remote_name_with_a_dot_is_not_a_pattern_in_the_prefix_rule(self):
        p = project("my.remote")
        self.addCleanup(p.close)
        self.assertDecision(p, [merge_after("git fetch my.remote myXremote/x", "my.remote"),
                                merge_after("git pull my.remote myXremote/x main", "my.remote")], "allow")
        self.assertDecision(p, [merge_after("git fetch my.remote my.remote/x", "my.remote"),
                                merge_after("git fetch my.remote main my.remote/x", "my.remote")], "deny")

    def test_us_grd_21_ac2_a_call_that_names_neither_a_push_nor_a_merge_may_fetch_and_pull_any_way(self):
        calls = ["git fetch", "git pull", "git fetch elsewhere main", "git fetch origin refs/heads/main",
                 "git fetch upstream origin/main", "git fetch --all", "git pull --rebase", "git pull origin/main",
                 "git fetch --upload-pack=x ."]
        for _, _, p in self.projects():
            self.assertDecision(p, calls, "allow")


# Ways the project cannot load, each with the text its load error shows.
def invalid_kitchen_yml(p):
    p.write("kitchen.yml", "colour: red\n", append=True, add=False)


def invalid_remote(p):
    p.write("kitchen.yml", "remote: -x\n", append=True, add=False)


def missing_kitchen_yml(p):
    (p.root / "kitchen.yml").unlink()


def missing_script(p):
    (p.root / "scripts" / "hosts.py").unlink()


def broken_script(p):
    p.write("scripts/kitchen_lib.py", "def broken(:\n", add=False)


def unreadable_lock(p):
    p.write("kitchen.lock", "{not json", add=False)


FAILURES = [("an invalid kitchen.yml", invalid_kitchen_yml, "unknown key `colour`"),
            ("an invalid remote", invalid_remote, "`remote`"),
            ("a missing kitchen.yml", missing_kitchen_yml, "not found"),
            ("a missing script", missing_script, "No module named 'hosts'"),
            ("a broken script", broken_script, "SyntaxError"),
            ("an unreadable kitchen.lock", unreadable_lock, "kitchen.lock")]

# Fetches and pulls found where a push or a merge is found (US-GRD-02/AC6), after git's global options,
# and under the dashed names.
FETCHES = [
    "git fetch origin", "git pull origin main", "git fetch", "git pull", "git fetch -q origin main",
    "git -C . fetch origin", "git -c x=y pull", "git --no-pager fetch", "git --git-dir x fetch origin",
    "git --git-dir=x fetch", "git --work-tree x pull", "git --namespace x fetch", "git f'e'tch origin",
    "git-fetch origin", "git-pull origin main", "/usr/lib/git-core/git-fetch origin",
    "env git fetch", "x=1 git fetch", "time git fetch", "timeout 5 git pull",
    "echo $(git fetch origin)", "echo `git fetch origin`", "sh -c 'git fetch origin'", "bash -c 'git pull origin main'",
    "eval 'git fetch origin'", "eval git fetch origin", "echo origin | xargs git fetch",
    "find . -maxdepth 0 -exec git fetch origin \\;",
    "echo 'git fetch origin' | bash", "bash <<'EOF'\ngit fetch origin\nEOF", "bash <<< 'git pull'",
    "f() { git fetch origin; }; f", "( git fetch origin )", "{ git pull origin main; }",
    "python3 -c \"import os; os.system('git fetch origin')\"",
    "if true; then git fetch origin; fi", "for i in 1; do git pull; done", "while git fetch; do :; done",
    "! git fetch", "git status && git fetch origin", "ls; git pull origin main",
]
# Calls another rule would deny or ask about anyway: the load error still comes first.
ALSO_DENIED = ["git push origin $x", "git fetch --upload-pack=x .", "git pu$()sh origin main",
               "git push origin main && git fetch", f"git push origin {B} | sh"]
PUSH_AND_MERGE = [f"git push origin {B}", f"gh pr merge 7 --merge --match-head-commit {SHA}"]
# One of each kind, for the failures that are not the main one.
SAMPLE = PUSH_AND_MERGE + ["git fetch origin", "git pull origin main", "git fetch", "git -C . fetch origin",
                           "git-fetch origin", "sh -c 'git fetch origin'", "if true; then git fetch origin; fi"]
# Neither a fetch nor a pull, and no push or merge: they go through even when the project does not load.
GOES_THROUGH = ["ls", "git status", "gh pr view 7", "echo git fetch", "echo git pull origin main", "echo fetch",
                "git log --grep=fetch", "git log --grep=pull", "git commit -m \"fetch and pull\"",
                "git log --oneline origin/main..HEAD"]


class LoadFailureTest(unittest.TestCase):
    """US-GRD-21/AC3: while the project does not load, every push, merge, fetch, and pull is denied with the load error."""

    def broken(self, how):
        p = project()
        self.addCleanup(p.close)
        how(p)
        return p

    def assertLoadError(self, p, commands, why, **kwargs):
        for command, (got, reason) in decisions(p, commands, **kwargs):
            with self.subTest(command=command):
                self.assertEqual(got, "deny", reason)
                self.assertIn(LOAD_FAILURE, reason)
                self.assertIn(why, reason)

    def assertOrdinaryWorkGoesOn(self, p):
        for command, (got, reason) in decisions(p, GOES_THROUGH):
            with self.subTest(command=command):
                self.assertEqual((got, reason), ("allow", ""))
        for path, tool, expected in ((p.root / "src" / "x.py", "Write", "allow"),
                                     (p.root / "docs" / "decision-log.md", "Edit", "allow"),
                                     (p.root / "docs" / "x.md", "Edit", "ask"),
                                     (p.root / "scripts" / "hosts.py", "Edit", "ask")):
            with self.subTest(path=path.name, tool=tool):
                self.assertEqual(run_hook(p, str(path), tool)[0], expected)

    def test_us_grd_21_ac3_every_push_merge_fetch_and_pull_is_denied_when_kitchen_yml_is_invalid(self):
        p = self.broken(invalid_kitchen_yml)
        self.assertLoadError(p, PUSH_AND_MERGE + FETCHES, "unknown key `colour`")
        self.assertOrdinaryWorkGoesOn(p)

    def test_us_grd_21_ac3_the_load_error_comes_before_any_other_denial(self):
        p = self.broken(invalid_kitchen_yml)
        self.assertLoadError(p, ALSO_DENIED, "unknown key `colour`")

    def test_us_grd_21_ac3_each_kind_of_load_failure_denies_pushes_merges_fetches_and_pulls(self):
        for name, how, why in FAILURES:
            with self.subTest(failure=name):
                p = self.broken(how)
                self.assertLoadError(p, SAMPLE, why)
                self.assertOrdinaryWorkGoesOn(p)

    def test_us_grd_21_ac3_a_project_dir_without_the_framework_denies_pushes_merges_fetches_and_pulls(self):
        p = project()
        self.addCleanup(p.close)
        empty = p.tmp / "empty"
        empty.mkdir()
        for command in SAMPLE:
            with self.subTest(command=command):
                env = p.env()
                env["CLAUDE_PROJECT_DIR"] = str(empty)
                r = subprocess.run([sys.executable, str(p.root / ".claude" / "hooks" / "guard.py")],
                                   input=json.dumps({"tool_name": "Bash", "tool_input": {"command": command},
                                                     "cwd": str(p.root)}),
                                   capture_output=True, text=True, env=env)
                # No output is the guard letting the call through; a crash is no decision either.
                self.assertEqual((r.returncode, r.stderr.strip()), (0, ""))
                out = json.loads(r.stdout or "{}").get("hookSpecificOutput", {})
                self.assertEqual(out.get("permissionDecision", "allow"), "deny")
                self.assertIn(LOAD_FAILURE, out.get("permissionDecisionReason", ""))

    def test_us_grd_21_ac3_once_the_project_loads_the_same_fetches_and_pulls_follow_their_own_rules(self):
        p = project()
        self.addCleanup(p.close)
        for command in ("git fetch origin", "git pull origin main", "git -C . fetch origin", "git fetch"):
            with self.subTest(command=command):
                got, reason = run_hook(p, command)
                self.assertEqual((got, reason), ("allow", ""))
        # Another rule's decision is kept, and it is not the load error's.
        for command, expected in (("git fe$()tch origin", "deny"), ("git -c x=y pull", "ask")):
            with self.subTest(command=command):
                got, reason = run_hook(p, command)
                self.assertEqual(got, expected, reason)
                self.assertNotIn(LOAD_FAILURE, reason)


if __name__ == "__main__":
    unittest.main()
