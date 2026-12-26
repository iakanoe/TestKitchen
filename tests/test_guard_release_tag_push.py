"""Tests for US-GRD-23 (GRD-R48, CONF-R33, CONF-R06, CONF-R07): the guard lets an agent push a plain release tag.

Under `autonomy: merge` (the default) the guard lets `git push <remote> vX.Y.Z` through for an annotated
local tag whose commit is reachable from `<remote>/<default>` (AC1, AC4); under `pr` and `supervised` it
denies every word of that form and names `autonomy` (AC2); it denies the forced and odd forms of a tag
push (AC3, AC6); and a word of the form `vX.Y.Z` is never a branch push (AC5). The tests of a branch push
that US-GRD-20 used to hold (the shapes that go through, and the ones that do not) are in
tests/test_guard_configured_remote_push.py, tagged AC5 and AC6.

Tests tagged `us_grd_23_acN` check criterion N. Each runs the installed guard as Claude Code does (a
subprocess fed the PreToolUse JSON, in a throwaway project with a bare local `origin`, as
tests/test_guard.py does), with `remote` unset and with `remote: upstream` where the remote is named.
A denial test is paired with a control, the plain push of a good tag, which must be allowed in the same
test: it makes the test fail for the missing behavior rather than pass because every tag was denied,
and it catches a guard that denies every tag.

Run: python3 -m unittest tests.test_guard_release_tag_push -v
"""
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml  # noqa: E402
# Only functions and constants from the other test files, so the runner doesn't collect their classes twice.
from test_guard import B, guard_files, run_hook  # noqa: E402
from test_guard_configured_remote_fetch import (  # noqa: E402
    LOAD_FAILURE, decisions, invalid_kitchen_yml, other)
from test_guard_configured_remote_push import OPTIONS, add_remote, point_head  # noqa: E402

GOOD = "v1.2.3"
# The words of AC4, one per reason (`fetch` and `not on` come with `<remote>/<default>`).
REASONS = ["no local tag", "lightweight", "not a commit", "same name as a local branch", "fetch", "not on",
           "cannot read"]
# The generic forms AC6 denies, with a tag-shaped word (AC3 lists them as denied by AC6).
GENERIC = ["{r} :{t}", "{r} refs/tags/{t}", "{r} {t}:refs/heads/main", "{r} 'v1.*'", "--delete {r} {t}",
           "--tags {r}", "--follow-tags {r} {t}", "--all {r}", "--mirror {r}", "{r} HEAD", "--no-verify {r} {t}"]


def project(remote=None, autonomy=None):
    """A project with the guard installed, the local branch B, `remote` and `autonomy` in kitchen.yml when
    given, that remote added (holding `main`), and the annotated tag GOOD at the tip of `main`."""
    extra = {}
    if remote is not None:
        extra["remote"] = remote
    if autonomy is not None:
        extra["autonomy"] = autonomy
    p = Project(files=guard_files(), kitchen=kitchen_yml(host="github", **extra))
    p.git("branch", "-f", B, "HEAD")
    add_remote(p, remote or "origin")
    p.git("tag", "-a", GOOD, "-m", "Release 1.2.3")
    return p


class TagCase(unittest.TestCase):
    """Runs each check with `remote` unset (origin) and with `remote: upstream`."""

    REMOTES = [None, "upstream"]

    def projects(self, autonomy=None):
        for remote in self.REMOTES:
            p = project(remote, autonomy)
            self.addCleanup(p.close)
            yield remote or "origin", other(remote or "origin"), p

    def decide(self, p, commands, **kwargs):
        return decisions(p, commands, **kwargs)

    def assertAll(self, p, commands, expected, **kwargs):
        for command, (got, reason) in self.decide(p, commands, **kwargs):
            with self.subTest(command=command):
                self.assertEqual(got, expected, f"{command!r}: {reason}")

    def assertControl(self, p, r, tag=GOOD, **kwargs):
        """The plain push of a good tag goes through (the control of a denial test)."""
        got, reason = run_hook(p, f"git push {r} {tag}", **kwargs)
        self.assertEqual(got, "allow", f"the control `git push {r} {tag}` must be allowed: {reason}")

    def assertDenied(self, p, commands, r, *, has=(), lacks=(), control=True, **kwargs):
        for command, (got, reason) in self.decide(p, commands, **kwargs):
            with self.subTest(command=command):
                self.assertEqual(got, "deny", f"{command!r}: {reason}")
                for word in has:
                    self.assertIn(word, reason, command)
                for word in lacks:
                    self.assertNotIn(word, reason, command)
        if control:
            self.assertControl(p, r, **kwargs)

    def commit(self, p, message="local work"):
        """A commit on `main` that no remote has, so the tag made on it is not on `<remote>/main`."""
        p.git("commit", "-q", "--allow-empty", "-m", message)


