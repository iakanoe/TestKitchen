"""Tests for US-INST-27 (INST-R36, DEC-INST-04 option a): a `kitchen.lock` whose `version` is missing or is
not `X.Y.Z` (with an optional leading `v`), or whose `options` is not a table, gives the same
`error: kitchen.lock ... Restore it from git history.` failure as other broken locks: on standard error,
no traceback, exit 1, nothing written.

`init.py` runs as a subprocess against a throwaway project and a fake source, as tests/test_init.py does;
the fixtures come from that module (imported as a module, so its tests are not collected twice). The lock
is edited in place after an install, one broken field at a time.

Run: python3 -m unittest tests.test_init_lock_errors -v
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_init  # noqa: E402  (its InitTestCase and helpers)

MISSING = object()  # the key is removed from the lock


class LockCase(test_init.InitTestCase):
    def setUp(self):
        super().setUp()
        self.source = self.make_source("v1", "0.1.0")
        self.project = self.make_project()
        self.install(self.project, self.source)

    def break_lock(self, field, value):
        lock = self.lock(self.project)
        if value is MISSING:
            lock.pop(field, None)
        else:
            lock[field] = value
        (self.project / "kitchen.lock").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")

    def update(self, *extra):
        return self.run_init(self.project, "update", "--source", str(self.source), *extra)

    def assertBrokenLock(self, result, before):
        """The one-line error: on stderr, no traceback, exit 1, the project untouched."""
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(result.stderr.startswith("error: kitchen.lock"), result.stderr)
        self.assertIn("Restore it from git history.", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(test_init.snapshot(self.project), before)


class UpdateLockTests(LockCase):
    def test_us_inst_27_ac1_a_version_that_is_not_x_y_z_is_reported(self):
        for version in ["main", "1.2", "1.2.3.4", "1.2.x", "v", "", " 1.2.3", "1.2.3\n", "v1.2.3-rc1", 123, ["1.2.3"]]:
            with self.subTest(version=version):
                self.break_lock("version", version)
                before = test_init.snapshot(self.project)
                self.assertBrokenLock(self.update(), before)
        # An agent or CI job passes --yes: the lock is checked before the confirmation, so it is reported too.
        self.break_lock("version", "main")
        before = test_init.snapshot(self.project)
        self.assertBrokenLock(self.update("--yes"), before)

    def test_us_inst_27_ac1_a_version_in_the_accepted_form_still_updates(self):
        for version in ["1.2.3", "v1.2.3", "0.1.0"]:
            with self.subTest(version=version):
                self.break_lock("version", version)
                result = self.update("--yes")  # no terminal to answer the confirmation
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(self.lock(self.project)["version"], "0.1.0")

    def test_us_inst_27_ac2_a_lock_with_no_version_is_reported(self):
        for version in [MISSING, None]:
            with self.subTest(version=version):
                self.break_lock("version", version)
                before = test_init.snapshot(self.project)
                self.assertBrokenLock(self.update(), before)
        self.break_lock("version", MISSING)
        before = test_init.snapshot(self.project)
        self.assertBrokenLock(self.update("--yes"), before)

    def test_us_inst_27_ac3_options_that_is_not_a_table_is_reported(self):
        for options in ["x", [], ["host"], 7, None, True]:
            with self.subTest(options=options):
                self.break_lock("options", options)
                before = test_init.snapshot(self.project)
                self.assertBrokenLock(self.update(), before)
        self.break_lock("options", "x")
        before = test_init.snapshot(self.project)
        self.assertBrokenLock(self.update("--yes"), before)

    def test_us_inst_27_ac3_an_options_table_still_updates(self):
        for options in [MISSING, {}, {"host": "github"}]:  # an absent key reads as an empty table, as before
            with self.subTest(options=options):
                self.break_lock("options", options)
                result = self.update("--yes")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


# Not criteria of this ticket (no tag, by design): the same lock read by doctor, and the other broken locks.
# Doctor reads the lock through the same function as update, so it reports the same broken lock as
# `FAIL  kitchen.lock unreadable` instead of passing it or ending in a traceback; that consequence is listed
# under "Decisions" in the change request, and this test keeps it from regressing.
class DoctorAndOtherLocksTests(LockCase):
    def test_doctor_reports_the_same_broken_lock(self):
        for field, value in [("version", "main"), ("version", MISSING), ("options", "x"), ("options", None)]:
            with self.subTest(field=field, value=value):
                self.break_lock(field, value)
                result = self.run_init(self.project, "doctor")
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("FAIL  kitchen.lock unreadable", result.stdout)
                self.assertIn("Restore it from git history.", result.stdout)
                self.assertNotIn("Traceback", result.stderr)

    def test_the_other_broken_locks_are_unchanged(self):
        (self.project / "kitchen.lock").write_text("{not json", encoding="utf-8")
        result = self.update()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("error: kitchen.lock is not valid JSON", result.stderr)
        (self.project / "kitchen.lock").write_text(json.dumps({"version": "0.1.0"}), encoding="utf-8")
        result = self.update()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("has no 'files' table", result.stderr)


if __name__ == "__main__":
    unittest.main()
