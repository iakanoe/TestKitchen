"""Tests for US-HOST-15 (HOST-R28, HOST-R29, HOST-R04, HOST-R05, CONF-R34): the branches the host
adapters list as claimed are the open change requests' branches plus the branches pushed to the
*configured* remote (CONF-R30), not always `origin`.

Every project here has two bare remotes with different branches: `origin` (the default) and
`upstream`. A test that names a remote runs with `remote: upstream` while `origin` is present, so
an adapter that still reads `origin` returns the wrong set; the default (no `remote` key) runs
beside it. `gh` and `glab` are the fakes of tests/fakes/fake_cli.py, which log every call, so
"no host CLI is called" and the exact paging are checked from the log. Adapters are built through
`hosts.get_host(cfg, root)`, as the scripts do.

Tests tagged `us_host_15_acN` check criterion N of US-HOST-15.

Run: python3 -m unittest discover -s tests -p 'test_host_configured_remote.py'
"""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import SCRIPTS, Project, kitchen_yml  # noqa: E402

# Import the scripts under test without writing __pycache__ into template/ (init copies that folder).
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))
import hosts  # noqa: E402
import kitchen_lib as kl  # noqa: E402

# What each remote holds. `origin` always has `main` (the fixture project pushes it).
ON_ORIGIN = {"main", "us-pay-09-on-origin"}
ON_UPSTREAM = {"trunk", "us-pay-10-on-upstream"}

GH_LIST = ["pr", "list", "--state", "open", "--json", "headRefName", "--limit", "1000"]
GL_LIST = ["mr", "list", "--output", "json", "--per-page", "100", "--page"]


def cfg(host, remote=None):
    """A configuration for `host`; `remote` None leaves the key out (the remote is then `origin`)."""
    data = {"tests": ["tests/**"], "code": ["src/**"], "test_command": "x", "host": host}
    if remote is not None:
        data["remote"] = remote
    return kl.parse_config(data)


