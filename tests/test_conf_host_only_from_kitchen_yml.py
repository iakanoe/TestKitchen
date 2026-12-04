"""US-CONF-18: the host comes only from kitchen.yml.

The loader (template/scripts/kitchen_lib.py) used to detect the host from the `origin`
URL when `host` was absent, and recorded that it had. Now `host` is required, the loader
reads no git state to choose it, and the loaded configuration says nothing about detection.

Tests tagged `us_conf_18_ac2` check the error for a missing host; those tagged
`us_conf_18_ac4` check that a given host is used whatever `origin` is, and that no
"was it detected" setting remains.

Run: python3 -m unittest discover -s tests -p 'test_conf_host_only_from_kitchen_yml.py'
"""
import dataclasses
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import SCRIPTS, Project, kitchen_yml  # noqa: E402

# Import the scripts under test without writing __pycache__ into template/ (init copies that folder).
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))
import kitchen_lib as kl  # noqa: E402

HOSTS = ("github", "gitlab", "manual")

# The three kinds of `origin` the old detection told apart, plus a URL it did not know.
# None means the project has no `origin` remote at all.
ORIGINS = {
    "github.com": "https://github.com/example/project.git",
    "gitlab": "https://gitlab.example.com/example/project.git",
    "other": "https://git.example.org/example/project.git",
    "none": None,
}

# Words that would name a "was the host detected" setting, in a field or in a `--config` key.
DETECTION_WORDS = ("detect", "source", "origin", "guess")


def project(kitchen, origin):
    """A throwaway project whose kitchen.yml is `kitchen` and whose `origin` is ORIGINS[origin]."""
    url = ORIGINS[origin]
    p = Project(kitchen=kitchen, origin=url is not None)
    if url is not None:
        p.git("remote", "set-url", "origin", url)
    return p


def without_host(null=False):
    """The fixture kitchen.yml with its `host` line removed, or left without a value (YAML null)."""
    text = kitchen_yml()
    assert "host: manual\n" in text
    return text.replace("host: manual\n", "host:\n" if null else "")


def fake_git_bin(folder, log):
    """A `git` first on PATH that logs each call's arguments, then runs the real git."""
    real = shutil.which("git")
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    wrapper = folder / "git"
    wrapper.write_text('#!/bin/sh\necho "$@" >> "%s"\nexec "%s" "$@"\n' % (log, real))
    wrapper.chmod(0o755)
    return folder


class MissingHostTest(unittest.TestCase):
    """US-CONF-18/AC2: no `host` (absent, or left without a value) is a configuration error."""

    def check_message(self, message):
        lines = message.splitlines()
        self.assertEqual(len(lines), 1, lines)
        self.assertIn("`host` is required", lines[0])
        for host in HOSTS:
            self.assertIn(host, lines[0])

    def test_us_conf_18_ac2_load_config_refuses_a_missing_host_whatever_the_origin_is(self):
        for null in (False, True):
            for origin in ORIGINS:
                with self.subTest(null=null, origin=origin):
                    p = project(without_host(null), origin)
                    self.addCleanup(p.close)
                    with self.assertRaises(kl.ConfigError) as e:
                        kl.load_config(p.root)
                    self.check_message(str(e.exception))

    def test_us_conf_18_ac2_parse_config_refuses_a_mapping_without_a_host(self):
        base = {"tests": ["tests/**"], "code": ["src/**"], "test_command": "run {files}"}
        for data in (base, dict(base, host=None)):
            with self.subTest(data=data):
                with self.assertRaises(kl.ConfigError) as e:
                    kl.parse_config(data)
                self.check_message(str(e.exception))

    def test_us_conf_18_ac2_the_committed_file_at_a_revision_is_refused_too(self):
        # `deliver.py gate pr` loads the configuration at a revision through this path.
        p = project(without_host(), "github.com")
        self.addCleanup(p.close)
        with self.assertRaises(kl.ConfigError) as e:
            kl.load_config(p.root, "HEAD")
        self.check_message(str(e.exception))

    def test_us_conf_18_ac2_the_config_command_exits_1_with_the_error(self):
        for origin in ORIGINS:
            with self.subTest(origin=origin):
                p = project(without_host(), origin)
                self.addCleanup(p.close)
                code, out = p.run("kitchen_lib.py", "--config")
                self.assertEqual(code, 1, out)
                self.assertEqual(len(out.splitlines()), 1, out)
                self.assertTrue(out.startswith("ERROR"), out)
                self.check_message(out)

    def test_us_conf_18_ac2_the_scripts_that_read_the_configuration_stop_with_the_error(self):
        p = project(without_host(), "github.com")
        self.addCleanup(p.close)
        for script, args in (("deliver.py", ("status",)), ("backlog_check.py", ())):
            with self.subTest(script=script):
                code, out = p.run(script, *args)
                self.assertNotEqual(code, 0, out)
                self.assertIn("`host` is required", out)

    # Boundaries, untagged: a value other than the three is US-CONF-05/AC2's error, which
    # lists the three hosts. An empty string is such a value; only YAML null counts as "left
    # without a value".
    def test_an_empty_or_unknown_host_is_an_error_that_lists_the_three_hosts(self):
        for value in ('""', "bitbucket"):
            with self.subTest(value=value):
                p = project(kitchen_yml().replace("host: manual\n", "host: %s\n" % value), "github.com")
                self.addCleanup(p.close)
                with self.assertRaises(kl.ConfigError) as e:
                    kl.load_config(p.root)
                message = str(e.exception)
                self.assertIn("`host` must be one of", message)
                for host in HOSTS:
                    self.assertIn(host, message)


