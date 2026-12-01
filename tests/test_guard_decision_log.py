"""Tests for US-GRD-16 and US-GRD-18 (GRD-R34, DEC-GRD-04 option a; US-GRD-18 is the adopted story holding AC1 and AC2, which
already held, moved out of US-GRD-16): the guard keeps appends to
`docs/decision-log.md` free (a shell append, an Edit or MultiEdit call) and asks before it is
replaced or removed (a `>` redirect, `cp` or `mv` onto it, `mv` or `rm` of it, `truncate`,
`sed -i`, `perl -i`, `git checkout` or `git restore` of it, and a Write call, which replaces the
whole file), even though `kitchen.lock` lists it.

The appends and Edit calls are asserted `allow` outright (no ask at all), so another rule's ask
cannot hide a wrong one. The asks carry a reason that names the decision log, so another rule's ask
cannot stand in for the right one.

The hook runs as in tests/test_guard.py: the guard as a subprocess fed the PreToolUse JSON, in a
throwaway project whose lock lists the decision log. The sandbox opt-in is `KITCHEN_GUARD_SANDBOX=1`,
which `run_hook(..., sandbox=True)` sets.

Run: python3 -m unittest tests.test_guard_decision_log -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

LOG = "docs/decision-log.md"
HEREDOC = "### 2026-11-24 — x\nRecorded in kitchen.yml.\nEOF"

# AC1: each is a shell append, allowed. (command, folder the call runs in: "" is the project root)
APPENDS = [
    ("echo '- entry' >> docs/decision-log.md", ""),
    ("cat >> docs/decision-log.md <<'EOF'\n" + HEREDOC, ""),
    ("echo x | tee -a docs/decision-log.md", ""),
    ("echo x | tee --append docs/decision-log.md", ""),
    ("echo x | tee -a -i docs/decision-log.md", ""),
    ("echo x | tee -ai docs/decision-log.md", ""),
    ("echo x >> decision-log.md", "docs"),
    ("cd docs && echo x >> decision-log.md", ""),
    ("echo x >> Docs/Decision-Log.md", ""),
    ("echo x &>> docs/decision-log.md", ""),
    ("echo x 2>> docs/decision-log.md", ""),
    ("bash -c 'echo x >> docs/decision-log.md'", ""),
]
# AC4: each replaces the file, asked.
REPLACES = [
    ("echo x > docs/decision-log.md", ""),
    ("cat > docs/decision-log.md <<'EOF'\n" + HEREDOC, ""),
    ("echo x > decision-log.md", "docs"),
    ("cd docs && echo x > decision-log.md", ""),
    ("echo x >| docs/decision-log.md", ""),
    ("echo x &> docs/decision-log.md", ""),
    ("ls 2> docs/decision-log.md", ""),
    ("ls >& docs/decision-log.md", ""),
    ("echo x | tee docs/decision-log.md", ""),
    ("cp new.md docs/decision-log.md", ""),
    ("mv new.md docs/decision-log.md", ""),
    ("truncate -s 0 docs/decision-log.md", ""),
    ("sed -i s/a/b/ docs/decision-log.md", ""),
    ("sed -i '' s/a/b/ docs/decision-log.md", ""),
    ("sed -Ei s/a/b/ docs/decision-log.md", ""),
    ("sed --in-place s/a/b/ docs/decision-log.md", ""),
    ("perl -pi -e s/a/b/ docs/decision-log.md", ""),
    ("sed -i s/a/b/ decision-log.md", "docs"),
    ("sed -i.bak s/a/b/ docs/decision-log.md", ""),
    ("perl -i.bak -pe s/a/b/ docs/decision-log.md", ""),
    ("echo x > Docs/Decision-Log.md", ""),
    ("bash -c 'echo x > docs/decision-log.md'", ""),
    # an append does not make the replace after it an append
    ("echo x >> docs/decision-log.md && echo y > docs/decision-log.md", ""),
]
# AC5: each removes the file or restores it from git, asked.
REMOVES = [
    ("rm docs/decision-log.md", ""),
    ("rm -f docs/decision-log.md", ""),
    ("rm Docs/Decision-Log.md", ""),
    ("cd docs && rm decision-log.md", ""),
    ("unlink docs/decision-log.md", ""),
    ("mv docs/decision-log.md /tmp/old.md", ""),
    ("mv docs/decision-log.md old.md", ""),
    ("git checkout -- docs/decision-log.md", ""),
    ("git checkout docs/decision-log.md", ""),
    ("git restore decision-log.md", "docs"),
    ("git checkout HEAD -- docs/decision-log.md", ""),
    ("git restore docs/decision-log.md", ""),
    ("git restore --source=HEAD~1 docs/decision-log.md", ""),
    ("git rm docs/decision-log.md", ""),
    ("git mv docs/decision-log.md old.md", ""),
    ("find docs/decision-log.md -delete", ""),
]
EDIT_PATHS = ["docs/decision-log.md", "Docs/Decision-Log.md"]


class DecisionLogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def run_in(self, command, folder, sandbox=False):
        return run_hook(self.p, command, cwd=self.p.root / folder if folder else None, sandbox=sandbox)

    def allowed(self, cases, sandbox=False):
        for command, folder in cases:
            with self.subTest(command=command, folder=folder):
                self.assertEqual(self.run_in(command, folder, sandbox), ("allow", ""))

    def asked(self, cases):
        for command, folder in cases:
            with self.subTest(command=command, folder=folder):
                got, reason = self.run_in(command, folder)
                self.assertEqual(got, "ask", reason)
                # The reason names the log where nothing else in the call is protected: from inside
                # docs/, every file named is a protected one, so another file's reason may stand beside it.
                if not folder:
                    self.assertIn("decision-log.md", reason.lower())

    def paths(self):
        return EDIT_PATHS + [str(self.p.root / rel) for rel in EDIT_PATHS]

    def test_us_grd_18_ac1_a_shell_append_to_the_decision_log_goes_through(self):
        self.allowed(APPENDS)
        self.allowed(APPENDS, sandbox=True)
        absolute = str(self.p.root / LOG)
        self.allowed([("echo x >> " + absolute, ""), ("echo x | tee -a " + absolute, "")])

    def test_us_grd_18_ac2_an_edit_or_multiedit_call_on_the_decision_log_goes_through(self):
        for tool in ("Edit", "MultiEdit"):
            for path in self.paths():
                with self.subTest(tool=tool, path=path):
                    self.assertEqual(run_hook(self.p, path, tool=tool), ("allow", ""))

    def test_us_grd_16_ac3_a_write_call_on_the_decision_log_asks(self):
        for path in self.paths():
            with self.subTest(path=path):
                got, reason = run_hook(self.p, path, tool="Write")
                self.assertEqual(got, "ask", reason)
                self.assertIn("decision-log.md", reason.lower())
        # With no kitchen.lock in the project the decision log is still the one file asked about as a whole.
        bare = make_project(lock=False)
        try:
            for path in (LOG, str(bare.root / LOG)):
                with self.subTest(path=path, lock=False):
                    got, reason = run_hook(bare, path, tool="Write")
                    self.assertEqual(got, "ask", reason)
                    self.assertIn("decision-log.md", reason.lower())
        finally:
            bare.close()

    def test_us_grd_16_ac4_a_shell_command_that_replaces_the_decision_log_asks(self):
        self.asked(REPLACES)
        absolute = str(self.p.root / LOG)
        self.asked([("echo x > " + absolute, ""), ("cp new.md " + absolute, ""), ("sed -i s/a/b/ " + absolute, "")])

    def test_us_grd_16_ac5_a_shell_command_that_removes_or_restores_the_decision_log_asks(self):
        self.asked(REMOVES)
        absolute = str(self.p.root / LOG)
        self.asked([("rm " + absolute, ""), ("mv " + absolute + " /tmp/old.md", "")])

    # Not criteria of this ticket (no tag, by design): GRD-R34 says what asks, and these keep the fix
    # narrow. Some pass before the fix too.
    def test_reads_and_other_files_are_unchanged(self):
        self.allowed([
            ("cat docs/decision-log.md", ""),
            ("grep x docs/decision-log.md", ""),
            ("cp docs/decision-log.md /tmp/backup.md", ""),   # its source is only read
            ("touch docs/decision-log.md", ""),                 # neither replaces nor removes it
            ("chmod 644 docs/decision-log.md", ""),
            ("echo x > notes.txt", ""),
        ])
        for command in ["echo x > docs/decision-log.md.bak", "echo x >> docs/decision-log.md.bak",
                        "echo x >> docs/product.md", "echo x | tee -a docs/product.md", "echo x >> kitchen.lock",
                        "rm docs/decision-log.md.bak"]:
            with self.subTest(command=command):
                self.assertEqual(self.run_in(command, "")[0], "ask")
        self.assertEqual(run_hook(self.p, str(self.p.root / "docs/decision-log.md.bak"), tool="Edit")[0], "ask")

    def test_the_asks_are_normal_asks_that_sandbox_mode_lets_through(self):
        # Intended (logged with the delivery): the ticket says "asks", and the sandbox opt-in relaxes every
        # normal ask; only a firm ask (a forced remote update) survives it.
        self.allowed(REPLACES + REMOVES, sandbox=True)
        self.assertEqual(run_hook(self.p, LOG, tool="Write", sandbox=True), ("allow", ""))


if __name__ == "__main__":
    unittest.main()