class AllowedTagPushTest(TagCase):
    """US-GRD-23/AC1: the tag pushes that go through, and the limits of the form."""

    def test_us_grd_23_ac1_an_annotated_tag_on_the_default_branch_goes_through_with_every_option(self):
        for autonomy in (None, "merge"):
            for r, _, p in self.projects(autonomy):
                calls = [f"git push {r} {GOOD}"]
                for opt in OPTIONS:
                    calls += [f"git push {opt} {r} {GOOD}", f"git push {r} {opt} {GOOD}", f"git push {r} {GOOD} {opt}"]
                calls += [f"git push -n -q -v {r} {GOOD}", f"git push --dry-run --quiet --verbose {r} {GOOD}",
                          f"git fetch {r} && git push {r} {GOOD}"]
                self.assertAll(p, calls, "allow")

    def test_us_grd_23_ac1_versions_of_the_form_go_through(self):
        for r, _, p in self.projects():
            names = ["v0.0.0", "v0.2.0", "v1.0.0", "v10.20.30"]
            for name in names:
                p.git("tag", "-a", name, "-m", "release")
            self.assertAll(p, [f"git push {r} {name}" for name in names], "allow")

    def test_us_grd_23_ac1_the_tag_at_the_tip_and_on_an_older_commit_goes_through_from_a_subfolder(self):
        for r, _, p in self.projects():
            p.git("commit", "-q", "--allow-empty", "-m", "second")
            p.git("push", "-q", r, "main")
            p.git("fetch", "-q", r)
            p.git("tag", "-a", "v1.2.4", "-m", "tip")
            (p.root / "src").mkdir()
            for cwd in (None, p.root / "src"):
                self.assertAll(p, [f"git push {r} {GOOD}", f"git push {r} v1.2.4"], "allow", cwd=cwd)

    def test_us_grd_23_ac1_a_default_branch_taken_from_the_remote_head_and_a_master_default_go_through(self):
        for r, _, p in self.projects():
            point_head(p, r, "trunk")
            self.assertAll(p, [f"git push {r} {GOOD}"], "allow")
        for r, _, p in self.projects():
            p.git("branch", "-m", "main", "master")
            p.git("push", "-q", r, "master")
            p.git("push", "-q", r, ":main")
            p.git("fetch", "-q", "--prune", r)
            self.assertAll(p, [f"git push {r} {GOOD}"], "allow")

    def test_us_grd_23_ac1_an_annotated_tag_of_an_annotated_tag_goes_through(self):
        for r, _, p in self.projects():
            p.git("-c", "advice.nestedTag=false", "tag", "-a", "v2.0.0", f"refs/tags/{GOOD}", "-m", "again")
            self.assertAll(p, [f"git push {r} v2.0.0"], "allow")

    def test_us_grd_23_ac1_a_word_that_is_no_tag_word_is_a_branch_denied_when_it_does_not_exist(self):
        quoted_newline = 'git push {r} "v1.2.3\n"'
        for r, _, p in self.projects():
            words = ["v01.2.3", "v1.02.3", "v1.2.03", "v1.2.3.4", "v1.2", "V1.2.3", "v1.2.3-rc1"]
            for name in words:
                p.git("tag", "-a", name, "-m", "not a tag word")
            p.git("tag", "-a", "v\u0661.\u0662.\u0663", "-m", "Arabic-Indic digits")
            calls = [f"git push {r} {name}" for name in words]
            calls += ["git push {r} 'v\u0661.\u0662.\u0663'".format(r=r), quoted_newline.format(r=r)]
            self.assertDenied(p, calls, r, has=("local branch",))

    def test_us_grd_23_ac1_a_push_from_another_checkout_or_to_another_remote_is_denied(self):
        for r, o, p in self.projects():
            self.assertDenied(p, [f"git push {o} {GOOD}", f"git push -u {o} {GOOD}", f"git push {o} {GOOD} -n",
                                  f"git push {GOOD}", "git push", f"git push elsewhere {GOOD}"], r)
            self.assertDenied(p, [f"git push {r} {GOOD}"], r, control=False, cwd=p.tmp)
            self.assertControl(p, r)


