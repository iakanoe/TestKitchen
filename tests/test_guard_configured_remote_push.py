"""Tests for US-GRD-20 (GRD-R39, GRD-R42, GRD-R44, GRD-R46, CONF-R34): push only through the configured remote.

The guard lets `git push [-u|--set-upstream] <remote> <branch>` through, with `-n`, `--dry-run`,
`-q`, `--quiet`, `-v`, and `--verbose` in any position; denies every other shape and names
`<remote>` instead of `origin` in the push denial and in the help line of every denial; denies
every push while `remote.<remote>.push` or `remote.<remote>.mirror` is set, for the configured
remote only (US-GRD-20/AC3); and lets the workflow's own command blocks through (US-GRD-20/AC4).
`<remote>` is the `remote` of `kitchen.yml` (CONF-R30), `origin` when it is not set.

US-GRD-23 replaced US-GRD-20's first two criteria (the push shapes that go through, and the ones
that are denied) with AC5 and AC6, which add the release-tag push; the tests that proved the old
two moved here under the new tags, with their assertions unchanged. The tag push itself is tested
in tests/test_guard_release_tag_push.py.

Tests tagged `us_grd_23_ac5` and `us_grd_23_ac6` check those criteria, and `us_grd_20_ac3` and
`us_grd_20_ac4` the two that stay. Each test runs the installed guard as Claude
Code does (a subprocess fed the PreToolUse JSON, in a throwaway project with the real scripts,
as tests/test_guard.py does), with `remote` unset (which proves the default) and with
`remote: upstream` (which proves the setting). One test tagged `us_grd_03_ac5` checks that a
forced push still asks through the configured remote, because the push rule is rewritten around
the remote and US-GRD-03/AC5 stays live.

Run: python3 -m unittest tests.test_guard_configured_remote_push -v
"""
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# Only functions and constants from the other test files, so the runner doesn't collect their classes twice.
from test_guard import B, SHA, run_hook  # noqa: E402
from test_guard_configured_remote_fetch import decisions, invalid_kitchen_yml, other, project  # noqa: E402

# The options a push may take, in any position (GRD-R46).
OPTIONS = ["-n", "--dry-run", "-q", "--quiet", "-v", "--verbose"]
LOAD_FAILURE = "do not load"


def add_remote(p, name):
    """A bare repository as the git remote `name`, holding `main` and fetched, unless the project has it."""
    if name in p.git("remote").split():
        return
    bare = p.tmp / f"{name}.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True, env=p.env())
    p.git("remote", "add", name, str(bare))
    p.git("push", "-q", name, "main")
    p.git("fetch", "-q", name)


def point_head(p, remote, branch):
    """Make `<remote>/HEAD` point to `<remote>/<branch>`, as a clone of a repository whose default branch is `branch` does."""
    add_remote(p, remote)
    p.git("branch", "-f", branch, "HEAD")
    p.git("push", "-q", remote, branch)
    p.git("fetch", "-q", remote)
    p.git("symbolic-ref", f"refs/remotes/{remote}/HEAD", f"refs/remotes/{remote}/{branch}")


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


class AllowedPushTest(RemoteCase):
    """US-GRD-23/AC5: the push shapes that go through."""

    def allowed(self, r):
        calls = [f"git push {r} {B}", f"git push -u {r} {B}", f"git push --set-upstream {r} {B}"]
        for opt in OPTIONS:
            calls += [f"git push {opt} {r} {B}", f"git push {r} {opt} {B}", f"git push {r} {B} {opt}",
                      f"git push -u {opt} {r} {B}", f"git push --set-upstream {r} {B} {opt}"]
        calls += [f"git push -u -n -q -v {r} {B}", f"git push --set-upstream --dry-run --quiet --verbose {r} {B}",
                  f"git commit -m \"fix: push the branch, don't merge\" && git push {r} {B}"]
        return calls

    def test_us_grd_23_ac5_a_push_of_a_local_branch_to_the_configured_remote_goes_through(self):
        for r, _, p in self.projects():
            self.assertDecision(p, self.allowed(r), "allow")

    def test_us_grd_23_ac5_the_same_push_goes_through_from_a_subfolder(self):
        for r, _, p in self.projects():
            (p.root / "src").mkdir()
            self.assertDecision(p, self.allowed(r), "allow", cwd=p.root / "src")

    def test_us_grd_23_ac6_the_same_shapes_naming_the_other_remote_are_denied(self):
        for r, o, p in self.projects():
            self.assertDecision(p, [c.replace(f" {r} ", f" {o} ") for c in self.allowed(r)[:12]], "deny")


