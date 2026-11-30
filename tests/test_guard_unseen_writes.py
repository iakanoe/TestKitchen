"""Tests for US-GRD-14 (GRD-R33, DEC-GRD-04 option a): the guard asks before `git apply`, `patch`,
and `git reset --hard`, which may change protected files through targets it cannot read (a patch
or the history), in every project, with or without a `kitchen.lock`.

The forms that do not write stay allowed: `git apply` with `--check`, `--stat`, or `--numstat`
and without `--apply`, and `patch --dry-run`. The clean forms are asserted `allow` outright, so
another rule's ask cannot hide an over-asking one. The ask's reason carries MARKER.

The hook runs as in tests/test_guard.py: the guard as a subprocess fed the PreToolUse JSON, in
a throwaway project.

Run: python3 -m unittest tests.test_guard_unseen_writes -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

MARKER = "through a patch or the history"

ASKS = [
    "git apply fix.diff",
    "git apply -",
    "git apply --apply fix.diff",
    "git -C . apply fix.diff",
    "git --git-dir=x apply fix.diff",
    "GIT_DIR=x git apply fix.diff",
    "git apply --summary fix.diff",     # not among the decided no-write forms (ticket Notes)
    "git apply -R fix.diff",
    "patch -p1 < fix.diff",
    "patch -p1 -i fix.diff",
    "/usr/bin/patch -p1 < fix.diff",
    "env patch -p1 < fix.diff",
    "bash -c 'git reset --hard'",
    "git reset --hard",
    "git reset --hard HEAD~1",
    "git reset -q --hard",
    "git -C . reset --hard",
    "git reset HEAD~1 --hard",
    "git reset --har",                  # git takes unambiguous abbreviations
    "cd src && git apply fix.diff",
    "cat fix.diff | patch -p1",             # a pipeline stage
    "git diff | git apply -",
    "git apply --check fix.diff && git apply fix.diff",   # only the second one writes
    "git apply --chec fix.diff",            # an abbreviated --check is not recognized: the safe side asks
]
CLEAN = [
    "git apply --check fix.diff",
    "git apply --stat fix.diff",
    "git apply --numstat fix.diff",
    "git apply --stat --check fix.diff",
    "git apply --check --numstat fix.diff",
    "patch --dry-run -p1 < fix.diff",
    "git apply --check -- fix.diff",
    "git apply --check --no-add fix.diff",  # a --no- option that does not turn apply on
    "git apply --check fix.diff && patch --dry-run -p1 < fix.diff",
]
WRITES_AGAIN = [
    "git apply --stat --apply fix.diff",
    "git apply --apply --check fix.diff",
    "git apply --check --apply fix.diff",
    "git apply --check --ap fix.diff",      # abbreviations of --apply still apply the patch
    "git apply --stat --app fix.diff",
    "git apply --stat fix.diff --apply",    # git reads options after the file too
    "git apply --check fix.diff --apply",
    "git apply --stat --no-stat fix.diff",  # a negated option turns apply back on (found by the diff review)
    "git apply --check --no-check fix.diff",
    "git apply --numstat --no-numstat fix.diff",
    "git apply --check --no-ch fix.diff",
]
LOOKS_LIKE_A_FLAG = [
    "git apply -- --check",                 # a file named --check, not the option
    "patch -i --dry-run",                   # a file named --dry-run, the value of -i
]
NOT_THIS_RULE = [
    "git reset",
    "git reset --soft HEAD~1",
    "git reset --mixed HEAD~1",
    "git reset HEAD fix.txt",
    "git reset -- --hard",                  # a path
    "git add apply",
    "git log -- patch",
]


class UnseenWriteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.projects = {"with lock": make_project(), "without lock": make_project(lock=False)}

    @classmethod
    def tearDownClass(cls):
        for p in cls.projects.values():
            p.close()

    def each(self, commands, check, sandbox=False):
        for label, p in self.projects.items():
            for c in commands:
                with self.subTest(project=label, command=c):
                    decision, reason = run_hook(p, c, sandbox=sandbox)
                    self.assertNotEqual(decision, "error", reason)
                    check(decision, reason)

    def asks(self, decision, reason):
        self.assertEqual(decision, "ask")
        self.assertIn(MARKER, reason)

    def test_us_grd_14_ac1_apply_patch_and_hard_reset_ask_in_every_project(self):
        self.each(ASKS, self.asks)

    def test_us_grd_14_ac2_forms_that_do_not_write_are_allowed(self):
        self.each(CLEAN, lambda d, r: self.assertEqual((d, r), ("allow", "")))

    def test_us_grd_14_ac2_apply_added_to_a_check_form_asks(self):
        self.each(WRITES_AGAIN, self.asks)

    def test_us_grd_14_ac2_a_file_that_looks_like_a_check_flag_still_asks(self):
        self.each(LOOKS_LIKE_A_FLAG, self.asks)

    # Not criteria: the rule must stay narrow, and it is a normal ask, relaxed by the sandbox opt-in.
    def test_other_commands_do_not_ask_with_this_reason(self):
        self.each(NOT_THIS_RULE, lambda d, r: self.assertNotIn(MARKER, r))

    def test_the_sandbox_opt_in_relaxes_the_ask_like_any_other(self):
        # A normal, non-firm ask (the ticket is silent on sandbox): asks without the opt-in,
        # allowed with it.
        commands = ["git reset --hard", "git apply fix.diff", "patch -p1 < fix.diff"]
        self.each(commands, self.asks)
        self.each(commands, lambda d, r: self.assertEqual(d, "allow"), sandbox=True)


if __name__ == "__main__":
    unittest.main()
