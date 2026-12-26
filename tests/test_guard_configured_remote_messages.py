"""Tests for US-GRD-22 (CONF-R34, GRD-R39, GRD-R46): the guard's other messages and comments name the configured remote.

US-GRD-20 made the push denial and the help line of every denial name `<remote>`, the `remote` of
`kitchen.yml` (CONF-R30), and said the force-push ask and the texts of `glab mr create --push`
were listed by SPK-DLV-07. This story names `<remote>` in those and in the other messages that
tell an agent how to push:

- AC1: the force-push ask says the branch on `<remote>` is rewritten, and names no other remote;
- AC2: the `glab mr create --push`, `glab mr create --fill`, `gh repo sync`, and host-API denials
  name `git push [-u] <remote> <branch>`, and no other remote;
- AC3: with no `remote` key they read as they do today, with `origin`;
- AC4: when the project does not load, so the guard cannot know the remote, they name `origin`
  (the help line does the same, US-GRD-23/AC6);
- AC5: the comments and docstrings of the guard, and the CHANGELOG sentence, that named `origin`
  as the remote name the configured one;
- AC6: the installed root copy of the guard is the template's.

Tests tagged `us_grd_22_acN` check criterion N. Each message test runs the installed guard as
Claude Code does (a subprocess fed the PreToolUse JSON, in a throwaway project with the real
scripts, as tests/test_guard.py does), with `remote` unset and with `remote: upstream`.

Two criteria state a default (AC3, `origin` with no `remote` key; AC4, `origin` when nothing
loads). A hard-coded `origin` would satisfy such a test before the work, and `gate red` needs
each criterion to have a failing test, so each of those tests also changes the project (sets
`remote`, or repairs the load failure) and expects the message to follow: it shows the `origin`
comes from the absent or unreadable setting and not from a fixed text.

Run: python3 -m unittest tests.test_guard_configured_remote_messages -v
"""
import ast
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import ROOT, kitchen_yml  # noqa: E402
# Only functions and constants from the other test files, so the runner doesn't collect their classes twice.
from test_guard import B, GUARD, run_hook  # noqa: E402
from test_guard_configured_remote_fetch import (  # noqa: E402
    decisions, invalid_kitchen_yml, missing_script, other, project)

# The clause every ask of the guard carries, as the guard words it (playbooks/deliver.md, "Stop and ask").
STOP = "the delivery workflow stops for a person here (playbooks/deliver.md, \"Stop and ask\")"
ROOT_GUARD = ROOT / ".claude" / "hooks" / "guard.py"
CHANGELOG = ROOT / "CHANGELOG.md"


def texts(r):
    """The four refusal texts of AC2 with `r` as the remote: today's texts, where `r` is `origin`."""
    push = f"`git push [-u] {r} <branch>`"
    return {
        "glab-push": f"`glab mr create --push` pushes the branch; push with {push} first, then create the "
                     "merge request.",
        "glab-fill": "`glab mr create --fill` pushes the branch unless `--push=false` is given; push with "
                     f"{push} and pass the title and description yourself.",
        "gh-sync": "`gh repo sync <repository>` moves a branch on the host (with --force, resets it); branches "
                   f"change only through {push} and the gated merge.",
        "api": "This host API call merges, moves, or deletes a branch (a merge endpoint, a ref or its deletion, or "
               "a commit to a branch). The only merge is the gated command `python3 scripts/deliver.py "
               f"merge-command` prints, and the only push is {push}.",
    }


# Each message's commands. The host-API shapes are the ones that reach the message itself: a merge
# endpoint with a standalone `merge` word (`pulls/1/merge`) is denied by the plain-command rule first.
COMMANDS = {
    "glab-push": ["glab mr create --push", "glab mr create --push=true", "glab mr new --push",
                  "glab mr create --draft --push --title x"],
    "glab-fill": ["glab mr create --fill", "glab mr create -f", "glab mr new --fill --draft"],
    "gh-sync": ["gh repo sync owner/repo", "gh repo sync --force", "gh repo sync owner/repo --force"],
    "api": ["gh api -X POST repos/o/r/merges", "gh api -X PATCH repos/o/r/git/refs/heads/x -f sha=abc123",
            "gh api -X DELETE repos/o/r/git/refs/heads/x", "gh api -X POST repos/o/r/git/refs",
            "gh api -X PUT repos/o/r/contents/x"],
}
# The calls AC4 tries on a project that does not load: `glab mr create --push`, `--fill`, `gh repo sync`,
# and an API call on a ref reach their own refusal text there. A call whose text holds a standalone
# `merge` or `push` word is denied with the load error first (US-GRD-21/AC3), so it is not listed.
UNLOADED = {"glab-push": COMMANDS["glab-push"][:2], "glab-fill": COMMANDS["glab-fill"][:2],
            "gh-sync": COMMANDS["gh-sync"], "api": COMMANDS["api"][2:4]}


class RemoteCase(unittest.TestCase):
    """Runs each check with `remote` unset (origin) and with `remote: upstream`."""

    REMOTES = [None, "upstream"]

    def projects(self):
        for remote in self.REMOTES:
            p = project(remote)
            self.addCleanup(p.close)
            yield remote or "origin", other(remote or "origin"), p

    def check_messages(self, p, r, commands=None, expected=None):
        """Every command of `commands` (kind -> list) is denied with the text of `expected` (kind -> text)."""
        expected = expected or texts(r)
        for kind, calls in (commands or COMMANDS).items():
            for command, (got, reason) in decisions(p, calls):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertEqual(reason, expected[kind])


