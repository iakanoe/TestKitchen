"""Tests for US-INST-30 (INST-R42, INST-R43, INST-R44, INST-R13, CONF-R30, CONF-R31): `doctor` compares the
installed host with `kitchen.yml`'s `host` only (AC1, AC2), accepts a valid `remote` and fails an invalid one
(AC3), and a new install lists `remote` commented out (AC4).

`init.py` runs as a subprocess against a throwaway project and a fake source, as tests/test_init.py does; its
fixtures are imported from that module (as a module, so its tests are not collected twice). The fake `gh` and
`glab` of that fixture both succeed; a test makes one of them fail to see which of the two `doctor` checked.

`doctor` is run here with `PYTHONIOENCODING=utf-8` and its output read as UTF-8: AC3 shows a value in its
Python `repr`, which can hold a non-ASCII letter, and the tests must not depend on the machine's locale.

Run: python3 -m unittest tests.test_init_doctor_host_remote -v
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_init  # noqa: E402  (its InitTestCase and helpers)

BASE = ('tests: ["tests/**"]\ncode: ["src/**"]\n'
        'test_command: "python3 -m pytest {files} --junitxml={report}"\n')
CLI_LINE = re.compile(r"\b(gh|glab) (signed in|not signed in|not installed)")


class DoctorCase(test_init.InitTestCase):
    def setUp(self):
        super().setUp()
        self.source = self.make_source("v1", "0.1.0")
        self.project = self.make_project()  # the origin is GitHub

    def installed(self, host=None):
        """Install for `host` (GitHub, the origin's host, when None); returns the project."""
        self.install(self.project, self.source, *(["--host", host] if host else []))
        return self.project

    def write_config(self, text):
        data = text if isinstance(text, bytes) else text.encode("utf-8")
        (self.project / "kitchen.yml").write_bytes(data)

    def make_cli_fail(self, name):
        """`gh` or `glab` runs but its `auth status` fails: `doctor` says `<name> not signed in`."""
        tool = self.tmp / "bin" / name
        tool.write_text("#!/bin/sh\nexit 1\n")
        tool.chmod(0o755)

    def doctor(self):
        env = dict(self.env, PYTHONIOENCODING="utf-8")
        result = subprocess.run([sys.executable, str(test_init.INIT), "doctor"], cwd=str(self.project), env=env,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=120, start_new_session=True)
        return result.returncode, result.stdout.decode("utf-8"), result.stderr.decode("utf-8")

    def lines(self, out, status):
        """The titles of the checklist lines with this status, without the status."""
        prefix = "  %s  " % status
        return [line[len(prefix):].strip() for line in out.splitlines() if line.startswith(prefix)]

    def fix_lines(self, out, title_part):
        """The indented lines under the checklist line that holds `title_part`."""
        lines = out.splitlines()
        start = next(i for i, line in enumerate(lines) if title_part in line)
        fix = []
        for line in lines[start + 1:]:
            if not line.startswith("        "):
                break
            fix.append(line.strip())
        return fix

    def cli_lines(self, out):
        return [m.group(0) for m in CLI_LINE.finditer(out)]


class HostComparisonTests(DoctorCase):
    def mismatch(self, lock_host, config_host):
        return "kitchen.yml says host %s, but the CI files installed are for %s" % (config_host, lock_host)

    def test_us_inst_30_ac1_the_warning_names_kitchen_yml_and_both_hosts(self):
        for lock_host, config_host in [("github", "gitlab"), ("github", "manual"), ("gitlab", "github"),
                                       ("gitlab", "manual")]:
            with self.subTest(lock=lock_host, config=config_host):
                self.setUp()
                self.installed(lock_host)
                self.write_config(BASE + "host: %s\n" % config_host)
                code, out, err = self.doctor()
                self.assertIn(self.mismatch(lock_host, config_host), self.lines(out, "WARN"), out)
                self.assertNotIn("origin remote", out)
                # The fix names the switch to the host `kitchen.yml` says (INST-R43, US-INST-25/AC4).
                fix = self.fix_lines(out, "says host")
                self.assertTrue(any("update --host %s" % config_host in line for line in fix), fix)

    def test_us_inst_30_ac1_the_cli_checked_is_the_host_kitchen_yml_names(self):
        self.installed("github")
        self.make_cli_fail("glab")  # `gh` signs in; `glab` does not
        self.write_config(BASE + "host: gitlab\n")
        code, out, err = self.doctor()
        self.assertIn("WARN  glab not signed in", out)
        self.assertEqual(self.cli_lines(out), ["glab not signed in"], out)  # not the lock's `gh`

    def test_us_inst_30_ac1_the_cli_checked_is_gh_when_kitchen_yml_says_github_on_a_gitlab_install(self):
        self.installed("gitlab")
        self.make_cli_fail("gh")
        self.write_config(BASE + "host: github\n")
        code, out, err = self.doctor()
        self.assertIn(self.mismatch("gitlab", "github"), self.lines(out, "WARN"), out)
        self.assertEqual(self.cli_lines(out), ["gh not signed in"], out)

    def test_us_inst_30_ac1_the_manual_host_checks_no_cli(self):
        self.installed("github")
        self.write_config(BASE + "host: manual\n")
        code, out, err = self.doctor()
        self.assertIn(self.mismatch("github", "manual"), self.lines(out, "WARN"), out)
        self.assertEqual(self.cli_lines(out), [], out)

    def test_us_inst_30_ac1_a_valid_host_is_compared_when_the_configuration_fails_otherwise(self):
        self.installed("github")
        self.write_config(BASE + "host: gitlab\nnot_a_key: 1\n")
        code, out, err = self.doctor()
        self.assertIn(self.mismatch("github", "gitlab"), self.lines(out, "WARN"), out)
        self.assertTrue(any("unknown key" in line for line in self.lines(out, "FAIL")), out)

    def test_us_inst_30_ac1_no_warning_when_the_hosts_agree(self):
        self.installed("github")
        code, out, err = self.doctor()
        self.assertNotIn("says host", out)
        self.assertEqual(self.cli_lines(out), ["gh signed in"], out)


class UnusableHostTests(DoctorCase):
    """AC2: no readable `kitchen.yml`, or no usable `host` in it, and an `origin` on another host than the lock's."""

    CASES = [
        ("kitchen.yml missing", None),
        ("not valid YAML", b"tests: [\n"),
        ("not a mapping", b"- tests\n- code\n"),
        ("not UTF-8 text", BASE.encode("utf-8") + b"# \xff\xfe\nhost: gitlab\n"),
        ("host absent", BASE),
        ("host left empty", BASE + "host:\n"),
        ("host an empty string", BASE + 'host: ""\n'),
        ("host not one of the three", BASE + "host: bitbucket\n"),
        ("host a list", BASE + "host: [github, gitlab]\n"),
        ("host a mapping", BASE + "host: {a: b}\n"),
        ("host a number", BASE + "host: 5\n"),
        ("host false", BASE + "host: false\n"),
        ("host zero", BASE + "host: 0\n"),
        ("host a near miss", BASE + "host: GitHub\n"),
        ("host with surrounding spaces", BASE + 'host: " github "\n'),
        ("host a list of one", BASE + "host: [gitlab]\n"),
    ]

    def watch_git(self):
        """Put a `git` on PATH that logs its arguments and then runs the real one; returns the log's path."""
        real = shutil.which("git", path=self.env["PATH"])
        shim_dir = self.tmp / "shim"
        shim_dir.mkdir(exist_ok=True)
        log = self.tmp / "git-calls.log"
        shim = shim_dir / "git"
        shim.write_text('#!/bin/sh\necho "$@" >> "%s"\nexec "%s" "$@"\n' % (log, real))
        shim.chmod(0o755)
        self.env["PATH"] = str(shim_dir) + os.pathsep + self.env["PATH"]
        log.write_text("")
        return log

    def assert_lock_host_checked(self, name, content):
        self.setUp()
        self.installed("github")
        # `origin` names GitLab, a different host than the lock's; `glab` would fail, `gh` signs in.
        self.git(self.project, "remote", "set-url", "origin", "https://gitlab.com/example/demo.git")
        self.make_cli_fail("glab")
        if content is None:
            (self.project / "kitchen.yml").unlink()
        else:
            self.write_config(content)
        log = self.watch_git()
        code, out, err = self.doctor()
        self.assertNotIn("Traceback", err, name)
        self.assertNotIn("says host", out, name)
        self.assertTrue(any(line.startswith("kitchen.yml") for line in self.lines(out, "FAIL")), out)
        self.assertEqual(self.cli_lines(out), ["gh signed in"], out)  # the lock's CLI, not the remote's
        self.assertNotIn("remote", log.read_text(encoding="utf-8"), "doctor read a git remote: " + name)

    def test_us_inst_30_ac2_a_manual_lock_checks_no_cli_whatever_origin_says(self):
        self.installed("manual")
        self.git(self.project, "remote", "set-url", "origin", "https://gitlab.com/example/demo.git")
        (self.project / "kitchen.yml").unlink()
        code, out, err = self.doctor()
        self.assertNotIn("Traceback", err)
        self.assertNotIn("says host", out)
        self.assertEqual(self.cli_lines(out), [], out)

    def test_us_inst_30_ac2_the_lock_decides_when_kitchen_yml_gives_no_usable_host(self):
        for name, content in self.CASES:
            with self.subTest(case=name):
                self.assert_lock_host_checked(name, content)


class RemoteSettingTests(DoctorCase):
    VALID = [
        ("absent", ""),
        ("left without a value", "remote:\n"),
        ("a name", "remote: upstream\n"),
        ("a name with surrounding spaces", 'remote: " upstream "\n'),
        ("a name with a tab and a newline around it", 'remote: "\tupstream\n"\n'),
        ("dots, underscores, and dashes", "remote: a.b_c-d\n"),
        ("digits first", "remote: 9x\n"),
    ]
    # (the value as written in YAML, the value as parsed): the failure shows the parsed value in its repr.
    INVALID = [
        ('" -x "', " -x "),
        ("yes", True),
        ('"orígin"', "orígin"),
        ('""', ""),
        ('"   "', "   "),
        (".hidden", ".hidden"),
        ("-x", "-x"),
        ("a/b", "a/b"),
        ('"has space"', "has space"),
        ("123", 123),
        ("1.5", 1.5),
        ("[a, b]", ["a", "b"]),
        ("2024-01-01", datetime.date(2024, 1, 1)),
    ]

    def test_us_inst_30_ac3_a_remote_the_setting_allows_is_not_an_unknown_key(self):
        for name, line in self.VALID:
            with self.subTest(remote=name):
                self.setUp()
                self.installed("github")
                self.write_config(BASE + "host: github\n" + line)
                code, out, err = self.doctor()
                self.assertIn("PASS  kitchen.yml valid", out)
                self.assertNotIn("unknown key", out)
                self.assertEqual(self.lines(out, "FAIL"), [], out)

    def test_us_inst_30_ac3_an_invalid_remote_fails_with_the_value_in_its_repr(self):
        for written, value in self.INVALID:
            with self.subTest(remote=written):
                self.setUp()
                self.installed("github")
                self.write_config(BASE + "host: github\nremote: " + written + "\n")
                code, out, err = self.doctor()
                self.assertNotIn("Traceback", err)
                fails = [line for line in self.lines(out, "FAIL") if line.startswith("kitchen.yml:")]
                self.assertEqual(len(fails), 1, out)
                self.assertIn("remote", fails[0])
                self.assertIn(repr(value), fails[0])
                self.assertNotIn("unknown key", fails[0])
                self.assertNotIn("PASS  kitchen.yml valid", out)
                self.assertEqual(code, 1, out)

    def test_us_inst_30_ac3_only_a_misspelled_key_is_reported_beside_a_valid_remote(self):
        self.installed("github")
        self.write_config(BASE + "host: github\nremote: upstream\nautonomy_: pr\n")
        code, out, err = self.doctor()
        fails = [line for line in self.lines(out, "FAIL") if line.startswith("kitchen.yml:")]
        self.assertEqual(len(fails), 1, out)
        self.assertIn("autonomy_", fails[0])
        self.assertNotIn("remote", fails[0])


class InstalledConfigTests(DoctorCase):
    def test_us_inst_30_ac4_a_new_install_lists_remote_commented_out_with_an_explanation(self):
        import yaml
        self.installed("github")
        text = (self.project / "kitchen.yml").read_text(encoding="utf-8")
        remote_lines = [line for line in text.splitlines() if line.lstrip().startswith("# remote:")]
        self.assertEqual(len(remote_lines), 1, text)
        # One line: `# remote: <example>   # optional: <what it does>`, as the other optional keys are written.
        self.assertRegex(remote_lines[0], r"^# remote: \S+   # optional: \S.*$")
        self.assertNotIn("remote", yaml.safe_load(text))
        self.assertEqual([line for line in text.splitlines() if line.startswith("remote:")], [])
        for key in ("check_command", "verify", "autonomy", "split_threshold", "self_contained_tickets",
                    "releases", "ignore"):
            self.assertTrue(any(line.startswith("# %s:" % key) for line in text.splitlines()), key)


if __name__ == "__main__":
    unittest.main()
