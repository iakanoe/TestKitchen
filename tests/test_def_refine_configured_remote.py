"""Tests for US-DEF-36 (DEF-R55, CONF-R34): `backlog_check.py --refine` looks for an `in-progress`
ticket's branch on the *configured* remote (CONF-R30), not always on `origin`.

Every project here has two bare remotes with different branches, `origin` and `upstream`, so a check
that still reads `origin` gives the wrong answer. Each test runs the real script as a subprocess from
the project, the way people and CI run it, and reads its output lines. A project that names a remote
sets `remote: upstream` in `kitchen.yml`; the default (no `remote` key) runs beside it.

Tests tagged `us_def_36_acN` check criterion N of US-DEF-36.

Run: python3 -m unittest discover -s tests -p 'test_def_refine_configured_remote.py'
"""
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
# Three kinds of ticket that claim a branch. The branch is the file name without `.md`, lowercased.
STORY = f"{EPIC_DIR}/US-PAY-06-story.md"
TASK = f"{EPIC_DIR}/TASK-PAY-02-task.md"
SPIKE = f"{EPIC_DIR}/SPK-PAY-01-spike.md"
BRANCHES = {"US-PAY-06": "us-pay-06-story", "TASK-PAY-02": "task-pay-02-task", "SPK-PAY-01": "spk-pay-01-spike"}
RELEASE = "release: v1\n"


def in_progress_tickets():
    """Files for an `in-progress` story, task, and spike (each names a release, so releases may be on)."""
    return {
        STORY: ticket("US-PAY-06", status="in-progress", extra=RELEASE),
        TASK: ticket("TASK-PAY-02", type="task", status="in-progress", reqs=("PAY-R02",), extra=RELEASE),
        SPIKE: ticket("SPK-PAY-01", type="spike", status="in-progress", reqs=(), extra=RELEASE),
    }


def not_on(tid, remote):
    """The line `--refine` prints for a ticket whose branch is not on `remote`."""
    return f"REFINE {tid}: in-progress, but branch `{BRANCHES[tid]}` is not on {remote}"


class RefineCase(unittest.TestCase):
    """A project whose `origin` and `upstream` both exist; `start` builds it with the given settings."""

    def start(self, remote=None, files=None, **kitchen):
        if remote:
            kitchen["remote"] = remote
        self.p = Project(files=files if files is not None else in_progress_tickets(),
                         kitchen=kitchen_yml(**kitchen))
        self.addCleanup(self.p.close)
        self.upstream = self.p.tmp / "upstream.git"
        subprocess.run(["git", "init", "-q", "--bare", str(self.upstream)], check=True, env=self.p.env())
        self.p.git("remote", "add", "upstream", str(self.upstream))
        self.p.git("push", "-q", "upstream", "main")
        return self.p

    def push(self, remote, *tids):
        for tid in tids:
            self.p.git("push", "-q", remote, f"HEAD:refs/heads/{BRANCHES[tid]}")

    def refine(self):
        code, out = self.p.run("backlog_check.py", "--refine")
        self.assertEqual(code, 0, out)  # --refine always exits 0
        return out

    def break_remote(self, name):
        """Make the remote exist but be unreadable (its URL points to a missing repository)."""
        self.p.git("remote", "set-url", name, str(self.p.tmp / "missing.git"))


class UnclaimedOnTheConfiguredRemoteTest(RefineCase):
    def test_us_def_36_ac1_a_branch_on_origin_only_is_listed_as_not_on_upstream(self):
        self.start("upstream")
        self.push("origin", *BRANCHES)
        out = self.refine()
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "upstream"), out)
        self.assertNotIn("not on origin", out)
        self.assertNotIn("WARN", out)

    def test_us_def_36_ac1_a_branch_on_neither_remote_is_listed_as_not_on_upstream(self):
        self.start("upstream")
        out = self.refine()
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "upstream"), out)
        self.assertNotIn("not on origin", out)

    def test_us_def_36_ac1_only_in_progress_tickets_are_listed_for_their_branch(self):
        files = in_progress_tickets()
        files[f"{EPIC_DIR}/US-PAY-08-ready.md"] = ticket("US-PAY-08", status="ready", extra=RELEASE)
        self.start("upstream", files)
        out = self.refine()
        self.assertIn(not_on("US-PAY-06", "upstream"), out)
        self.assertNotIn("US-PAY-08", out)


class PushedToTheConfiguredRemoteTest(RefineCase):
    def test_us_def_36_ac2_a_ticket_is_no_longer_listed_once_its_branch_is_pushed_to_upstream(self):
        self.start("upstream")
        self.push("origin", "US-PAY-06", "TASK-PAY-02")
        self.assertIn(not_on("US-PAY-06", "upstream"), self.refine())
        self.push("upstream", "US-PAY-06")
        out = self.refine()
        self.assertNotIn("US-PAY-06", out)
        # Only the pushed ticket drops: the others are still not on upstream, whatever origin holds.
        self.assertIn(not_on("TASK-PAY-02", "upstream"), out)
        self.assertIn(not_on("SPK-PAY-01", "upstream"), out)

    def test_us_def_36_ac2_a_branch_on_upstream_only_is_not_listed(self):
        self.start("upstream")
        self.push("upstream", *BRANCHES)
        out = self.refine()
        for tid in BRANCHES:
            self.assertNotIn(tid, out)
        self.assertNotIn("WARN", out)


