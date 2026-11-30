"""Tests for US-GRD-11 (GRD-R32, DEC-GRD-01 option a): the guard asks after a `cd` it cannot follow.

After `cd -`, `popd`, or a `cd` inside a subshell `( … )`, a group `{ …; }`, a `-c` script of a
shell, a command substitution, or a pipeline stage, the guard treats the folder as unknown, so
every later write in the call asks, as after a `cd` to a folder known only at run time.
Writes before such a `cd`, and writes after a `cd` to a folder known before the call runs
(US-GRD-09/AC4), are judged as before.

The hook runs as in tests/test_guard.py: the installed guard as a subprocess fed the PreToolUse
JSON, in a throwaway project. `kitchen.yml` is the protected file every denied case writes; a
write to `notes.txt` stands for a write the guard allows when the folder is known.

Run: python3 -m unittest tests.test_guard_cd -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

SHELLS = ["sh", "bash", "zsh", "dash", "ksh"]


class CdTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def decide(self, command):
        return run_hook(self.p, command)[0]

    def asks(self, commands):
        for c in commands:
            with self.subTest(command=c):
                self.assertEqual(self.decide(c), "ask")

    def allows(self, commands):
        for c in commands:
            with self.subTest(command=c):
                self.assertEqual(self.decide(c), "allow")

    def test_us_grd_11_ac1_cd_dash_makes_the_folder_unknown(self):
        self.asks([
            "cd /tmp && cd - && echo x > kitchen.yml",
            "cd - && echo x > notes.txt",           # every later write asks, not only protected ones
            "cd - && cd backlog && echo x > notes.txt",  # a later plain cd does not make it known again
        ])

    def test_us_grd_11_ac1_writes_before_cd_dash_and_reads_after_it_stay_allowed(self):
        self.allows([
            "echo x > notes.txt && cd /tmp && cd -",
            "cd - && ls",
            "cd /tmp && echo x > notes.txt",  # US-GRD-09/AC4: a known folder is resolved
        ])

    def test_us_grd_11_ac2_popd_makes_the_folder_unknown(self):
        self.asks([
            "pushd /tmp && popd && echo x > kitchen.yml",
            "popd && echo x > notes.txt",
            "popd && cd backlog && echo x > notes.txt",
        ])

    def test_us_grd_11_ac2_writes_before_popd_stay_allowed(self):
        self.allows([
            "echo x > notes.txt && pushd /tmp && popd",
            "pushd /tmp && popd && ls",
        ])

    def test_us_grd_11_ac3_cd_in_a_subshell_or_group_makes_the_folder_unknown(self):
        self.asks([
            "(cd /tmp) && echo x > kitchen.yml",
            "{ cd /tmp; } && echo x > kitchen.yml",
            "(cd /tmp; echo x > notes.txt)",     # a write inside the scope, after the cd
            "{ cd /tmp; echo x > notes.txt; }",
            "(cd /tmp) && echo x > notes.txt",
        ])

    def test_us_grd_11_ac3_writes_before_the_inner_cd_and_known_cds_stay_as_they_were(self):
        self.allows([
            "echo x > notes.txt && (cd /tmp)",
            "echo x > notes.txt && { cd /tmp; }",
            "(cd /tmp) && ls",
            "cd backlog && echo x > notes.txt",  # US-GRD-09/AC4 unchanged
        ])
        self.asks(["cd docs && echo x > product.md"])

    def test_us_grd_11_ac4_cd_in_a_c_script_makes_the_folder_unknown(self):
        self.asks([f"{sh} -c 'cd /tmp' && echo x > kitchen.yml" for sh in SHELLS])
        self.asks([
            "sh -c 'cd /tmp && echo x > notes.txt'",  # a write inside the script, after the cd
            "bash -c 'cd /tmp' && echo x > notes.txt",
        ])

    def test_us_grd_11_ac4_cd_in_a_command_substitution_makes_the_folder_unknown(self):
        self.asks([
            "echo $(cd /tmp) && echo x > kitchen.yml",
            "echo `cd /tmp` && echo x > kitchen.yml",
            "echo `cd /tmp` && echo x > notes.txt",  # asks only because the folder is unknown
            "echo $(cd /tmp) && echo x > notes.txt",
            "echo \"$(cd /tmp)\" && echo x > notes.txt",
        ])

    def test_us_grd_11_ac4_writes_before_the_inner_cd_stay_allowed(self):
        self.allows([
            "echo x > notes.txt && sh -c 'cd /tmp'",
            "echo x > notes.txt && echo $(cd /tmp)",
            "sh -c 'cd /tmp' && ls",
            "sh -c 'true' && echo x > notes.txt",  # a -c script without a cd leaves the folder known
        ])

    def test_us_grd_11_ac5_cd_in_a_pipeline_stage_makes_the_folder_unknown(self):
        self.asks([
            "cd /tmp | true && echo x > kitchen.yml",
            "true | cd /tmp && echo x > kitchen.yml",
            "true |& cd /tmp && echo x > kitchen.yml",  # |& is a pipe too
            "(cd /tmp) && cd backlog && echo x > notes.txt",  # a later plain cd does not make it known again
        ])

    def test_us_grd_11_ac5_a_write_before_the_stage_and_an_or_list_stay_allowed(self):
        self.allows([
            "echo x > notes.txt && cd /tmp | true",
            "a || cd /tmp && echo x > notes.txt",  # || is no pipeline: the cd is plain and followed
        ])


if __name__ == "__main__":
    unittest.main()