class ForcePushAskTest(RemoteCase):
    """US-GRD-22/AC1: the force-push ask names the remote whose branch is rewritten."""

    def forced(self, r):
        return [f"git push -f {r} {B}", f"git push --force {r} {B}", f"git push --force-with-lease {r} {B}",
                f"git push {r} +{B}", f"git push -u --force {r} {B}"]

    def test_us_grd_22_ac1_the_force_push_ask_names_the_configured_remote_and_no_other(self):
        for r, o, p in self.projects():
            for command, (got, reason) in decisions(p, self.forced(r)):
                with self.subTest(remote=r, command=command):
                    self.assertEqual(got, "ask", reason)
                    self.assertEqual(reason, f"This is a force push, which rewrites the branch on {r}; {STOP}.")
                    self.assertNotIn(o, reason)


class RefusalTextsTest(RemoteCase):
    """US-GRD-22/AC2, AC3: the four refusal texts name `git push [-u] <remote> <branch>`."""

    def test_us_grd_22_ac2_each_refusal_names_the_configured_remote_and_no_other(self):
        for r, _, p in self.projects():
            # The exact text holds `git push [-u] <remote> <branch>` and no other remote: the texts are
            # today's, with only the remote changed.
            self.check_messages(p, r)

    def test_us_grd_22_ac3_with_no_remote_key_each_refusal_reads_as_it_does_today_and_follows_the_setting(self):
        p = project(None)
        self.addCleanup(p.close)
        self.check_messages(p, "origin")
        # The `origin` is the default of the absent key, not a fixed text: the same project, once it
        # sets `remote`, names it.
        p.write("kitchen.yml", kitchen_yml(host="github", remote="upstream"), add=False)
        self.check_messages(p, "upstream")


class UnloadedProjectTest(unittest.TestCase):
    """US-GRD-22/AC4: when the project does not load, the refusals name `origin`, as the help line does."""

    def check_unloaded(self, break_it, repair):
        p = project("upstream")
        self.addCleanup(p.close)
        break_it(p)
        for kind, calls in UNLOADED.items():
            for command, (got, reason) in decisions(p, calls):
                with self.subTest(state="unloaded", command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertEqual(reason, texts("origin")[kind])
        # The guard names `origin` only because it cannot read `remote`: loaded again, the same
        # project names `upstream`.
        repair(p)
        for kind, calls in UNLOADED.items():
            for command, (got, reason) in decisions(p, calls):
                with self.subTest(state="loaded", command=command):
                    self.assertEqual(got, "deny", reason)
                    self.assertEqual(reason, texts("upstream")[kind])

    def test_us_grd_22_ac4_an_invalid_kitchen_yml_makes_each_refusal_name_origin(self):
        self.check_unloaded(
            invalid_kitchen_yml,
            lambda p: p.write("kitchen.yml", kitchen_yml(host="github", remote="upstream"), add=False))

    def test_us_grd_22_ac4_a_missing_script_makes_each_refusal_name_origin(self):
        hosts = ROOT / "template" / "scripts" / "hosts.py"
        self.check_unloaded(missing_script, lambda p: p.write("scripts/hosts.py", hosts.read_text(encoding="utf-8"),
                                                                add=False))


class CommentsTest(unittest.TestCase):
    """US-GRD-22/AC5: the comments, the docstring, and the CHANGELOG sentence name the configured remote."""

    def test_us_grd_22_ac5_the_comment_on_timeout_names_the_configured_remote(self):
        lines = GUARD.read_text(encoding="utf-8").splitlines()
        at = next(i for i, line in enumerate(lines) if line.startswith("TIMEOUT ="))
        start = at
        while start > 0 and lines[start - 1].startswith("#"):
            start -= 1
        comment = " ".join(line.lstrip("# ") for line in lines[start:at])
        self.assertIn("fetches", comment)
        self.assertIn("configured remote", comment)
        self.assertNotIn("origin", comment)

    def test_us_grd_22_ac5_the_docstring_of_the_glab_check_names_the_configured_remote(self):
        tree = ast.parse(GUARD.read_text(encoding="utf-8"))
        doc = ast.get_docstring(next(n for n in ast.walk(tree)
                                     if isinstance(n, ast.FunctionDef) and n.name == "guard_glab_create"))
        self.assertIn("git push [-u] <remote> <branch>", doc)
        self.assertNotIn("origin", doc)

    def test_us_grd_22_ac5_the_changelog_sentence_on_the_forced_push_names_the_configured_remote(self):
        sentence = re.search(r"A forced push still asks[^.]*\.", CHANGELOG.read_text(encoding="utf-8"))
        self.assertIsNotNone(sentence, "the CHANGELOG sentence about a forced push's ask is missing")
        self.assertNotIn("origin", sentence.group(0))
        self.assertIn("<remote>", sentence.group(0))


class RootCopyTest(unittest.TestCase):
    """US-GRD-22/AC6: after `init.py update --source .`, the root guard is the template's."""

    def test_us_grd_22_ac6_the_root_guard_equals_the_template_guard(self):
        self.assertEqual(ROOT_GUARD.read_bytes(), GUARD.read_bytes())

    def test_us_grd_22_ac6_the_root_guard_names_the_configured_remote_in_its_refusals(self):
        # What the byte comparison stands for: the file the project runs gives the new texts.
        p = project("upstream", files={".claude/hooks/guard.py": ROOT_GUARD.read_text(encoding="utf-8")})
        self.addCleanup(p.close)
        got, reason = run_hook(p, "glab mr create --push")
        self.assertEqual(got, "deny", reason)
        self.assertEqual(reason, texts("upstream")["glab-push"])
        got, reason = run_hook(p, f"git push --force upstream {B}")
        self.assertEqual(got, "ask", reason)
        self.assertIn("on upstream", reason)


if __name__ == "__main__":
    unittest.main()
