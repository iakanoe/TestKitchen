"""Tests for US-INST-25 (INST-R37, INST-R31, DEC-INST-01 option a): `update --host <another host>` leaves
`kitchen.yml` untouched and says that `host:` in `kitchen.yml` must be set to the new host, in its plan
(on `--dry-run` too) and again after a real run; and `doctor`'s fix for a host that differs from the
installed one offers both directions.

`init.py` runs as a subprocess against a throwaway project and a fake source, as tests/test_init.py does.
The fixtures come from that module (imported as a module, so its tests are not collected twice).

The question "Apply this update?" is only asked on a terminal, so the decline case runs `init.py` under a
pty and answers `n`; a run with no terminal and no `--yes` stops with an error before it asks.

Run: python3 -m unittest tests.test_init_host_switch -v
"""
import json
import os
import pty
import select
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_init  # noqa: E402  (its InitTestCase and helpers)

INIT = test_init.INIT


def switch_lines(out, host=""):
    """The lines that say `host:` in `kitchen.yml` must be set to `host` (to any host when `host` is empty)."""
    return [line for line in out.splitlines()
            if "kitchen.yml" in line and "host:" in line and "must be set to %s" % host in line]


class HostSwitchCase(test_init.InitTestCase):
    def setUp(self):
        super().setUp()
        self.source = self.make_source("v1", "0.1.0")
        self.project = self.make_project()  # the origin is GitHub
        self.install(self.project, self.source)

    def update(self, *args):
        result = self.run_init(self.project, "update", "--source", str(self.source), *args)
        return result

    def kitchen_yml(self):
        return (self.project / "kitchen.yml").read_bytes()

    def set_host(self, host):
        """Write `host: <host>` in kitchen.yml: the install wrote a `host:` line (US-INST-29), and this replaces it."""
        text = (self.project / "kitchen.yml").read_text(encoding="utf-8")
        lines = [("host: %s" % host) if line.startswith(("host:", "# host:")) else line for line in text.splitlines()]
        (self.project / "kitchen.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def run_in_pty(self, args, answer):
        """Run init.py on a terminal (a pty) and send `answer` to the first yes/no question."""
        pid, fd = pty.fork()
        if pid == 0:  # the child: its controlling terminal is the pty, so /dev/tty opens
            os.chdir(str(self.project))
            os.execve(sys.executable, [sys.executable, str(INIT)] + list(args), self.env)
        out, asked, deadline = b"", False, time.time() + 60
        while time.time() < deadline:
            ready, _, _ = select.select([fd], [], [], 1)
            if not ready:
                continue
            try:
                chunk = os.read(fd, 4096)
            except OSError:  # the child closed the pty
                break
            if not chunk:
                break
            out += chunk
            if not asked and b"[Y/n]" in out:
                os.write(fd, answer.encode() + b"\n")
                asked = True
        _, status = os.waitpid(pid, 0)
        os.close(fd)
        return os.waitstatus_to_exitcode(status), out.decode("utf-8", "replace"), asked


class UpdateSwitchTests(HostSwitchCase):
    def test_us_inst_25_ac1_the_plan_says_which_setting_is_left_on_a_host_switch(self):
        before = self.kitchen_yml()
        for flags, host in [(["--host", "gitlab", "--dry-run"], "gitlab"), (["--host", "manual", "--dry-run"], "manual")]:
            with self.subTest(flags=flags):
                result = self.update(*flags)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                plan = result.stdout.split("Dry run:")[0]
                self.assertEqual(len(switch_lines(plan, host)), 1, result.stdout)
                self.assertEqual(self.kitchen_yml(), before)
        # From a GitLab install back to GitHub.
        self.run_init(self.project, "update", "--yes", "--source", str(self.source), "--host", "gitlab")
        result = self.update("--host", "github", "--dry-run")
        self.assertEqual(len(switch_lines(result.stdout.split("Dry run:")[0], "github")), 1, result.stdout)

    def test_us_inst_25_ac1_the_plan_shows_the_line_before_the_question_is_asked(self):
        status, out, asked = self.run_in_pty(["update", "--source", str(self.source), "--host", "gitlab"], "n")
        self.assertTrue(asked, out)
        self.assertEqual(len(switch_lines(out.split("Apply this update?")[0], "gitlab")), 1, out)

    def test_us_inst_25_ac1_a_lock_with_no_host_counts_as_manual(self):
        lock = self.lock(self.project)
        del lock["options"]["host"]
        (self.project / "kitchen.lock").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
        result = self.update("--host", "github", "--dry-run")
        self.assertEqual(len(switch_lines(result.stdout.split("Dry run:")[0], "github")), 1, result.stdout)

    def test_us_inst_25_ac2_a_real_run_prints_the_line_again_when_it_finishes(self):
        before = self.kitchen_yml()
        result = self.update("--yes", "--host", "gitlab")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        out = result.stdout
        done = out.index("Updated Test Kitchen to")
        self.assertEqual(len(switch_lines(out[:done], "gitlab")), 1, out)   # in the plan
        self.assertEqual(len(switch_lines(out[done:], "gitlab")), 1, out)   # and after the run
        self.assertEqual(self.kitchen_yml(), before)
        self.assertEqual(self.lock(self.project)["options"]["host"], "gitlab")
        self.assertTrue((self.project / ".github/workflows/check.yml").is_file())  # the old host's files stay

    def test_us_inst_25_ac2_a_confirmed_update_prints_the_line_again_when_it_finishes(self):
        before = self.kitchen_yml()
        status, out, asked = self.run_in_pty(["update", "--source", str(self.source), "--host", "gitlab"], "y")
        self.assertTrue(asked, out)
        self.assertEqual(status, 0, out)
        done = out.index("Updated Test Kitchen to")
        self.assertEqual(len(switch_lines(out[:done], "gitlab")), 1, out)
        self.assertEqual(len(switch_lines(out[done:], "gitlab")), 1, out)
        self.assertEqual(self.kitchen_yml(), before)

    def test_us_inst_25_ac2_a_declined_update_stops_after_the_plan(self):
        before = test_init.snapshot(self.project)
        status, out, asked = self.run_in_pty(["update", "--source", str(self.source), "--host", "gitlab"], "n")
        self.assertTrue(asked, out)
        self.assertEqual(status, 1, out)
        self.assertIn("Stopped. Nothing was written.", out)
        self.assertEqual(len(switch_lines(out, "gitlab")), 1, out)  # the plan's, and no second one
        self.assertEqual(test_init.snapshot(self.project), before)

    def test_us_inst_28_ac1_no_line_without_a_host_change(self):
        self.set_host("gitlab")  # kitchen.yml disagrees with the installed host; the update is not asked to switch
        for flags in (["--host", "github"], []):
            for mode in (["--dry-run"], ["--yes"]):
                with self.subTest(flags=flags, mode=mode):
                    result = self.update(*flags, *mode)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertEqual(switch_lines(result.stdout), [], result.stdout)


class DoctorSwitchTests(HostSwitchCase):
    def fix_lines(self, out):
        """The lines under the WARN that names a different host."""
        lines = out.splitlines()
        start = next(i for i, line in enumerate(lines) if "says host" in line)
        fix = []
        for line in lines[start + 1:]:
            if not line.startswith("        "):
                break
            fix.append(line.strip())
        return fix

    def assert_both_directions(self, out, installed, other):
        fix = self.fix_lines(out)
        self.assertTrue(any("host:" in line and "kitchen.yml" in line and installed in line for line in fix), fix)
        self.assertTrue(any("update --host %s" % other in line for line in fix), fix)

    def test_us_inst_25_ac4_the_fix_offers_both_directions(self):
        self.set_host("gitlab")
        out = self.run_init(self.project, "doctor").stdout
        self.assertIn("says host gitlab, but the CI files installed are for github", out)
        self.assert_both_directions(out, "github", "gitlab")

    def test_us_inst_25_ac4_a_remote_naming_another_host_gets_the_same_fix(self):
        # The install writes a host: line (US-INST-29); delete it, so `doctor` falls back to detection
        # (INST-R20) and the origin remote decides.
        text = (self.project / "kitchen.yml").read_text(encoding="utf-8")
        lines = [line for line in text.splitlines() if not line.startswith("host:")]
        (self.project / "kitchen.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.git(self.project, "remote", "set-url", "origin", "https://gitlab.com/example/demo.git")
        out = self.run_init(self.project, "doctor").stdout
        self.assertIn("says host gitlab, but the CI files installed are for github", out)
        self.assert_both_directions(out, "github", "gitlab")

    def test_us_inst_25_ac4_a_lock_with_no_host_is_read_as_manual(self):
        lock = self.lock(self.project)
        del lock["options"]["host"]
        (self.project / "kitchen.lock").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
        self.set_host("github")
        out = self.run_init(self.project, "doctor").stdout
        self.assertIn("says host github, but the CI files installed are for manual", out)
        self.assert_both_directions(out, "manual", "github")

    # Not a criterion (no tag, by design): with no difference there is no such warning or fix.
    def test_no_warning_and_no_fix_when_the_hosts_agree(self):
        out = self.run_init(self.project, "doctor").stdout
        self.assertNotIn("says host", out)
        self.assertNotIn("update --host", out)


if __name__ == "__main__":
    unittest.main()