class DeniedPushTest(RemoteCase):
    """US-GRD-23/AC6: the push shapes that are denied, and the remote their messages name."""

    LOCAL_PREFIXES = ["refs", "heads", "tags", "remotes", "origin"]

    def denied(self, r, o):
        return [
            # The default branch, in any case, forced or not.
            f"git push {r} main", f"git push {r} MAIN", f"git push {r} +main", f"git push -u {r} Main",
            # A refspec, a wildcard, HEAD, and a branch that is not a local branch.
            f"git push {r} feature:main", f"git push {r} HEAD:refs/heads/main", f"git push {r} :main",
            f"git push {r} :", f"git push {r} 'a*'", f"git push {r} 'refs/heads/*:refs/heads/*'",
            f"git push {r} HEAD", f"git push {r} no-such-branch-here", f"git push {r} {B}:{B}",
            # The prefixes that reach another ref, none of them a local branch that does not exist.
            f"git push {r} refs/heads/{B}", f"git push {r} heads/{B}", f"git push {r} tags/v1",
            f"git push {r} remotes/{r}/main", f"git push {r} origin/main", f"git push {r} {r}/{B}",
            # A branch that exists locally under each prefix is refused for the prefix.
            *[f"git push {r} {prefix}/lb" for prefix in self.prefixes(r)],
            # The other remote: `origin` too, when the configured one is `upstream`.
            f"git push {o} {B}", f"git push -u {o} {B}", f"git push --set-upstream {o} {B}",
            f"git push elsewhere {B}", f"git push . {B}",
            # Several branches, no branch, no remote.
            f"git push {r} {B} main", f"git push {r} {B} {B}", f"git push {r}", "git push", f"git push -u {r}",
            f"git push {B}",
            # Other options.
            f"git push --all {r}", f"git push {r} --all", f"git push --mirror {r}", f"git push --no-verify {r} {B}",
            f"git push --follow-tags {r} {B}", f"git push --delete {r} {B}", f"git push --tags {r}",
            f"git push --receive-pack=x {r} {B}", f"git push -o x {r} {B}", f"git push --repo={r} {r} {B}",
            f"git push --dry {r} {B}",
        ]

    def prefixes(self, r):
        """The prefixes the rule refuses, once each: `origin` is also `<remote>` when `remote` is unset."""
        return list(dict.fromkeys([*self.LOCAL_PREFIXES, r]))

    def make(self, remote):
        p = project(remote)
        self.addCleanup(p.close)
        for prefix in self.prefixes(remote or "origin"):
            p.git("branch", f"{prefix}/lb", "HEAD")
        return p

    def test_us_grd_23_ac6_every_other_shape_is_denied(self):
        for remote in self.REMOTES:
            r = remote or "origin"
            self.assertDecision(self.make(remote), self.denied(r, other(r)), "deny")

    def test_us_grd_23_ac6_the_default_branch_detected_from_the_remote_is_never_pushed_and_is_named(self):
        for remote in self.REMOTES:
            r = remote or "origin"
            p = self.make(remote)
            point_head(p, r, "trunk")
            for command, (got, reason) in decisions(p, [f"git push {r} trunk", f"git push {r} TRUNK",
                                                        f"git push -u {r} +trunk", f"git push {r} Trunk"]):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertIn("default branch (trunk)", reason)
            # `main` is an ordinary branch now.
            self.assertEqual(run_hook(p, f"git push {r} main"), ("allow", ""))

    def test_us_grd_23_ac6_the_default_branch_is_named_when_it_is_main(self):
        for r, _, p in self.projects():
            got, reason = run_hook(p, f"git push {r} main")
            self.assertEqual(got, "deny", reason)
            self.assertIn("default branch (main)", reason)

    def test_us_grd_23_ac6_the_push_denial_names_the_configured_remote(self):
        for remote in self.REMOTES:
            r = remote or "origin"
            p = self.make(remote)
            for command, (got, reason) in decisions(p, self.denied(r, other(r))):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "deny", reason)
                    if r != "origin" and "origin" not in command:
                        self.assertNotIn("origin", reason)
            # The denials of a shape that names no branch or the wrong remote say how to push.
            for command in (f"git push {r}", "git push", f"git push {other(r)} {B}", f"git push {r} {B} main"):
                with self.subTest(remote=r, command=command):
                    reason = run_hook(p, command)[1]
                    self.assertIn(f"git push [-u] {r} <branch>", reason)

    def test_us_grd_23_ac6_a_dotted_remote_name_is_not_a_pattern_in_the_prefix_rule(self):
        p = project("my.remote")
        self.addCleanup(p.close)
        p.git("branch", "myXremote/x", "HEAD")
        p.git("branch", "my.remote/x", "HEAD")
        self.assertEqual(run_hook(p, "git push my.remote myXremote/x"), ("allow", ""))
        got, reason = run_hook(p, "git push my.remote my.remote/x")
        self.assertEqual(got, "deny", reason)
        self.assertIn("git push [-u] my.remote <branch>", reason)


