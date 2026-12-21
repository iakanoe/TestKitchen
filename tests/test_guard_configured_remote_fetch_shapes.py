"""More places for US-GRD-21/AC3 (GRD-R43): a fetch or pull the load check must find.

The final review of US-GRD-21 found two more places where a fetch or a pull hides from the
load check, which a push in the same place does not (the guard's loose raw scan finds pushes):
a function written with the `function` keyword, and an interpreter one-liner that passes the
words as an argument list. They are added here, in a file of their own, so the frozen tests of
tests/test_guard_configured_remote_fetch.py stay as they were committed.

Run: python3 -m unittest tests.test_guard_configured_remote_fetch_shapes -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# Only functions and constants from the frozen file, so the runner doesn't collect its classes twice.
from test_guard_configured_remote_fetch import (  # noqa: E402
    GOES_THROUGH, LOAD_FAILURE, decisions, invalid_kitchen_yml, project)

HIDDEN_FETCHES = [
    "function f { git fetch origin; }; f", "function f { echo x; git pull; }; f", "function f() { git pull; }; f",
    "coproc git fetch", "python3 -c 'import subprocess; subprocess.run([\"git\", \"fetch\"])'",
    "python3 -c 'import os; os.execvp(\"git\", [\"git\", \"pull\"])'",
    "python3 -c 'import os; os.system(\"git-fetch origin\")'", "ruby -e 'exec \"git\", \"fetch\"'",
]
# Code that runs but names no fetch or pull: it is not a fetch even though a program reads it.
NOT_FETCHES = ["python3 -c 'print(1)'", "python3 -c 'print(\"github fetch\")'", "echo 'git status' | bash",
               "function f { git status; }; f"]


class HiddenFetchTest(unittest.TestCase):
    def test_us_grd_21_ac3_a_fetch_in_a_function_keyword_body_or_an_argument_list_is_denied_with_the_load_error(self):
        p = project()
        self.addCleanup(p.close)
        invalid_kitchen_yml(p)
        for command, (got, reason) in decisions(p, HIDDEN_FETCHES):
            with self.subTest(command=command):
                self.assertEqual(got, "deny", reason)
                self.assertIn(LOAD_FAILURE, reason)
                self.assertIn("unknown key `colour`", reason)

    def test_us_grd_21_ac3_code_that_names_no_fetch_or_pull_is_not_held_up_by_the_load_error(self):
        p = project()
        self.addCleanup(p.close)
        invalid_kitchen_yml(p)
        for command, (got, reason) in decisions(p, NOT_FETCHES + GOES_THROUGH):
            with self.subTest(command=command):
                self.assertNotIn(LOAD_FAILURE, reason)


if __name__ == "__main__":
    unittest.main()