class GivenHostTest(unittest.TestCase):
    """US-CONF-18/AC4: a given host is used whatever `origin` is; nothing says it was detected."""

    def test_us_conf_18_ac4_the_given_host_is_used_against_every_kind_of_origin(self):
        for host in HOSTS:
            for origin in ORIGINS:
                with self.subTest(host=host, origin=origin):
                    p = project(kitchen_yml(host=host), origin)
                    self.addCleanup(p.close)
                    self.assertEqual(kl.load_config(p.root).host, host)
                    code, out = p.run("kitchen_lib.py", "--config")
                    self.assertEqual(code, 0, out)
                    self.assertIn("host: %r" % host, out.splitlines())

    def test_us_conf_18_ac4_loading_makes_no_git_call_about_a_remote(self):
        p = project(kitchen_yml(host="gitlab"), "github.com")
        self.addCleanup(p.close)
        log = p.tmp / "git-calls.log"
        fake = fake_git_bin(p.tmp / "fake-git", log)
        code, out = p.run("kitchen_lib.py", "--config", PATH=str(fake) + os.pathsep + os.environ.get("PATH", ""))
        self.assertEqual(code, 0, out)
        self.assertIn("host: 'gitlab'", out)
        calls = log.read_text().splitlines() if log.exists() else []
        self.assertTrue(calls, "the fake git was never used, so this test proves nothing")
        for call in calls:
            self.assertNotIn("remote", call)
            self.assertNotIn("origin", call)

    def test_us_conf_18_ac4_a_folder_that_is_not_a_git_repository_loads(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "kitchen.yml").write_text(kitchen_yml(host="github"))
            self.assertEqual(kl.load_config(d).host, "github")

    # The detection half. It is what fails before the change: the loaded configuration
    # carried `host_detected`, and these checks refuse that name and any renamed copy of it.
    def test_us_conf_18_ac4_the_config_has_no_field_that_says_the_host_was_detected(self):
        names = [f.name for f in dataclasses.fields(kl.Config)]
        self.assertIn("host", names)
        for name in names:
            for word in DETECTION_WORDS:
                self.assertNotIn(word, name, "Config field %r" % name)

    def test_us_conf_18_ac4_a_loaded_config_holds_no_setting_that_says_the_host_was_detected(self):
        p = project(kitchen_yml(host="github"), "gitlab")
        self.addCleanup(p.close)
        cfg = kl.load_config(p.root)
        for name in vars(cfg):
            for word in DETECTION_WORDS:
                self.assertNotIn(word, name, "attribute %r" % name)

    def test_us_conf_18_ac4_the_config_output_has_no_line_about_how_the_host_was_chosen(self):
        p = project(kitchen_yml(host="github"), "gitlab")
        self.addCleanup(p.close)
        code, out = p.run("kitchen_lib.py", "--config")
        self.assertEqual(code, 0, out)
        keys = [line.split(":", 1)[0] for line in out.splitlines()]
        self.assertIn("host", keys)
        for key in keys:
            for word in DETECTION_WORDS:
                self.assertNotIn(word, key, "--config line %r" % key)


if __name__ == "__main__":
    unittest.main()