class HelpLineTest(RemoteCase):
    """US-GRD-23/AC6: the help line printed with every denial names the configured remote."""

    def kinds(self, r):
        return [
            f"git push {r} {B}\r", f"git push {r} {B} 'x", f"git push {r} {B} $x", f"git push {r} {B} > out.txt",
            f"git push {r} {B} && bash -c true", f"git push {r} {B} && git reset --hard",
            f"git push {r} {B} && git -C . status", f"git push {r} {B} && gh repo view",
            f"git push {r} {B} && gh pr checkout 7", "git pu$()sh x y", "g$()it push x y", "gh pr mer$()ge 7",
            f"git push --no-verify {r} {B}", f"git fetch && git push {r} {B}",
            f"gh pr merge 7 --merge --match-head-commit {SHA} --admin",
            f"gh pr merge {B} --merge --match-head-commit {SHA}",
        ]

    def test_us_grd_23_ac6_every_denial_of_a_call_that_names_a_push_or_a_merge_names_the_configured_remote(self):
        for r, _, p in self.projects():
            for command, (got, reason) in decisions(p, self.kinds(r)):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertIn(f"`git push [-u] {r} <branch>`", reason)
                    if r != "origin":
                        self.assertNotIn("push [-u] origin", reason)

    def test_us_grd_23_ac6_a_denial_of_a_git_alias_that_pushes_names_the_configured_remote(self):
        for r, _, p in self.projects():
            p.git("config", "alias.p", "push")
            got, reason = run_hook(p, f"git p {r} {B}")
            self.assertEqual(got, "deny", reason)
            self.assertIn(f"`git push [-u] {r} <branch>`", reason)

    def test_us_grd_23_ac6_the_help_line_keeps_origin_when_the_guard_cannot_know_the_remote(self):
        p = project("upstream")
        self.addCleanup(p.close)
        p.git("config", "alias.p", "push")
        invalid_kitchen_yml(p)
        # The alias call names no push, so the load error does not come first; the guard cannot read `remote`.
        got, reason = run_hook(p, f"git p upstream {B}")
        self.assertEqual(got, "deny", reason)
        self.assertIn("`git push [-u] origin <branch>`", reason)
        # A call that names a push is denied with the load error.
        got, reason = run_hook(p, f"git push upstream {B}")
        self.assertEqual(got, "deny", reason)
        self.assertIn(LOAD_FAILURE, reason)


class PushSettingTest(RemoteCase):
    """US-GRD-20/AC3: remote.<remote>.push and remote.<remote>.mirror deny every push, for the configured remote only."""

    SETTINGS = [("push", "HEAD:refs/heads/main"), ("mirror", "true")]

    def pushes(self, r):
        return [f"git push {r} {B}", f"git push -u {r} {B}", f"git push --dry-run {r} {B}"]

    def test_us_grd_20_ac3_the_setting_on_the_configured_remote_denies_every_push_until_it_is_removed(self):
        for r, _, p in self.projects():
            for name, value in self.SETTINGS:
                key = f"remote.{r}.{name}"
                with self.subTest(key=key):
                    p.git("config", key, value)
                    for command, (got, reason) in decisions(p, self.pushes(r)):
                        self.assertEqual(got, "deny", f"{command!r}: {reason}")
                        self.assertIn(key, reason)
                        if r != "origin":
                            self.assertNotIn("remote.origin", reason)
                    p.git("config", "--unset", key)
                    self.assertDecision(p, self.pushes(r), "allow")

    def test_us_grd_20_ac3_the_same_setting_on_another_remote_denies_nothing(self):
        for r, o, p in self.projects():
            for name, value in self.SETTINGS:
                with self.subTest(setting=f"remote.{o}.{name}"):
                    p.git("config", f"remote.{o}.{name}", value)
                    self.assertDecision(p, self.pushes(r), "allow")
                    p.git("config", "--unset", f"remote.{o}.{name}")

    def test_us_grd_20_ac3_a_remote_name_with_a_dot_is_not_a_pattern_in_the_setting(self):
        p = project("my.remote")
        self.addCleanup(p.close)
        p.git("config", "remote.myXremote.push", "HEAD:refs/heads/main")
        self.assertDecision(p, self.pushes("my.remote"), "allow")
        p.git("config", "remote.my.remote.push", "HEAD:refs/heads/main")
        for command, (got, reason) in decisions(p, self.pushes("my.remote")):
            with self.subTest(command=command):
                self.assertEqual(got, "deny", reason)
                self.assertIn("remote.my.remote.push", reason)

    def test_us_grd_20_ac3_a_setting_of_a_remote_with_a_longer_name_or_of_another_key_denies_nothing(self):
        # `remote.upstream2.push` is another remote's setting, as `remote.upstream.pushurl` is another key.
        p = project("upstream")
        self.addCleanup(p.close)
        p.git("config", "remote.upstream2.push", "HEAD:refs/heads/main")
        p.git("config", "remote.upstream.pushurl", "https://example.invalid/x.git")
        self.assertDecision(p, self.pushes("upstream"), "allow")


