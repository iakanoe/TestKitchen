"""Tests for US-GRD-12 (GRD-R27, DEC-GRD-02 option a): the guard asks as a git setting change only
when git's subcommand, found after git's global options, is `config`.

A `config` word elsewhere (a file or folder name, or the value of a global option such as `-C`
or `--git-dir`) no longer asks with the git setting change reason. Every `git config` write
keeps asking (US-GRD-07/AC1), `git -C <folder> config …` included.

The hook runs as in tests/test_guard.py: the installed guard as a subprocess fed the PreToolUse
JSON, in a throwaway project. The tests check the reason, not only the decision: a command may
still ask for another reason (GRD-R16's other asks), which these criteria do not touch.

Run: python3 -m unittest tests.test_guard_git_config -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

REASON = "This is a git setting change"


class GitConfigTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def no_setting_ask(self, commands):
        for c in commands:
            with self.subTest(command=c):
                decision, reason = run_hook(self.p, c)
                self.assertNotEqual(decision, "error", reason)
                self.assertNotIn(REASON, reason)

    def asks_as_setting_change(self, commands):
        for c in commands:
            with self.subTest(command=c):
                decision, reason = run_hook(self.p, c)
                self.assertEqual(decision, "ask")
                self.assertIn(REASON, reason)

    def test_us_grd_12_ac1_a_config_file_name_does_not_ask_as_a_setting_change(self):
        self.no_setting_ask([
            "git add config",
            "git diff -- config",
            "git log -- config",
            "git --no-pager log -- config",
        ])

    def test_us_grd_12_ac2_config_as_a_global_option_value_does_not_ask_as_a_setting_change(self):
        self.no_setting_ask([
            "git -C config status",
            "git --git-dir config log",
            "git --work-tree config status",
            "git --no-pager -C config status",   # several global options before the subcommand
            "git -C a --git-dir config log",
            "git --git-dir=config log",          # already holds today: a regression guard, not a red case
        ])

    # Not criteria of this ticket: US-GRD-07/AC1 stays, so the fix must not loosen it.
    def test_the_config_subcommand_still_asks_after_global_options(self):
        self.asks_as_setting_change([
            "git config core.fsmonitor ./x.sh",
            "git -C . config core.sshCommand x",
            "git -C config config core.sshCommand x",
            "git --no-pager -C . config core.sshCommand x",
            "git -C a --git-dir b config core.sshCommand x",
        ])


if __name__ == "__main__":
    unittest.main()
