"""US-CONF-19: `remote` in kitchen.yml names the git remote the workflow uses.

The loader (template/scripts/kitchen_lib.py) reads an optional `remote` key (CONF-R30):
absent or left without a value it is `origin`; otherwise it is a name of ASCII letters,
digits, `.`, `_`, and `-` that does not start with `-` or `.`, trimmed of surrounding
whitespace; anything else is an error that names the key and shows the value as parsed
(its Python `repr`). The key is also a known key (CONF-R31), and `--config` prints it.

Tests tagged `us_conf_19_ac1` check the default, `ac2` a given name, `ac3` the invalid
values, and `ac4` the known-keys list of the unknown-key error. What each script, the
guard, and `doctor` do with the setting belongs to other stories.

Run: python3 -m unittest discover -s tests -p 'test_conf_remote_setting.py'
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import SCRIPTS, Project, kitchen_yml  # noqa: E402

# Import the scripts under test without writing __pycache__ into template/ (init copies that folder).
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))
import kitchen_lib as kl  # noqa: E402

BASE = {"tests": ["tests/**"], "code": ["src/**"], "test_command": "run {files}", "host": "manual"}


def project(extra="", origin=True, **keys):
    """A throwaway project whose kitchen.yml is the fixture plus `extra` raw YAML lines."""
    p = Project(kitchen=kitchen_yml(**keys) + extra, origin=origin)
    return p


def config_lines(p):
    """`--config` output of the project: (exit code, list of lines)."""
    code, out = p.run("kitchen_lib.py", "--config")
    return code, out.splitlines()


def load_error(case, extra, **keys):
    """The ConfigError lines `load_config` raises for a kitchen.yml with `extra` appended."""
    p = project(extra, **keys)
    case.addCleanup(p.close)
    with case.assertRaises(kl.ConfigError) as e:
        kl.load_config(p.root)
    return str(e.exception).splitlines()


class DefaultRemoteTest(unittest.TestCase):
    """US-CONF-19/AC1: no `remote` key, or `remote:` left without a value, is `origin`."""

    def test_us_conf_19_ac1_an_absent_or_empty_remote_loads_as_origin(self):
        for extra in ("", "remote:\n"):
            for origin in (True, False):
                with self.subTest(extra=extra, origin=origin):
                    p = project(extra, origin=origin)
                    self.addCleanup(p.close)
                    self.assertEqual(kl.load_config(p.root).remote, "origin")

    def test_us_conf_19_ac1_the_config_command_prints_remote_origin(self):
        for extra in ("", "remote:\n"):
            with self.subTest(extra=extra):
                p = project(extra)
                self.addCleanup(p.close)
                code, lines = config_lines(p)
                self.assertEqual(code, 0, lines)
                self.assertEqual([x for x in lines if x.startswith("remote:")], ["remote: 'origin'"])
                # The line sits right after `host`, where CONF-R31 lists the key.
                keys = [x.split(":", 1)[0] for x in lines]
                self.assertEqual(keys.index("remote"), keys.index("host") + 1, keys)

    def test_us_conf_19_ac1_parse_config_and_a_hand_built_config_default_to_origin(self):
        self.assertEqual(kl.parse_config(dict(BASE)).remote, "origin")
        self.assertEqual(kl.parse_config(dict(BASE, remote=None)).remote, "origin")
        self.assertEqual(kl.Config(tests=["t/**"], code=["s/**"], test_command="run").remote, "origin")


class GivenRemoteTest(unittest.TestCase):
    """US-CONF-19/AC2: a valid `remote` is used, trimmed."""

    def test_us_conf_19_ac2_a_given_remote_is_loaded_and_printed(self):
        for extra in ("remote: upstream\n", 'remote: " upstream "\n', "remote: 'upstream\t'\n"):
            with self.subTest(extra=extra):
                p = project(extra)
                self.addCleanup(p.close)
                self.assertEqual(kl.load_config(p.root).remote, "upstream")
                code, lines = config_lines(p)
                self.assertEqual(code, 0, lines)
                self.assertEqual([x for x in lines if x.startswith("remote:")], ["remote: 'upstream'"])

    def test_us_conf_19_ac2_every_allowed_character_is_accepted(self):
        for name in ("r2", "my.remote", "a_b-c", "Upstream", "UPSTREAM", "a", "9lives", "x.y.z"):
            with self.subTest(name=name):
                self.assertEqual(kl.parse_config(dict(BASE, remote=name)).remote, name)

    def test_us_conf_19_ac2_digits_quoted_in_yaml_are_text_and_valid(self):
        p = project('remote: "123"\n')
        self.addCleanup(p.close)
        self.assertEqual(kl.load_config(p.root).remote, "123")

    def test_us_conf_19_ac2_parse_config_trims_the_name(self):
        self.assertEqual(kl.parse_config(dict(BASE, remote="  upstream\n")).remote, "upstream")


# (YAML text after `remote: `, the value as the loader parses it, in repr form).
INVALID = [
    ('""', "''"),
    ('"   "', "'   '"),
    ("-x", "'-x'"),
    ('".hidden"', "'.hidden'"),
    ('" -x "', "' -x '"),
    ("orígin", "'orígin'"),
    ('"a b"', "'a b'"),
    ('"a/b"', "'a/b'"),
    ('"a:b"', "'a:b'"),
    ('"٣"', "'٣'"),  # an Arabic-Indic digit: ASCII digits only
    ('"ａ"', "'ａ'"),  # a full-width letter: ASCII letters only
    ("123", "123"),
    ("yes", "True"),
    ("1.5", "1.5"),
    ("2026-12-11", "datetime.date(2026, 12, 11)"),
    ("[a]", "['a']"),
    ("{a: b}", "{'a': 'b'}"),
]


class InvalidRemoteTest(unittest.TestCase):
    """US-CONF-19/AC3: an invalid `remote` fails, naming the key and showing the value as parsed."""

    def check(self, lines, shown):
        self.assertEqual(len(lines), 1, lines)
        self.assertIn("`remote`", lines[0])
        self.assertIn(shown, lines[0])

    def test_us_conf_19_ac3_load_config_refuses_each_invalid_value(self):
        for text, shown in INVALID:
            with self.subTest(value=text):
                self.check(load_error(self, f"remote: {text}\n"), shown)

    def test_us_conf_19_ac3_parse_config_refuses_the_same_values_as_python_data(self):
        for value in ("", "   ", "-x", ".hidden", " -x ", "orígin", "a b", "٣", 123, True, 1.5, ["a"], {"a": "b"}):
            with self.subTest(value=value):
                with self.assertRaises(kl.ConfigError) as e:
                    kl.parse_config(dict(BASE, remote=value))
                self.check(str(e.exception).splitlines(), repr(value))

    def test_us_conf_19_ac3_the_config_command_exits_1_with_the_error(self):
        for text, shown in (('" -x "', "' -x '"), ("yes", "True"), ("orígin", "'orígin'")):
            with self.subTest(value=text):
                p = project(f"remote: {text}\n")
                self.addCleanup(p.close)
                code, lines = config_lines(p)
                self.assertEqual(code, 1, lines)
                self.assertEqual(len(lines), 1, lines)
                self.assertTrue(lines[0].startswith("ERROR"), lines)
                self.check(lines, shown)

    def test_us_conf_19_ac3_the_scripts_that_read_the_configuration_stop_with_the_error(self):
        p = project("remote: -x\n")
        self.addCleanup(p.close)
        for script, args in (("deliver.py", ("status",)), ("backlog_check.py", ())):
            with self.subTest(script=script):
                code, out = p.run(script, *args)
                self.assertNotEqual(code, 0, out)
                self.assertIn("`remote`", out)
                # The value, not just the key's name: today the key is reported as unknown.
                self.assertIn("'-x'", out)
                self.assertNotIn("unknown key", out)

    def test_us_conf_19_ac3_a_bad_remote_does_not_hide_other_problems(self):
        lines = load_error(self, "remote: -x\n", autonomy="always")
        self.assertEqual(len(lines), 2, lines)
        self.assertTrue(any("`remote`" in x and "'-x'" in x for x in lines), lines)
        self.assertTrue(any("`autonomy`" in x for x in lines), lines)
        self.assertFalse(any("unknown key" in x for x in lines), lines)


def known_keys(line):
    """The keys listed in an unknown-key error line: `... (known: a, b, c)`."""
    return line.split("(known: ", 1)[1].rstrip(")").split(", ")


class UnknownKeyListTest(unittest.TestCase):
    """US-CONF-19/AC4: `remote` is a known key, and the unknown-key error lists it."""

    def test_us_conf_19_ac4_a_misspelled_key_is_the_only_problem_and_remote_is_listed(self):
        lines = load_error(self, "remote: upstream\nremtoe: upstream\n")
        self.assertEqual(len(lines), 1, lines)
        self.assertIn("unknown key `remtoe`", lines[0])
        self.assertNotIn("unknown key `remote`", lines[0])
        self.assertIn("remote", known_keys(lines[0]))

    def test_us_conf_19_ac4_a_misspelled_remote_key_alone_is_reported_the_same_way(self):
        lines = load_error(self, "remtoe: upstream\n")
        self.assertEqual(len(lines), 1, lines)
        self.assertIn("unknown key `remtoe`", lines[0])
        self.assertIn("remote", known_keys(lines[0]))

    def test_us_conf_19_ac4_remote_follows_host_in_the_known_keys(self):
        self.assertIn("remote", kl.KNOWN_KEYS)
        self.assertEqual(kl.KNOWN_KEYS.index("remote"), kl.KNOWN_KEYS.index("host") + 1)

    def test_us_conf_19_ac4_the_config_command_reports_the_misspelled_key_only(self):
        p = project("remote: upstream\nremtoe: x\n")
        self.addCleanup(p.close)
        code, lines = config_lines(p)
        self.assertEqual(code, 1, lines)
        self.assertEqual(len(lines), 1, lines)
        self.assertIn("unknown key `remtoe`", lines[0])
        self.assertIn("remote", known_keys(lines[0]))


if __name__ == "__main__":
    unittest.main()