class AutonomyTagPushTest(TagCase):
    """US-GRD-23/AC2: under `pr` and `supervised` every word of the form `vX.Y.Z` is denied, naming `autonomy`."""

    def calls(self, r, o):
        extra = ["-u", "--set-upstream", "-f", "--force", "--force-with-lease", "--force-if-includes",
                 "--force-w"]
        calls = [f"git push {r} {GOOD}", f"git push {r} {GOOD} {GOOD}", f"git push {r} {GOOD} v1.2.4",
                 f"git push {r} {GOOD} {B}", f"git push {r} {B} {GOOD}", f"git push {r} +{GOOD}", f"git push {r} v1.2.5", f"git push {r} v9.9.9"]
        calls += [f"git push {opt} {r} {GOOD}" for opt in OPTIONS + extra]
        calls += [f"git push {r} {GOOD} {opt}" for opt in OPTIONS + extra]
        return calls

    def test_us_grd_23_ac2_every_tag_word_is_denied_and_the_message_names_autonomy_and_its_value(self):
        for autonomy in ("pr", "supervised"):
            for r, o, p in self.projects(autonomy):
                p.git("tag", "v1.2.5")              # a lightweight tag: the autonomy denial still comes first
                p.git("tag", "-a", "v1.2.4", "-m", "r")
                self.assertDenied(p, self.calls(r, o), r, has=("autonomy", f"autonomy: {autonomy}"),
                                  lacks=("lightweight", "no local tag"), control=False)

    def test_us_grd_23_ac2_a_word_that_is_no_tag_word_gets_the_branch_denial_not_the_autonomy_one(self):
        for autonomy in ("pr", "supervised"):
            for r, _, p in self.projects(autonomy):
                self.assertDenied(p, [f"git push {r} v01.2.3", f"git push {r} v1.2"], r, has=("local branch",),
                                  lacks=("autonomy",), control=False)

    def test_us_grd_23_ac2_under_merge_the_same_good_tag_goes_through(self):
        for r, _, p in self.projects("merge"):
            self.assertControl(p, r)


class ForcedAndOddTagPushTest(TagCase):
    """US-GRD-23/AC3: under `merge`, the forced forms, `-u`, several tags, and a tag with a branch are denied."""

    def calls(self, r):
        p_calls = [f"git push -f {r} {GOOD}", f"git push --force {r} {GOOD}", f"git push --force-with-lease {r} {GOOD}",
                   f"git push --force-with-lease=x {r} {GOOD}", f"git push --force-if-includes {r} {GOOD}",
                   f"git push --force-w {r} {GOOD}", f"git push {r} +{GOOD}", f"git push -f {r} +{GOOD}",
                   f"git push -u {r} {GOOD}", f"git push --set-upstream {r} {GOOD}", f"git push {r} {GOOD} -u",
                   f"git push {r} {GOOD} v1.2.4", f"git push {r} {GOOD} {GOOD}", f"git push {r} v1.2.4 {GOOD}",
                   f"git push {r} {GOOD} {B}", f"git push {r} {B} {GOOD}"]
        return p_calls

    def test_us_grd_23_ac3_each_form_is_denied_and_a_forced_tag_push_is_denied_not_asked(self):
        for r, _, p in self.projects("merge"):
            p.git("tag", "-a", "v1.2.4", "-m", "r")
            self.assertDenied(p, self.calls(r), r)

    def test_us_grd_23_ac3_with_no_autonomy_key_the_same_forms_are_denied(self):
        for r, _, p in self.projects():
            p.git("tag", "-a", "v1.2.4", "-m", "r")
            self.assertDenied(p, self.calls(r), r)