class ForcedPushTest(RemoteCase):
    """US-GRD-03/AC5 stays live: the rewritten push rule still asks about a forced push."""

    def test_us_grd_03_ac5_a_forced_push_through_the_configured_remote_asks(self):
        for r, _, p in self.projects():
            self.assertDecision(p, [f"git push -f {r} {B}", f"git push --force {r} {B}",
                                    f"git push --force-with-lease {r} {B}", f"git push {r} +{B}",
                                    f"git push -u --force {r} {B}"], "ask")
            self.assertDecision(p, [f"git push -f {r} main", f"git push {r} +main"], "deny")


class WorkflowBlocksTest(RemoteCase):
    """US-GRD-20/AC4: the workflow's command blocks, written with <remote> for the configured remote."""

    def blocks(self, r):
        return [
            # Step 1: start from the up-to-date default branch.
            f"git switch main\ngit pull --ff-only {r} main\ngit switch -c us-pay-03-x\n"
            "python3 scripts/deliver.py context US-PAY-03",
            # Step 5: claim, push, and open the draft change request (GitHub and GitLab).
            f"git add backlog\ngit commit -m \"chore: start US-PAY-03\"\ngit push -u {r} {B}",
            f"# set status: in-progress in the ticket file, then:\ngit add backlog/ && git commit -m \"chore: start US-PAY-01\"\n"
            f"git push -u {r} {B}\ngh pr create --draft --base main --head {B} --title \"feat: US-PAY-01 title\" "
            "--body-file body.md",
            f"git push -u {r} {B}\nglab mr create --draft --source-branch {B} --target-branch main "
            "--title \"feat: US-PAY-01 title\" --description-file body.md --yes",
            # Step 8: bring in the default branch.
            f"git fetch {r}\ngit merge {r}/main", f"git fetch {r} && git merge {r}/main",
            f"git fetch {r} && git merge {r}/main   # resolve conflicts before pushing",
            # Step 11: the record, the checks, the push, and the description.
            f"python3 scripts/deliver.py record --body-file=/tmp/body.md --branch={B} --cr=5\ngit add backlog\n"
            "git commit -m \"docs: delivery record\"\npython3 scripts/backlog_check.py --pr-body=/tmp/body.md\n"
            f"python3 scripts/deliver.py gate pr --body-file=/tmp/body.md --branch={B}\ngit push {r} {B}",
            f"git push {r} {B} && gh pr edit 5 --body-file body.md && gh pr ready 5",
            f"git push {r} {B} && glab mr update 7 --description-file body.md --yes && glab mr update 7 --ready --yes",
            f"python3 scripts/deliver.py gate pr --body-file=/tmp/body.md --branch={B} --base=$(git merge-base {r}/main HEAD)",
            # Steps 12 and 13: the checks, the merge command, and the pull after the merge.
            f"gh pr checks 5 --watch --fail-fast && git push {r} {B}", "gh pr checks 5",
            f"git push {r} {B} && glab mr view 7 --output json --jq .head_pipeline.status",
            f"git switch main\ngit pull --ff-only {r} main",
            f"git fetch -q {r} main && git push {r} {B}",
        ]

    def test_us_grd_20_ac4_the_workflows_command_blocks_go_through(self):
        for r, _, p in self.projects():
            self.assertDecision(p, self.blocks(r), "allow")


if __name__ == "__main__":
    unittest.main()
