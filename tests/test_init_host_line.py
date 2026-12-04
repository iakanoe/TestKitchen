"""Tests for US-INST-29 (INST-R38, INST-R39, CONF-R29): every install writes an uncommented `host: <host>`
line into `kitchen.yml`, with a comment on the same line that says whether the host was given with `--host`
or detected from the origin remote (and why); `doctor` fails a `kitchen.yml` with no `host` key; and the
loader reads the host the install wrote, whatever `origin` says afterwards.

`init.py` runs as a subprocess against a throwaway project and a fake source, as tests/test_init.py does;
its fixtures are imported from that module (as a module, so its tests are not collected twice). The AC5
tests give the fake source the real `template/scripts/kitchen_lib.py`, because they run
`scripts/kitchen_lib.py --config` inside the installed project.

Run: python3 -m unittest tests.test_init_host_line -v
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_init  # noqa: E402  (its InitTestCase and helpers)

ROOT = test_init.ROOT
KITCHEN_LIB = ROOT / "template" / "scripts" / "kitchen_lib.py"

DETECTED = "detected from the origin remote"
GIVEN = "given with --host"


def host_lines(text):
    """The uncommented `host:` lines of a kitchen.yml text."""
    return [line for line in text.splitlines() if line.startswith("host:")]


def commented_host_lines(text):
    return [line for line in text.splitlines() if line.lstrip().startswith("# host:")]


def plan_reason(stdout):
    """The reason the install plan prints for the host: `  host: github (origin is on github.com)`."""
    match = re.search(r"^  host: (\S+) \((.+?)\)", stdout, re.MULTILINE)
    assert match, "the install plan has no host line:\n" + stdout
    return match.group(1), match.group(2)


class HostLineCase(test_init.InitTestCase):
    def installed(self, origin, *extra, files=None, source=None):
        """Install into a new project with the given origin; returns (project, install result)."""
        source = source or self.make_source("src", "0.1.0")
        if files is None:
            project = self.make_project(origin=origin)
        else:
            project = self.make_project(origin=origin, files=files)
        return project, self.install(project, source, *extra)

    def written(self, project):
        return (project / "kitchen.yml").read_text(encoding="utf-8")

    def assert_detected(self, origin, host, files=None):
        project, result = self.installed(origin, files=files)
        text = self.written(project) if files is None else (project / "kitchen.yml.kitchen-new").read_text(encoding="utf-8")
        lines = host_lines(text)
        self.assertEqual(len(lines), 1, "want one uncommented host: line in\n" + text)
        self.assertEqual(commented_host_lines(text), [], "a host: line is still commented out in\n" + text)
        import yaml
        self.assertEqual(yaml.safe_load(text)["host"], host)
        plan_host, reason = plan_reason(result.stdout)
        self.assertEqual(plan_host, host)
        comment = lines[0].split("#", 1)[1]  # the comment is on the same line as the key
        self.assertIn(DETECTED, comment)
        self.assertIn(reason, comment)  # the same reason the plan shows (INST-R11)
        self.assertNotIn(GIVEN, comment)
        return project

    def assert_given(self, origin, host, files=None):
        project, _ = self.installed(origin, "--host", host, files=files)
        text = self.written(project) if files is None else (project / "kitchen.yml.kitchen-new").read_text(encoding="utf-8")
        lines = host_lines(text)
        self.assertEqual(len(lines), 1, "want one uncommented host: line in\n" + text)
        import yaml
        self.assertEqual(yaml.safe_load(text)["host"], host)
        comment = lines[0].split("#", 1)[1]
        self.assertIn(GIVEN, comment)
        self.assertNotIn(DETECTED, comment)
        return project


class DetectedHostLineTests(HostLineCase):
    def test_us_inst_29_ac1_github_origin_gives_github(self):
        self.assert_detected("https://github.com/example/demo.git", "github")

    def test_us_inst_29_ac1_gitlab_origin_gives_gitlab(self):
        self.assert_detected("git@gitlab.example.com:team/demo.git", "gitlab")

    def test_us_inst_29_ac1_gitlab_in_any_case_gives_gitlab(self):
        self.assert_detected("https://GitLab.example.com/x.git", "gitlab")

    def test_us_inst_29_ac1_another_url_gives_manual(self):
        self.assert_detected("https://git.example.com/x.git", "manual")

    def test_us_inst_29_ac1_no_origin_gives_manual(self):
        self.assert_detected(None, "manual")

    def test_us_inst_29_ac1_a_url_naming_both_gives_github(self):
        self.assert_detected("https://github.com/gitlab-org/x.git", "github")

    def test_us_inst_29_ac1_github_com_in_upper_case_gives_manual(self):
        self.assert_detected("https://GitHub.com/x.git", "manual")

    def test_us_inst_29_ac1_an_existing_kitchen_yml_gets_the_line_in_the_kitchen_new_copy(self):
        project = self.assert_detected("https://github.com/example/demo.git", "github",
                                       files={"kitchen.yml": "tests: [mine]\n"})
        self.assertEqual((project / "kitchen.yml").read_text(), "tests: [mine]\n")  # kept byte for byte


class GivenHostLineTests(HostLineCase):
    def test_us_inst_29_ac4_host_github_is_given(self):
        self.assert_given("https://gitlab.com/example/demo.git", "github")

    def test_us_inst_29_ac4_host_gitlab_is_given(self):
        self.assert_given("https://github.com/example/demo.git", "gitlab")

    def test_us_inst_29_ac4_host_manual_is_given(self):
        self.assert_given("https://github.com/example/demo.git", "manual")

    def test_us_inst_29_ac4_an_existing_kitchen_yml_gets_the_comment_in_the_kitchen_new_copy(self):
        project = self.assert_given("https://github.com/example/demo.git", "gitlab",
                                    files={"kitchen.yml": "tests: [mine]\n"})
        self.assertEqual((project / "kitchen.yml").read_text(), "tests: [mine]\n")


class DoctorHostTests(HostLineCase):
    def without_host(self, project):
        """kitchen.yml with its host line (commented or not) removed."""
        text = self.written(project)
        kept = [line for line in text.splitlines() if not line.lstrip().startswith(("host:", "# host:"))]
        (project / "kitchen.yml").write_text("\n".join(kept) + "\n", encoding="utf-8")

    def failure_lines(self, project):
        result = self.run_init(project, "doctor")
        # doctor indents its result lines (`  FAIL  kitchen.yml: ...`)
        return result, [line for line in result.stdout.splitlines()
                        if line.lstrip().startswith("FAIL") and "kitchen.yml:" in line]

    def assert_host_required(self, project):
        result, failures = self.failure_lines(project)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(len(failures), 1, result.stdout)
        # the criterion writes the key as `host`; the message may or may not wrap it in backticks
        self.assertRegex(failures[0], r"`?host`? is required")
        for words in ("github", "gitlab", "manual"):
            self.assertIn(words, failures[0])

    def test_us_inst_29_ac3_a_fresh_install_passes_the_configuration_check(self):
        project, _ = self.installed("https://github.com/example/demo.git")
        result = self.run_init(project, "doctor")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual([line for line in result.stdout.splitlines() if line.lstrip().startswith("FAIL")], [])

    def test_us_inst_29_ac3_no_host_key_fails_the_configuration_check(self):
        project, _ = self.installed("https://github.com/example/demo.git")
        self.without_host(project)
        self.assert_host_required(project)

    def test_us_inst_29_ac3_the_check_does_not_depend_on_the_origin(self):
        project, _ = self.installed(None)
        self.without_host(project)
        self.assert_host_required(project)

    def test_us_inst_29_ac3_another_hosts_origin_fails_the_same_way(self):
        project, _ = self.installed("https://gitlab.com/example/demo.git")
        self.without_host(project)
        self.assert_host_required(project)

    # Not a criterion (INST-R23, already true): a `host:` left without a value fails as an invalid host,
    # so the "required" message is only for the missing key.
    def test_a_host_left_without_a_value_still_fails_as_an_invalid_host(self):
        project, _ = self.installed("https://github.com/example/demo.git")
        self.without_host(project)
        with (project / "kitchen.yml").open("a", encoding="utf-8") as handle:
            handle.write("host:\n")
        result, failures = self.failure_lines(project)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(len(failures), 1, result.stdout)
        self.assertIn("host must be one of", failures[0])
        self.assertNotIn("host is required", failures[0])


class LoaderReadsTheWrittenHostTests(HostLineCase):
    def source_with_loader(self):
        return self.make_source("src", "0.1.0", overrides={
            "template/scripts/kitchen_lib.py": KITCHEN_LIB.read_text(encoding="utf-8")})

    def config_output(self, project):
        result = subprocess.run([sys.executable, "scripts/kitchen_lib.py", "--config"], cwd=str(project),
                                env=self.env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, universal_newlines=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def test_us_inst_29_ac5_a_changed_origin_leaves_the_installed_github_host(self):
        project, _ = self.installed("https://github.com/example/demo.git", source=self.source_with_loader())
        self.git(project, "remote", "set-url", "origin", "https://gitlab.com/example/demo.git")
        self.assertIn("host: 'github'", self.config_output(project).splitlines())

    def test_us_inst_29_ac5_a_changed_origin_leaves_the_installed_gitlab_host(self):
        project, _ = self.installed("git@gitlab.example.com:team/demo.git", source=self.source_with_loader())
        self.git(project, "remote", "set-url", "origin", "https://github.com/example/demo.git")
        self.assertIn("host: 'gitlab'", self.config_output(project).splitlines())


    def test_us_inst_29_ac5_a_changed_origin_leaves_the_installed_manual_host(self):
        project, _ = self.installed(None, source=self.source_with_loader())  # no origin: manual
        self.git(project, "remote", "add", "origin", "https://github.com/example/demo.git")
        self.assertIn("host: 'manual'", self.config_output(project).splitlines())


class HostLineTemplateTests(unittest.TestCase):
    """Not a criterion: the two comments keep kitchen.yml valid YAML with the host as a plain value."""

    def render(self, host_given):
        import yaml
        values = test_init.init.config_values("0.1.0", ["tests/**"], ["src/**"], "pytest {files} --junitxml={report}",
                                              "gitlab", host_given, "chosen with --host" if host_given else "origin is a GitLab URL")
        return yaml.safe_load(test_init.init.render(test_init.KITCHEN_TMPL.read_text(encoding="utf-8"), values))

    def test_a_given_host_renders_as_a_plain_value(self):
        self.assertEqual(self.render(True)["host"], "gitlab")

    def test_a_detected_host_renders_as_a_plain_value(self):
        self.assertEqual(self.render(False)["host"], "gitlab")


if __name__ == "__main__":
    unittest.main()