class TagReasonTest(TagCase):
    """US-GRD-23/AC4: the first reason that applies is named, in the order of the criterion."""

    def assertReason(self, p, r, word, tag, *, has=(), lacks_after=True, **kwargs):
        """`git push <r> <tag>` is denied, the message names the tag and `word`, and no other reason's word."""
        command = f"git push {r} {tag}"
        got, reason = run_hook(p, command, **kwargs)
        self.assertEqual(got, "deny", f"{command!r}: {reason}")
        self.assertIn(tag, reason)
        self.assertIn(word, reason)
        for h in has:
            self.assertIn(h, reason)
        if lacks_after:
            for other_word in REASONS:
                # `fetch` and `cannot read` can appear in a hint or in git's own text; the rest are the guard's.
                if other_word != word and other_word not in ("fetch", "cannot read"):
                    self.assertNotIn(other_word, reason, f"{command!r} names {word!r}, not {other_word!r}")

    def test_us_grd_23_ac4_the_reasons_about_the_tag_and_the_branch_in_their_order(self):
        for r, _, p in self.projects("merge"):
            tree = p.git("rev-parse", "HEAD^{tree}").strip()
            p.git("tag", "v3.0.1")                                                   # lightweight
            p.git("tag", "v3.0.2", tree)                                             # lightweight, of a tree
            p.git("tag", "-a", "v3.0.3", tree, "-m", "tree")                         # annotated, of a tree
            p.git("-c", "advice.nestedTag=false", "tag", "-a", "v3.0.4", "refs/tags/v3.0.3", "-m", "again")
            for name in ("v3.0.5", "v3.0.6", "v3.0.7", "v3.0.8"):
                p.git("branch", name, "HEAD")
            p.git("tag", "-a", "v3.0.5", "-m", "r")                                  # tag and branch share the name
            p.git("tag", "v3.0.6")                                                   # lightweight and a branch
            p.git("tag", "-a", "v3.0.7", tree, "-m", "tree")                         # not a commit and a branch
            # v3.0.8: a branch and no tag at all
            self.assertReason(p, r, "no local tag", "v3.0.0")
            self.assertReason(p, r, "no local tag", "v3.0.8")                        # before the branch reason
            self.assertReason(p, r, "lightweight", "v3.0.1")
            self.assertReason(p, r, "lightweight", "v3.0.2")                         # before `not a commit`
            self.assertReason(p, r, "lightweight", "v3.0.6")                         # before the branch reason
            self.assertReason(p, r, "not a commit", "v3.0.3")
            self.assertReason(p, r, "not a commit", "v3.0.4")                        # through a nested tag
            self.assertReason(p, r, "not a commit", "v3.0.7")                        # before the branch reason
            self.assertReason(p, r, "same name as a local branch", "v3.0.5")
            self.assertControl(p, r)

    def test_us_grd_23_ac4_a_missing_remote_tracking_ref_says_fetch_with_the_ref(self):
        for r, _, p in self.projects("merge"):
            tree = p.git("rev-parse", "HEAD^{tree}").strip()
            p.git("tag", "-a", "v3.0.3", tree, "-m", "tree")
            p.git("branch", "v3.0.5", "HEAD")
            p.git("tag", "-a", "v3.0.5", "-m", "r")
            p.git("update-ref", "-d", f"refs/remotes/{r}/main")
            self.assertReason(p, r, "fetch", GOOD, has=(f"{r}/main",))
            # The tag's own reasons come first, before the ref is read.
            self.assertReason(p, r, "not a commit", "v3.0.3")
            self.assertReason(p, r, "same name as a local branch", "v3.0.5")
            self.assertReason(p, r, "no local tag", "v3.0.0")

    def test_us_grd_23_ac4_a_tag_whose_commit_is_not_on_the_default_branch_says_not_on_with_the_names(self):
        for r, _, p in self.projects("merge"):
            self.commit(p)
            p.git("tag", "-a", "v3.1.0", "-m", "ahead")
            p.git("tag", "-a", "v3.1.1", "-m", "ahead")
            p.git("branch", "v3.1.1", "HEAD")
            self.assertReason(p, r, "not on", "v3.1.0", has=(f"not on {r}/main",))
            self.assertReason(p, r, "same name as a local branch", "v3.1.1")         # before reachability
            self.assertControl(p, r)                                                 # GOOD is still on the ref
            p.git("push", "-q", r, "main")
            p.git("fetch", "-q", r)
            self.assertAll(p, [f"git push {r} v3.1.0"], "allow")

    def test_us_grd_23_ac4_the_default_branch_follows_the_remote_head_and_a_missing_main(self):
        for r, _, p in self.projects("merge"):
            point_head(p, r, "trunk")
            self.commit(p)
            p.git("tag", "-a", "v3.2.0", "-m", "ahead")
            self.assertReason(p, r, "not on", "v3.2.0", has=(f"not on {r}/trunk",))
        # Neither `main` nor `master` exists anywhere: `<remote>/main` is the missing ref.
        for r, _, p in self.projects("merge"):
            p.git("update-ref", "-d", f"refs/remotes/{r}/main")
            p.git("branch", "-m", "main", "other")
            self.assertReason(p, r, "fetch", GOOD, has=(f"{r}/main",))
        # Only `master` exists, and it lacks the commit.
        for r, _, p in self.projects("merge"):
            p.git("branch", "-m", "main", "master")
            p.git("push", "-q", r, "master")
            p.git("push", "-q", r, ":main")
            p.git("fetch", "-q", "--prune", r)
            self.commit(p)
            p.git("tag", "-a", "v3.2.1", "-m", "ahead")
            self.assertReason(p, r, "not on", "v3.2.1", has=(f"not on {r}/master",))

    def test_us_grd_23_ac4_a_local_branch_named_like_the_remote_tracking_ref_is_not_that_ref(self):
        for r, _, p in self.projects("merge"):
            # The short name `<remote>/main` is also a local branch here; only the real ref counts.
            p.git("branch", f"{r}/main", "HEAD")
            p.git("update-ref", "-d", f"refs/remotes/{r}/main")
            self.assertReason(p, r, "fetch", GOOD, has=(f"{r}/main",))
        for r, _, p in self.projects("merge"):
            self.commit(p)
            p.git("tag", "-a", "v3.3.0", "-m", "ahead")
            p.git("branch", f"{r}/main", "HEAD")                                     # at the tag's commit
            self.assertReason(p, r, "not on", "v3.3.0", has=(f"not on {r}/main",))

    def test_us_grd_23_ac4_a_git_failure_says_cannot_read_with_the_error_at_the_step_where_it_fails(self):
        for r, _, p in self.projects("merge"):                                        # reading the tag object
            p.git("tag", "-a", "v3.4.0", "-m", "r")
            p.git("branch", "v3.4.0", "HEAD")                                        # a later reason would apply
            oid = p.git("rev-parse", "refs/tags/v3.4.0").strip()
            obj = p.root / ".git" / "objects" / oid[:2] / oid[2:]
            os.chmod(obj, 0o644)
            obj.write_text("not an object")
            self.assertReason(p, r, "cannot read", "v3.4.0")
            self.assertRegex(run_hook(p, f"git push {r} v3.4.0")[1], r"(?i)error|fatal|corrupt|unable")
        for r, _, p in self.projects("merge"):                                        # the refs cannot be read at all
            (p.root / ".git" / "packed-refs").write_text("not a ref line\n")
            self.assertReason(p, r, "cannot read", GOOD)
            self.assertRegex(run_hook(p, f"git push {r} {GOOD}")[1], r"(?i)error|fatal|packed-refs")
        for r, _, p in self.projects("merge"):                                        # the ref names a missing object
            ref = p.root / ".git" / "refs" / "remotes" / r / "main"
            ref.write_text("1" * 40 + "\n")
            self.assertReason(p, r, "cannot read", GOOD)
            self.assertRegex(run_hook(p, f"git push {r} {GOOD}")[1], r"(?i)error|fatal|not a valid")
        for r, _, p in self.projects("merge"):                                        # the walk meets a missing commit
            # The tag's commit is a root commit that exists and peels; `<remote>/main` resolves; the walk down
            # from the ref meets the missing first commit. git answers `--is-ancestor` with exit 1 and an error
            # on stderr here, so exit 1 alone is not "not an ancestor": the guard must read the error.
            first = p.git("rev-parse", "HEAD").strip()
            self.commit(p)
            p.git("push", "-q", r, "main")
            p.git("fetch", "-q", r)
            root = p.git("commit-tree", "HEAD^{tree}", "-m", "root").strip()
            p.git("tag", "-a", "v3.6.0", root, "-m", "root")
            os.remove(p.root / ".git" / "objects" / first[:2] / first[2:])
            self.assertReason(p, r, "cannot read", "v3.6.0", has=("Could not read",))

    def test_us_grd_23_ac4_not_found_and_not_an_ancestor_are_never_cannot_read(self):
        for r, _, p in self.projects("merge"):
            self.commit(p)
            p.git("tag", "-a", "v3.5.0", "-m", "ahead")
            self.assertReason(p, r, "not on", "v3.5.0")                              # not an ancestor
            p.git("update-ref", "-d", f"refs/remotes/{r}/main")
            self.assertReason(p, r, "fetch", "v3.5.0")                               # ref not found
            self.assertReason(p, r, "no local tag", "v3.5.1")                        # tag not found

    def test_us_grd_23_ac4_a_call_that_creates_the_tag_and_pushes_it_is_denied(self):
        for r, _, p in self.projects("merge"):
            self.assertDenied(p, [f"git tag -a v4.0.0 -m release && git push {r} v4.0.0",
                                  f"git tag v4.0.0; git push {r} v4.0.0"], r)
            self.assertEqual(p.git("tag", "-l", "v4.0.0").strip(), "")