class RemotesCase(unittest.TestCase):
    """A project whose `origin` and `upstream` both exist and hold different branches."""

    def setUp(self):
        self.p = Project()
        self.addCleanup(self.p.close)
        patcher = mock.patch.dict(os.environ, self.p.env(), clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.p.git("push", "-q", "origin", "HEAD:refs/heads/us-pay-09-on-origin")
        self.upstream = self.p.tmp / "upstream.git"
        subprocess.run(["git", "init", "-q", "--bare", str(self.upstream)], check=True, env=self.p.env())
        self.p.git("remote", "add", "upstream", str(self.upstream))
        for branch in sorted(ON_UPSTREAM):
            self.p.git("push", "-q", "upstream", f"HEAD:refs/heads/{branch}")

    def host(self, name, remote=None):
        return hosts.get_host(cfg(name, remote), self.p.root)

    def break_remote(self, name):
        """Make the remote exist but be unreadable (its URL points to a missing repository)."""
        self.p.git("remote", "set-url", name, str(self.p.tmp / "missing.git"))

    def gh_heads(self, *heads):
        self.p.rules([{"cli": "gh", "args": GH_LIST, "stdout": json.dumps([{"headRefName": h} for h in heads])}])

    def gl_pages(self, *pages):
        """One `glab mr list` page per argument (a list of source branch names), in page order."""
        self.p.rules([{"cli": "glab", "args": GL_LIST + [str(n)],
                       "stdout": json.dumps([{"source_branch": b} for b in page])}
                      for n, page in enumerate(pages, 1)])

    def calls(self):
        return [(c["cli"], c["args"]) for c in self.p.calls()]


class GitHubListingTest(RemotesCase):
    def test_us_host_15_ac1_open_branches_are_the_pull_request_heads_plus_the_configured_remotes_branches(self):
        # `us-pay-12-open-pr` is on no remote and `trunk` has no pull request: both still count.
        self.gh_heads("us-pay-12-open-pr")
        got = self.host("github", "upstream").open_branches()
        self.assertEqual(got, {"us-pay-12-open-pr"} | ON_UPSTREAM)
        self.assertEqual(self.calls(), [("gh", GH_LIST)])

    def test_us_host_15_ac1_with_no_remote_key_the_branches_of_origin_are_added(self):
        self.gh_heads("us-pay-12-open-pr")
        self.assertEqual(self.host("github").open_branches(), {"us-pay-12-open-pr"} | ON_ORIGIN)
        self.assertEqual(self.calls(), [("gh", GH_LIST)])


class GitLabListingTest(RemotesCase):
    FULL = [f"b{i}" for i in range(100)]

    def test_us_host_15_ac2_pages_are_read_until_a_short_page_and_the_configured_remotes_branches_are_added(self):
        self.gl_pages(self.FULL, ["us-pay-12-open-mr"])
        got = self.host("gitlab", "upstream").open_branches()
        self.assertEqual(got, set(self.FULL) | {"us-pay-12-open-mr"} | ON_UPSTREAM)
        self.assertEqual(self.calls(), [("glab", GL_LIST + ["1"]), ("glab", GL_LIST + ["2"])])

    def test_us_host_15_ac2_a_full_page_followed_by_an_empty_one_stops_after_the_second(self):
        self.gl_pages(self.FULL, [])
        got = self.host("gitlab", "upstream").open_branches()
        self.assertEqual(got, set(self.FULL) | ON_UPSTREAM)
        self.assertEqual([args[-1] for _, args in self.calls()], ["1", "2"])

    def test_us_host_15_ac2_a_page_of_99_is_short_and_ends_the_reading(self):
        # "fewer than 100 entries" is the boundary: 99 stops, 100 (above) continues.
        self.gl_pages(self.FULL[:99], ["never-read"])
        got = self.host("gitlab", "upstream").open_branches()
        self.assertEqual(got, set(self.FULL[:99]) | ON_UPSTREAM)
        self.assertEqual(self.calls(), [("glab", GL_LIST + ["1"])])

    def test_us_host_15_ac2_reading_stops_after_page_50_and_the_configured_remotes_branches_still_count(self):
        # A CLI that keeps returning full pages (the page limit of US-HOST-02/AC3 that AC2 cites).
        self.p.rules([{"cli": "glab", "args": GL_LIST, "stdout": json.dumps([{"source_branch": b} for b in self.FULL])}])
        got = self.host("gitlab", "upstream").open_branches()
        self.assertEqual(got, set(self.FULL) | ON_UPSTREAM)
        self.assertEqual([args[-1] for _, args in self.calls()], [str(n) for n in range(1, 51)])

    def test_us_host_15_ac2_with_no_remote_key_the_branches_of_origin_are_added(self):
        self.gl_pages(["us-pay-12-open-mr"])
        self.assertEqual(self.host("gitlab").open_branches(), {"us-pay-12-open-mr"} | ON_ORIGIN)


class ManualListingTest(RemotesCase):
    def test_us_host_15_ac3_open_branches_are_the_configured_remotes_branches_and_no_cli_is_called(self):
        got = self.host("manual", "upstream").open_branches()
        self.assertEqual(got, ON_UPSTREAM)
        self.assertFalse(got & ON_ORIGIN, "a branch of origin leaked into the result")
        self.assertEqual(self.p.calls(), [])

    def test_us_host_15_ac3_with_no_remote_key_they_are_the_branches_of_origin(self):
        self.assertEqual(self.host("manual").open_branches(), ON_ORIGIN)
        self.assertEqual(self.p.calls(), [])


class NoSuchRemoteTest(RemotesCase):
    def test_us_host_15_ac4_a_configured_remote_that_does_not_exist_lists_nothing_though_origin_exists(self):
        self.p.git("remote", "remove", "upstream")
        self.gh_heads("us-pay-12-open-pr")
        self.assertEqual(self.host("manual", "upstream").pushed_branches(), set())
        self.assertEqual(self.host("manual", "upstream").open_branches(), set())
        self.assertEqual(self.host("github", "upstream").open_branches(), {"us-pay-12-open-pr"})
        self.gl_pages(["us-pay-13-open-mr"])
        self.assertEqual(self.host("gitlab", "upstream").open_branches(), {"us-pay-13-open-mr"})

    def test_us_host_15_ac4_with_no_remote_key_and_no_origin_nothing_is_listed(self):
        self.p.git("remote", "remove", "origin")
        self.assertEqual(self.host("manual").pushed_branches(), set())
        self.assertEqual(self.host("manual").open_branches(), set())
        self.gh_heads("us-pay-12-open-pr")
        self.assertEqual(self.host("github").open_branches(), {"us-pay-12-open-pr"})

    def test_us_host_15_ac4_a_folder_that_is_not_a_git_repository_lists_nothing(self):
        bare = Project(git=False)
        self.addCleanup(bare.close)
        for remote in (None, "upstream"):
            with self.subTest(remote=remote):
                self.assertEqual(hosts.get_host(cfg("manual", remote), bare.root).pushed_branches(), set())


class UnreadableRemoteTest(RemotesCase):
    def listings(self, remote):
        """Every way to list, per host, with the fake CLI answering normally."""
        self.p.rules([{"cli": "gh", "args": GH_LIST, "stdout": json.dumps([{"headRefName": "us-pay-12-open-pr"}])},
                      {"cli": "glab", "args": GL_LIST + ["1"], "stdout": json.dumps([{"source_branch": "us-pay-13-open-mr"}])}])
        return [("manual pushed", lambda: self.host("manual", remote).pushed_branches()),
                ("manual open", lambda: self.host("manual", remote).open_branches()),
                ("github open", lambda: self.host("github", remote).open_branches()),
                ("gitlab open", lambda: self.host("gitlab", remote).open_branches())]

    def test_us_host_15_ac5_a_configured_remote_that_cannot_be_listed_raises_a_host_error_on_every_host(self):
        self.break_remote("upstream")  # origin stays readable: its branches must not stand in
        for what, call in self.listings("upstream"):
            with self.subTest(what=what):
                with self.assertRaises(hosts.HostError) as e:
                    call()
                self.assertIn("upstream", str(e.exception))

    def test_us_host_15_ac5_with_no_remote_key_an_origin_that_cannot_be_listed_raises_a_host_error(self):
        self.break_remote("origin")
        for what, call in self.listings(None):
            with self.subTest(what=what):
                with self.assertRaises(hosts.HostError) as e:
                    call()
                self.assertIn("origin", str(e.exception))


class WhichRemoteTest(RemotesCase):
    def test_us_host_15_ac6_the_setting_lists_only_that_remote_and_no_setting_lists_only_origin(self):
        # Through the real configuration loader, as `deliver.py` reads it.
        for remote, want in [("upstream", ON_UPSTREAM), (None, ON_ORIGIN)]:
            with self.subTest(remote=remote):
                self.p.write("kitchen.yml", kitchen_yml(**({"remote": remote} if remote else {})))
                config = kl.load_config(self.p.root)
                self.assertEqual(hosts.get_host(config, self.p.root).pushed_branches(), want)
                self.assertEqual(hosts.get_host(config, self.p.root).open_branches(), want)

    def test_us_host_15_ac6_a_host_built_with_no_loaded_configuration_lists_origin(self):
        self.assertIsNone(hosts.Host(self.p.root).cfg)
        self.assertEqual(hosts.Host(self.p.root).pushed_branches(), ON_ORIGIN)
        self.gh_heads("us-pay-12-open-pr")
        self.assertEqual(hosts.GitHub(self.p.root).open_branches(), {"us-pay-12-open-pr"} | ON_ORIGIN)


if __name__ == "__main__":
    unittest.main()
