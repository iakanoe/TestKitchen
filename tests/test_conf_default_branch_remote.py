"""US-CONF-20: the default branch is looked up on the configured remote.

`kitchen_lib.default_branch(root)` (CONF-R33) returns the branch `<remote>/HEAD` points to
when it is set; otherwise `main` when it exists as a remote-tracking branch of `<remote>` or
as a local branch; otherwise `master` likewise; otherwise `main`. `<remote>` is the `remote`
setting of kitchen.yml (CONF-R30, default `origin`).

Every case builds a throwaway repository with refs set by hand (no network), and AC1 to AC4
run twice: with `remote` unset (the remote is `origin`, which proves the default) and with
`remote: upstream` (which proves the setting). Tests tagged `us_conf_20_acN` check criterion N.
What the lookup does with an invalid kitchen.yml is not specified by any criterion, so it is
not tested here (it is recorded as a gap in the change request); a missing kitchen.yml means
`origin` (the ticket's note), tested under AC1.

Run: python3 -m unittest discover -s tests -p 'test_conf_default_branch_remote.py'
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import SCRIPTS, Project, kitchen_yml  # noqa: E402

# Import the scripts under test without writing __pycache__ into template/ (init copies that folder).
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))
import kitchen_lib as kl  # noqa: E402

# The remote under test: None leaves `remote` out of kitchen.yml (so it is `origin`).
REMOTES = (None, "upstream")


def repo(remote, local="dev", files=None):
    """A git project whose only local branch is `local` and that has no remote-tracking refs.

    `remote` is written to kitchen.yml (None: left out). Refs are then added by the test.
    """
    keys = {"remote": remote} if remote else {}
    p = Project(kitchen=kitchen_yml(**keys), origin=False, files=files)
    if local != "main":
        p.git("branch", "-m", "main", local)
    return p


def tracking(p, remote, branch):
    """Create `refs/remotes/<remote>/<branch>` at HEAD, as a fetch would."""
    p.git("update-ref", f"refs/remotes/{remote}/{branch}", "HEAD")


def point_head(p, remote, branch):
    """Make `<remote>/HEAD` point to `<remote>/<branch>`, as `git remote set-head` does."""
    tracking(p, remote, branch)
    p.git("symbolic-ref", f"refs/remotes/{remote}/HEAD", f"refs/remotes/{remote}/{branch}")


class ForEachRemote(unittest.TestCase):
    """Runs a case body once per remote setting; `self.remote` is the name the refs live under."""

    def each_remote(self, case, **kw):
        for setting in REMOTES:
            with self.subTest(remote=setting or "unset"):
                p = repo(setting, **kw)
                self.addCleanup(p.close)
                case(p, setting or "origin")


class HeadOfTheRemoteTest(ForEachRemote):
    """US-CONF-20/AC1: `<remote>/HEAD` decides."""

    def test_us_conf_20_ac1_the_branch_the_remote_head_points_to_wins(self):
        def case(p, remote):
            point_head(p, remote, "trunk")
            # `main` is everywhere, and still loses to HEAD.
            tracking(p, remote, "main")
            p.git("branch", "main")
            self.assertEqual(kl.default_branch(p.root), "trunk")
        self.each_remote(case)

    def test_us_conf_20_ac1_a_branch_name_with_a_slash_is_returned_whole(self):
        def case(p, remote):
            point_head(p, remote, "release/1")
            self.assertEqual(kl.default_branch(p.root), "release/1")
        self.each_remote(case)

    def test_us_conf_20_ac1_without_a_kitchen_yml_origin_head_is_used(self):
        p = repo(None, files={"kitchen.yml": None})
        self.addCleanup(p.close)
        self.assertFalse((p.root / "kitchen.yml").exists())
        point_head(p, "origin", "trunk")
        self.assertEqual(kl.default_branch(p.root), "trunk")


class MainTest(ForEachRemote):
    """US-CONF-20/AC2: no `<remote>/HEAD`, and `main` exists on the remote or locally."""

    # Each AC2 test also holds a `master` (it would be the answer if `main` were not looked up),
    # so the test proves `main` is found and not merely the fallback of AC4.
    def test_us_conf_20_ac2_main_as_a_remote_tracking_branch(self):
        def case(p, remote):
            tracking(p, remote, "main")
            tracking(p, remote, "master")
            self.assertEqual(kl.default_branch(p.root), "main")
        self.each_remote(case)

    def test_us_conf_20_ac2_main_as_a_local_branch(self):
        def case(p, remote):
            tracking(p, remote, "master")
            self.assertEqual(kl.default_branch(p.root), "main")
        self.each_remote(case, local="main")

    def test_us_conf_20_ac2_main_of_the_configured_remote_beats_the_head_of_another(self):
        # `main` is the answer because the configured remote has it and has no HEAD; the HEAD of
        # origin (not the configured remote) must not be consulted.
        p = repo("upstream")
        self.addCleanup(p.close)
        tracking(p, "upstream", "main")
        tracking(p, "upstream", "master")
        point_head(p, "origin", "trunk")
        self.assertEqual(kl.default_branch(p.root), "main")


class MasterTest(ForEachRemote):
    """US-CONF-20/AC3: no `<remote>/HEAD`, no `main`, and `master` exists on the remote or locally."""

    def test_us_conf_20_ac3_master_as_a_remote_tracking_branch(self):
        def case(p, remote):
            tracking(p, remote, "master")
            self.assertEqual(kl.default_branch(p.root), "master")
        self.each_remote(case)

    def test_us_conf_20_ac3_master_as_a_local_branch(self):
        self.each_remote(lambda p, remote: self.assertEqual(kl.default_branch(p.root), "master"), local="master")

    def test_us_conf_20_ac3_main_beats_master_when_both_exist(self):
        def case(p, remote):
            tracking(p, remote, "master")
            tracking(p, remote, "main")
            self.assertEqual(kl.default_branch(p.root), "main")
        self.each_remote(case)

    def test_us_conf_20_ac3_a_main_of_another_remote_does_not_count(self):
        # remote: upstream, `main` only on origin, `master` on upstream: the origin branch is not
        # the configured remote's, so the answer is `master`. (With `remote` unset the same refs
        # give `main`, since origin is then the configured remote.)
        p = repo("upstream")
        self.addCleanup(p.close)
        tracking(p, "origin", "main")
        tracking(p, "upstream", "master")
        self.assertEqual(kl.default_branch(p.root), "master")
        q = repo(None)
        self.addCleanup(q.close)
        tracking(q, "origin", "main")
        tracking(q, "upstream", "master")
        self.assertEqual(kl.default_branch(q.root), "main")


class NothingFoundTest(ForEachRemote):
    """US-CONF-20/AC4: no `<remote>/HEAD`, no `main`, no `master`: `main`."""

    def test_us_conf_20_ac4_other_branches_are_never_guessed(self):
        def case(p, remote):
            tracking(p, remote, "trunk")  # no HEAD pointing at it
            p.git("branch", "develop")
            self.assertEqual(kl.default_branch(p.root), "main")
        self.each_remote(case)

    def test_us_conf_20_ac4_the_fallback_is_main(self):
        def case(p, remote):
            tracking(p, remote, "trunk")
            self.assertEqual(kl.default_branch(p.root), "main")
        self.each_remote(case)

    def test_us_conf_20_ac4_the_fallback_ignores_what_another_remote_holds(self):
        # remote: upstream with nothing on it: origin's HEAD and `master` are not the configured
        # remote's, so the answer is still the fallback.
        p = repo("upstream")
        self.addCleanup(p.close)
        tracking(p, "upstream", "trunk")
        tracking(p, "origin", "master")
        point_head(p, "origin", "trunk")
        self.assertEqual(kl.default_branch(p.root), "main")

    def test_us_conf_20_ac4_a_repository_with_no_remote_at_all(self):
        self.each_remote(lambda p, remote: self.assertEqual(kl.default_branch(p.root), "main"))


class OtherRemoteTest(unittest.TestCase):
    """US-CONF-20/AC5 and AC6: refs of a remote that is not the configured one are ignored."""

    def test_us_conf_20_ac5_origin_head_is_ignored_when_the_remote_is_upstream(self):
        p = repo("upstream")
        self.addCleanup(p.close)
        point_head(p, "origin", "trunk")
        self.assertEqual(kl.default_branch(p.root), "main")
        # The same refs with `remote` unset: origin is the configured remote, so HEAD decides.
        q = repo(None)
        self.addCleanup(q.close)
        point_head(q, "origin", "trunk")
        self.assertEqual(kl.default_branch(q.root), "trunk")

    def test_us_conf_20_ac6_a_master_only_on_origin_is_ignored_when_the_remote_is_upstream(self):
        p = repo("upstream")
        self.addCleanup(p.close)
        tracking(p, "origin", "master")
        self.assertEqual(kl.default_branch(p.root), "main")
        # The same refs with `remote` unset: origin is the configured remote, so `master` is found.
        q = repo(None)
        self.addCleanup(q.close)
        tracking(q, "origin", "master")
        self.assertEqual(kl.default_branch(q.root), "master")


if __name__ == "__main__":
    unittest.main()