class BranchWordTest(TagCase):
    """US-GRD-23/AC5: a branch named `vX.Y.Z` is never allowed; every other branch word goes through."""

    NOT_TAG_WORDS = ["v1.2", "v01.2.3", "v1.2.3-rc1", "V1.2.3", "1.2.3", "latest"]

    def test_us_grd_23_ac5_a_local_branch_named_like_a_tag_is_denied(self):
        for autonomy, word in (("merge", "no local tag"), ("pr", "autonomy: pr"), ("supervised", "autonomy: supervised")):
            for r, _, p in self.projects(autonomy):
                p.git("branch", "v2.0.0", "HEAD")
                p.git("branch", "v1.2.3", "HEAD")                                    # GOOD's name, a branch too
                self.assertDenied(p, [f"git push {r} v2.0.0"], r, has=(word,), control=False)
                # AC3 denies these forms and AC3 and AC4 give no order between them, so only the denial is fixed.
                self.assertDenied(p, [f"git push -u {r} v2.0.0", f"git push --set-upstream {r} v2.0.0"], r,
                                  control=False)
                if autonomy == "merge":
                    self.assertAll(p, [f"git push {r} {GOOD}"], "deny")             # the tag and the branch share it

    def test_us_grd_23_ac5_every_other_branch_word_goes_through_whatever_autonomy_is(self):
        for autonomy in (None, "merge", "pr", "supervised"):
            for r, _, p in self.projects(autonomy):
                for word in self.NOT_TAG_WORDS:
                    p.git("branch", word, "HEAD")
                    p.git("tag", "-a", word, "-m", "same name as the branch")        # a tag of the name changes nothing
                calls = []
                for word in self.NOT_TAG_WORDS:
                    calls += [f"git push {r} {word}", f"git push -u {r} {word}", f"git push --set-upstream {r} {word}"]
                for opt in OPTIONS:
                    calls += [f"git push {opt} {r} latest", f"git push {r} {opt} latest", f"git push -u {r} latest {opt}",
                              f"git push --set-upstream {opt} {r} latest"]
                self.assertAll(p, calls, "allow")