class UnreadableRemoteTest(RefineCase):
    DRAFT = f"{EPIC_DIR}/US-PAY-07-draft.md"

    def files(self):
        files = in_progress_tickets()
        # A finding that needs no remote: releases are on and this ticket names none.
        files[self.DRAFT] = ticket("US-PAY-07", status="draft", owner="TBD")
        return files

    def warnings(self, out):
        return [line for line in out.splitlines() if line.startswith("WARN")]

    def test_us_def_36_ac3_a_configured_remote_that_cannot_be_listed_gives_a_warning_naming_it(self):
        self.start("upstream", self.files(), releases=["v1", "later"])
        self.push("origin", *BRANCHES)  # origin stays readable: its branches must not stand in
        self.break_remote("upstream")
        out = self.refine()
        warned = self.warnings(out)
        self.assertEqual(len(warned), 1, out)
        self.assertTrue(warned[0].startswith("WARN  upstream:"), warned[0])
        self.assertNotIn("in-progress, but branch", out)
        self.assertIn("REFINE US-PAY-07: no release slice", out)  # the other findings are still listed

    def test_us_def_36_ac3_with_no_remote_key_an_origin_that_cannot_be_listed_gives_a_warning_naming_it(self):
        self.start(None, self.files(), releases=["v1", "later"])
        self.push("upstream", *BRANCHES)
        self.break_remote("origin")
        out = self.refine()
        warned = self.warnings(out)
        self.assertEqual(len(warned), 1, out)
        self.assertTrue(warned[0].startswith("WARN  origin:"), warned[0])
        self.assertNotIn("in-progress, but branch", out)
        self.assertIn("REFINE US-PAY-07: no release slice", out)


class DefaultRemoteTest(RefineCase):
    def test_us_def_36_ac4_with_no_remote_key_the_branch_is_looked_for_on_origin(self):
        self.start(None)
        self.push("upstream", "US-PAY-06")  # another remote holding the branch does not count
        out = self.refine()
        self.assertIn(not_on("US-PAY-06", "origin"), out)
        self.assertNotIn("WARN", out)

    def test_us_def_36_ac4_with_no_remote_key_a_ticket_is_no_longer_listed_once_pushed_to_origin(self):
        self.start(None)
        self.assertIn(not_on("US-PAY-06", "origin"), self.refine())
        self.push("origin", "US-PAY-06")
        out = self.refine()
        self.assertNotIn("US-PAY-06", out)
        self.assertIn(not_on("TASK-PAY-02", "origin"), out)

    def test_us_def_36_ac4_the_setting_is_what_changes_the_remote_the_default_alone_already_held(self):
        # The contrast `gate red` needs (the default alone held before this change): the same
        # repository, with the branch on `upstream` only, is listed with no `remote` key and is not
        # with `remote: upstream`; an `origin` branch is listed with `remote: upstream` and not without.
        self.start(None)
        self.push("upstream", "US-PAY-06")
        self.push("origin", "TASK-PAY-02")
        out = self.refine()
        self.assertIn(not_on("US-PAY-06", "origin"), out)
        self.assertNotIn("TASK-PAY-02", out)
        self.p.write("kitchen.yml", kitchen_yml(remote="upstream"))
        out = self.refine()
        self.assertNotIn("US-PAY-06", out)
        self.assertIn(not_on("TASK-PAY-02", "upstream"), out)


class NoSuchRemoteTest(RefineCase):
    def test_us_def_36_ac5_a_configured_remote_that_does_not_exist_lists_every_ticket_with_no_warning(self):
        self.start("upstream")
        self.push("origin", *BRANCHES)  # origin exists and holds every branch: it must not stand in
        self.p.git("remote", "remove", "upstream")
        out = self.refine()
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "upstream"), out)
        self.assertNotIn("WARN", out)

    def test_us_def_36_ac5_a_repository_with_no_remote_at_all_lists_every_ticket_with_no_warning(self):
        self.start("upstream")
        self.p.git("remote", "remove", "upstream")
        self.p.git("remote", "remove", "origin")
        out = self.refine()
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "upstream"), out)
        self.assertNotIn("WARN", out)

    def test_us_def_36_ac5_a_folder_that_is_not_a_git_repository_lists_every_ticket_with_no_warning(self):
        p = Project(files=in_progress_tickets(), git=False, kitchen=kitchen_yml(remote="upstream"))
        self.addCleanup(p.close)
        code, out = p.run("backlog_check.py", "--refine")
        self.assertEqual(code, 0, out)
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "upstream"), out)
        self.assertNotIn("WARN", out)

    def test_us_def_36_ac5_with_no_remote_key_and_no_origin_every_ticket_is_listed_naming_origin(self):
        self.start(None)
        self.p.git("remote", "remove", "origin")
        out = self.refine()
        for tid in BRANCHES:
            self.assertIn(not_on(tid, "origin"), out)
        self.assertNotIn("WARN", out)


if __name__ == "__main__":
    unittest.main()