class GenericFormTest(TagCase):
    """US-GRD-23/AC6: a tag-shaped example of each generic form is denied; a non-tag word is a branch word."""

    def test_us_grd_23_ac6_a_tag_shaped_example_of_each_generic_form_is_denied(self):
        for r, _, p in self.projects("merge"):
            self.assertDenied(p, [f"git push {form.format(r=r, t=GOOD)}" for form in GENERIC], r)
        for autonomy in ("pr", "supervised"):
            for r, _, p in self.projects(autonomy):
                self.assertAll(p, [f"git push {form.format(r=r, t=GOOD)}" for form in GENERIC], "deny")

    def test_us_grd_23_ac6_a_word_that_is_not_a_tag_word_is_a_branch_even_when_a_local_tag_has_its_name(self):
        for autonomy in (None, "pr"):
            for r, _, p in self.projects(autonomy):
                for word in BranchWordTest.NOT_TAG_WORDS:
                    p.git("tag", "-a", word, "-m", "a tag, not a branch")
                self.assertDenied(p, [f"git push {r} {word}" for word in BranchWordTest.NOT_TAG_WORDS], r,
                                  has=("local branch",), control=autonomy is None)


class StaysLiveTest(TagCase):
    """Criteria of other tickets that a tag push is also held to."""

    def test_us_grd_20_ac3_a_push_setting_on_the_configured_remote_denies_a_tag_push_until_it_is_removed(self):
        for r, o, p in self.projects("merge"):
            for name, value in (("push", "HEAD:refs/heads/main"), ("mirror", "true")):
                key = f"remote.{r}.{name}"
                p.git("config", key, value)
                got, reason = run_hook(p, f"git push {r} {GOOD}")
                self.assertEqual(got, "deny", reason)
                self.assertIn(key, reason)
                p.git("config", "--unset", key)
                self.assertControl(p, r)
                p.git("config", f"remote.{o}.{name}", value)                         # another remote's setting
                self.assertControl(p, r)
                p.git("config", "--unset", f"remote.{o}.{name}")

    def test_us_grd_03_ac3_a_tag_push_from_another_checkout_is_denied(self):
        for r, _, p in self.projects("merge"):
            got, reason = run_hook(p, f"git push {r} {GOOD}", cwd=p.tmp)
            self.assertEqual(got, "deny", reason)
            self.assertControl(p, r)

    def test_us_grd_21_ac3_a_tag_push_is_denied_with_the_load_error_when_kitchen_yml_is_invalid(self):
        for r, _, p in self.projects("pr"):
            invalid_kitchen_yml(p)
            got, reason = run_hook(p, f"git push {r} {GOOD}")
            self.assertEqual(got, "deny", reason)
            self.assertIn(LOAD_FAILURE, reason)
            self.assertNotIn("autonomy: pr", reason)

    def test_us_grd_21_ac2_a_tag_word_stays_a_plain_branch_word_in_a_fetch(self):
        for r, _, p in self.projects("merge"):
            # The fetch names a tag-shaped word as a branch word; the call names a push, so the rule applies.
            self.assertAll(p, [f"git fetch {r} {GOOD} && git push {r} {B}",
                               f"git pull --ff-only {r} {GOOD} && git push {r} {B}"], "allow")


if __name__ == "__main__":
    unittest.main()
