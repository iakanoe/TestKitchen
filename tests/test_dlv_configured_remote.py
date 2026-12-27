"""Tests for US-DLV-46 (DLV-R72, DLV-R73, DLV-R74, CONF-R34): `deliver.py gate pr`, `gate merge`, and
`status` measure against, fetch, and report on the *configured* remote (CONF-R30), not always `origin`.

Every project here has two bare remotes with different histories, `origin` and `upstream`. A test that
names a remote runs with `remote: upstream` while `origin` is present and holds something else, so a
script that still reads `origin` gives the wrong answer; the default (no `remote` key) runs beside it,
with the roles swapped. `deliver.py` runs as a subprocess, the way CI and the guard run it; the host CLI
is the fake `gh` of tests/fakes. Nothing touches the network.

Tests tagged `us_dlv_46_acN` check criterion N of US-DLV-46.

Run: python3 -m unittest discover -s tests -p 'test_dlv_configured_remote.py'
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers.kitchen_project import Project, kitchen_yml, ticket  # noqa: E402

EPIC_DIR = "backlog/PAY-payments"
BRANCH = "us-pay-99-fixture"
STORY_PATH = f"{EPIC_DIR}/US-PAY-99-fixture.md"
TESTS = "tests/fixture.txt"
# The fixture project's own tests, one line per case for tests/helpers/junit_runner.py. The tags are
# assembled, so that this file carries no tag of a ticket that is not in this repository's backlog.
TAGGED = "".join(f"us_pay_{99}_ac{n}_case fail\n" for n in (1, 2))
GH_LIST = ["pr", "list", "--state", "open", "--json", "headRefName", "--limit", "1000"]


def add_upstream(p):
    """A second bare remote, `upstream`, holding `main` as `origin` does at the start."""
    bare = p.tmp / "upstream.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True, env=p.env())
    p.git("remote", "add", "upstream", str(bare))
    p.git("push", "-q", "upstream", "main")
    p.git("fetch", "-q", "upstream")


def config(remote, **extra):
    """kitchen.yml text with `remote: <remote>`, or with no `remote` key when it is None."""
    return kitchen_yml(**({"remote": remote} if remote else {}), **extra)


def moved_on(p, remote, base):
    """Push a commit on top of `base` (not in the ticket branch's history) to `remote`'s main."""
    newer = p.git("commit-tree", f"{base}^{{tree}}", "-p", base, "-m", "chore: newer main").strip()
    p.git("push", "-q", remote, f"{newer}:refs/heads/main")


def section(out, name):
    """The lines under a status heading, up to the blank line."""
    lines = out.split("\n")
    start = next(i for i, line in enumerate(lines) if line == name or line.startswith(name + " "))
    end = next((i for i in range(start + 1, len(lines)) if not lines[i].strip()), len(lines))
    return lines[start + 1:end]


# --- gate pr: the base (AC1) -----------------------------------------------------------------

class GatePrBaseCase(unittest.TestCase):
    """A `docs/notes` change request that changes `src/a.py`, from the point where `main` was."""
    REMOTE = "upstream"

    def setUp(self):
        self.p = Project(kitchen=config(self.REMOTE))
        self.addCleanup(self.p.close)
        add_upstream(self.p)
        self.base = self.p.head()
        self.p.git("checkout", "-q", "-b", "docs/notes")

    def change_request(self, code=True):
        """Commit the change (and its record); return the description file."""
        if code:
            self.p.write("src/a.py", "x = 1\n")
            self.p.commit("feat: change a")
        body = self.p.tmp / "body.md"
        body.write_text("## Ticket\n\nNone. Notes.\n")
        rc, out = self.p.run("deliver.py", "record", f"--body-file={body}", "--branch=docs/notes")
        self.assertEqual(rc, 0, out)
        self.p.commit("docs: delivery record")
        return body

    def gate(self, body, *args):
        return self.p.run("deliver.py", "gate", "pr", f"--body-file={body}", "--branch=docs/notes", *args)


class GatePrConfiguredRemoteTest(GatePrBaseCase):
    CHANGED = "changes code or tests (src/a.py"

    def test_us_dlv_46_ac1_without_base_the_gate_measures_from_the_configured_remotes_default_branch(self):
        body = self.change_request()
        # origin/main already holds the change: measured from there, the branch changed nothing.
        self.p.git("push", "-q", "origin", "HEAD:refs/heads/main")
        rc, out = self.gate(body)
        self.assertIn(self.CHANGED, out)

    def test_us_dlv_46_ac1_from_record_measures_from_the_configured_remote_too(self):
        self.change_request()
        self.p.git("push", "-q", "origin", "HEAD:refs/heads/main")
        rc, out = self.p.run("deliver.py", "gate", "pr", "--from-record", "--branch=docs/notes")
        self.assertIn(self.CHANGED, out)

    def test_us_dlv_46_ac1_an_explicit_base_is_used_as_it_is(self):
        # A guard for the `--base` path that AC1 leaves alone: it passes before the change, and keeps the
        # configured remote from replacing a base the caller named.
        body = self.change_request()
        self.p.git("push", "-q", "origin", "HEAD:refs/heads/main")
        self.p.git("remote", "remove", "upstream")
        rc, out = self.gate(body, f"--base={self.base}")
        self.assertIn(self.CHANGED, out)
        self.assertNotIn("NOTE", out)

    def test_us_dlv_46_ac1_the_remote_of_the_checkouts_kitchen_yml_is_the_configured_one(self):
        # The committed kitchen.yml (the revision the gate judges) has no `remote` key; the person
        # running the gate has `remote: upstream` in their checkout. The base is chosen from the checkout.
        self.p.write("kitchen.yml", config(None))
        self.p.commit("chore: no remote key")
        self.base = self.p.head()
        self.p.git("push", "-q", "upstream", "HEAD:refs/heads/main")
        body = self.change_request()
        self.p.git("push", "-q", "origin", "HEAD:refs/heads/main")
        self.p.write("kitchen.yml", config("upstream"), add=False)
        rc, out = self.gate(body)
        self.assertIn(self.CHANGED, out)

    def test_us_dlv_46_ac1_a_remote_without_the_default_branch_falls_back_to_the_local_branch_with_a_note(self):
        body = self.change_request(code=False)
        self.p.git("remote", "remove", "upstream")  # origin/main is still there
        rc, out = self.gate(body)
        self.assertEqual(rc, 0, out)
        self.assertIn("NOTE upstream/main does not exist: measuring from the local main branch", out)
        self.assertNotIn("origin/main", out)

    def test_us_dlv_46_ac1_with_neither_the_gate_fails_naming_the_configured_remote_and_asking_for_a_base(self):
        body = self.change_request(code=False)
        self.p.git("remote", "remove", "upstream")
        self.p.git("branch", "-m", "main", "trunk-renamed")
        rc, out = self.gate(body)
        self.assertEqual(rc, 1, out)
        self.assertIn("neither upstream/main nor a local main branch exists: pass --base=<rev>", out)
        self.assertNotIn("origin/main", out)


class GatePrDefaultRemoteTest(GatePrBaseCase):
    REMOTE = None

    def test_us_dlv_46_ac1_with_no_remote_key_the_base_is_origins_default_branch(self):
        body = self.change_request()
        # upstream/main holds the change (a script reading it would see nothing changed); origin/main does not.
        self.p.git("push", "-q", "upstream", "HEAD:refs/heads/main")
        rc, out = self.gate(body)
        self.assertIn("changes code or tests (src/a.py", out)

    def test_us_dlv_46_ac1_with_no_remote_key_the_note_and_the_failure_name_origin(self):
        body = self.change_request(code=False)
        self.p.git("remote", "remove", "origin")
        rc, out = self.gate(body)
        self.assertEqual(rc, 0, out)
        self.assertIn("NOTE origin/main does not exist: measuring from the local main branch", out)
        self.assertNotIn("upstream/main", out)
        self.p.git("branch", "-m", "main", "trunk-renamed")
        rc, out = self.gate(body)
        self.assertEqual(rc, 1, out)
        self.assertIn("neither origin/main nor a local main branch exists: pass --base=<rev>", out)


# --- gate merge (AC1 to AC4) -----------------------------------------------------------------

class MergeCase(unittest.TestCase):
    """`gate merge` on a pushed ticket branch that follows the workflow, against the fake `gh`."""
    REMOTE = "upstream"

    def setUp(self):
        self.name = self.REMOTE or "origin"
        self.p = Project(kitchen=config(self.REMOTE, host="github"))
        self.addCleanup(self.p.close)
        p = self.p
        add_upstream(p)
        self.base = p.head()
        p.git("checkout", "-q", "-b", BRANCH)
        p.write(STORY_PATH, ticket("US-PAY-99", title="Fixture story", status="in-progress"))
        p.commit("chore: start US-PAY-99")
        p.write(TESTS, TAGGED)
        p.commit("test: US-PAY-99 failing tests")
        p.write("src/fixture.py", "# implementation\n")
        p.write(TESTS, TAGGED.replace("fail", "pass"))
        p.write(STORY_PATH, ticket("US-PAY-99", title="Fixture story", status="done"))
        reviewed = p.commit("feat: US-PAY-99")
        self.description = (f"## Ticket\n\nUS-PAY-99 Fixture.\n\n## Plan\n\n| US-PAY-99/AC1 | t |\n| US-PAY-99/AC2 | t |\n\n"
                            "## Gaps found\n\n- None\n\n## Decisions\n\n- None\n\n## Platform changes\n\n- None\n\n"
                            f"## Test changes\n\n- {TESTS}: flipped\n\n## Review report\n\nReviewed commit: {reviewed}\n"
                            "CRITICAL: 0, WARNING: 0, SUGGESTION: 0\n")
        body = p.tmp / "body.md"
        body.write_text(self.description)
        rc, out = p.run("deliver.py", "record", f"--body-file={body}", f"--branch={BRANCH}", "--cr=7")
        self.assertEqual(rc, 0, out)
        p.commit("docs: delivery record")
        p.git("push", "-q", self.name, BRANCH)
        self.head = p.head()
        self.github()

    def github(self, **change):
        pr = {"number": 7, "state": "OPEN", "isDraft": False, "baseRefName": "main", "headRefName": BRANCH,
              "headRefOid": self.head, "mergeable": "MERGEABLE", "body": self.description, "url": "https://h/pr/7",
              "statusCheckRollup": [{"name": "check", "status": "COMPLETED", "conclusion": "SUCCESS"}]}
        pr.update(change)
        self.p.rules([{"cli": "gh", "args": ["pr", "view", "7"], "stdout": json.dumps(pr)}])

    def gate(self):
        return self.p.run("deliver.py", "gate", "merge", "7", f"--head={self.head}")


class MergeConfiguredRemoteTest(MergeCase):
    def test_us_dlv_46_ac1_the_merge_gate_measures_from_the_configured_remotes_default_branch(self):
        # origin/main already is the branch head: measured from there no freeze commit would be found.
        self.p.git("push", "-q", "origin", f"{self.head}:refs/heads/main")
        rc, out = self.gate()
        self.assertEqual(rc, 0, out)
        self.assertIn("PASS merge 7", out)

    def test_us_dlv_46_ac1_with_neither_branch_the_merge_gate_fails_naming_the_remote_and_asking_for_a_base(self):
        self.p.git("remote", "remove", "upstream")
        self.p.git("branch", "-m", "main", "trunk-renamed")
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("neither upstream/main nor a local main branch exists: pass --base=<rev>", out)
        self.assertNotIn("origin/main", out)
        self.assertNotIn("Traceback", out)

    def test_us_dlv_46_ac1_a_remote_that_never_existed_gives_a_failure_naming_it_and_no_traceback(self):
        # The fetch fails (AC3's failure), and the gate still resolves its base as AC1 says: the local
        # default branch, with the NOTE, so the verdict lists every failure and not only the first.
        self.p.git("remote", "remove", "upstream")  # origin/main is still there
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("NOTE upstream/main does not exist: measuring from the local main branch", out)
        self.assertIn("upstream/main", out)
        self.assertNotIn("origin/main", out)
        self.assertNotIn("Traceback", out)

    def test_us_dlv_46_ac2_a_branch_behind_the_configured_remotes_default_branch_fails(self):
        moved_on(self.p, "upstream", self.base)
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("the branch is behind upstream/main: merge it in, push, and wait for the check", out)

    def test_us_dlv_46_ac2_origin_moving_on_does_not_make_the_branch_behind(self):
        moved_on(self.p, "origin", self.base)
        rc, out = self.gate()
        self.assertEqual(rc, 0, out)
        self.assertIn("PASS merge 7", out)

    def test_us_dlv_46_ac3_a_configured_remote_that_cannot_be_fetched_fails(self):
        self.p.git("remote", "set-url", "upstream", str(self.p.tmp / "missing.git"))  # origin stays readable
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("cannot tell whether the branch is up to date with upstream/main", out)
        self.assertNotIn("origin/main", out)

    def test_us_dlv_46_ac4_a_change_request_the_host_cannot_merge_says_to_merge_the_configured_remote_in(self):
        self.github(mergeable="CONFLICTING")
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("cannot be merged (CONFLICTING)", out)
        self.assertIn("merge upstream/main into the branch, push, and wait for the check", out)
        self.assertNotIn("origin/main", out)


class MergeDefaultRemoteTest(MergeCase):
    REMOTE = None

    def test_us_dlv_46_ac1_with_no_remote_key_the_merge_gate_measures_from_origin(self):
        self.p.git("push", "-q", "upstream", f"{self.head}:refs/heads/main")  # upstream/main is the branch head
        rc, out = self.gate()
        self.assertEqual(rc, 0, out)
        self.assertIn("PASS merge 7", out)

    def test_us_dlv_46_ac2_with_no_remote_key_a_branch_behind_origin_fails_naming_it(self):
        moved_on(self.p, "origin", self.base)
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("the branch is behind origin/main: merge it in, push, and wait for the check", out)

    def test_us_dlv_46_ac3_with_no_remote_key_an_origin_that_cannot_be_fetched_fails_naming_it(self):
        self.p.git("remote", "set-url", "origin", str(self.p.tmp / "missing.git"))
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("cannot tell whether the branch is up to date with origin/main", out)

    def test_us_dlv_46_ac4_with_no_remote_key_the_cannot_be_merged_failure_names_origin(self):
        self.github(mergeable="CONFLICTING")
        rc, out = self.gate()
        self.assertEqual(rc, 1, out)
        self.assertIn("merge origin/main into the branch, push, and wait for the check", out)


# --- status (AC5, AC6) -----------------------------------------------------------------------

# Assembled, so that this file holds no mention of a decision that is not in this repository's backlog.
DEC = "DEC-PAY-" + "01"


def tickets():
    """Two in-progress stories, a blocked one, open and closed decisions and spikes."""
    return {
        f"{EPIC_DIR}/US-PAY-01-a.md": ticket("US-PAY-01", title="Busy upstream", status="in-progress"),
        f"{EPIC_DIR}/US-PAY-02-b.md": ticket("US-PAY-02", title="Busy origin", status="in-progress"),
        f"{EPIC_DIR}/US-PAY-03-c.md": ticket("US-PAY-03", title="Waiting", blocked_by=(DEC, "US-PAY-04")),
        f"{EPIC_DIR}/US-PAY-04-d.md": ticket("US-PAY-04", title="Finished", status="done"),
        f"{EPIC_DIR}/{DEC}-e.md": ticket(DEC, type="decision", assignee="human", title="Limits"),
        f"{EPIC_DIR}/SPK-PAY-01-f.md": ticket("SPK-PAY-01", type="spike", title="Probe", reqs=()),
        f"{EPIC_DIR}/SPK-PAY-02-g.md": ticket("SPK-PAY-02", type="spike", title="Closed probe", status="done", reqs=()),
        f"{EPIC_DIR}/SPK-PAY-03-h.md": ticket("SPK-PAY-03", type="spike", title="Parked probe", status="deferred", reqs=()),
    }


class StatusCase(unittest.TestCase):
    REMOTE = "upstream"
    HOST = "manual"

    def setUp(self, files=None):
        self.p = Project(files=files if files is not None else tickets(), kitchen=config(self.REMOTE, host=self.HOST))
        self.addCleanup(self.p.close)
        add_upstream(self.p)
        self.name = self.REMOTE or "origin"
        self.other = "origin" if self.REMOTE else "upstream"

    def push(self, remote, branch):
        """Push the current commit to `remote` as `branch`, and record it as the last fetch."""
        self.p.git("push", "-q", remote, f"HEAD:refs/heads/{branch}")
        self.p.git("fetch", "-q", remote)

    def status(self):
        rc, out = self.p.run("deliver.py", "status")
        self.assertEqual(rc, 0, out)
        return out


class StatusConfiguredRemoteTest(StatusCase):
    def test_us_dlv_46_ac5_in_progress_tickets_show_whether_their_branch_is_on_the_configured_remote(self):
        self.push("upstream", "us-pay-01-a")
        self.push("origin", "us-pay-02-b")
        out = self.status()
        self.assertEqual(section(out, "IN PROGRESS"), [
            "  US-PAY-01 Busy upstream (branch `us-pay-01-a`, on upstream)",
            "  US-PAY-02 Busy origin (branch `us-pay-02-b`, not on upstream)"])
        self.assertNotIn("on origin", out)

    def test_us_dlv_46_ac5_a_branch_that_was_never_fetched_is_not_on_the_remote(self):
        self.p.git("push", "-q", "upstream", "HEAD:refs/heads/us-pay-01-a")  # pushed, but no fetch after it
        self.p.git("update-ref", "-d", "refs/remotes/upstream/us-pay-01-a")
        out = self.status()
        self.assertIn("(branch `us-pay-01-a`, not on upstream)", out)

    def test_us_dlv_46_ac5_blocked_tickets_list_their_open_blockers_and_open_decisions_and_spikes_their_status(self):
        self.push("upstream", "us-pay-01-a")
        out = self.status()
        self.assertIn("(branch `us-pay-01-a`, on upstream)", section(out, "IN PROGRESS")[0])
        # US-PAY-04 is done, so only the decision is an open blocker.
        self.assertEqual(section(out, "BLOCKED"), ["  US-PAY-03 Waiting: blocked by " + DEC])
        self.assertEqual(section(out, "OPEN DECISIONS AND SPIKES"), [
            f"  {DEC} Limits (ready)", "  SPK-PAY-01 Probe (ready)"])


class StatusDefaultRemoteTest(StatusCase):
    REMOTE = None

    def test_us_dlv_46_ac5_with_no_remote_key_the_lines_say_on_origin_and_not_on_origin(self):
        self.push("origin", "us-pay-01-a")
        self.push("upstream", "us-pay-02-b")
        out = self.status()
        self.assertEqual(section(out, "IN PROGRESS"), [
            "  US-PAY-01 Busy upstream (branch `us-pay-01-a`, on origin)",
            "  US-PAY-02 Busy origin (branch `us-pay-02-b`, not on origin)"])


def claims():
    """Four ready stories; the tests claim some of them."""
    return {f"{EPIC_DIR}/US-PAY-0{n}-{c}.md": ticket(f"US-PAY-0{n}", title=title)
            for n, c, title in ((4, "a", "Claimed upstream"), (5, "b", "Open request"),
                                (6, "c", "Pushed to origin"), (7, "d", "Free"))}


class ReadyConfiguredRemoteTest(StatusCase):
    HOST = "github"

    def setUp(self):
        super().setUp(files=claims())

    def host_answers(self, *heads):
        # `status` also lists the open requests with their comments (US-DLV-51), so a host that answers
        # answers both listings.
        parked = ["pr", "list", "--state", "open", "--json", "number,headRefName,comments"]
        self.p.rules([{"cli": "gh", "args": GH_LIST, "stdout": json.dumps([{"headRefName": h} for h in heads])},
                      {"cli": "gh", "args": parked, "stdout": "[]"}])

    def host_fails(self):
        self.p.rules([{"cli": "gh", "args": GH_LIST, "stderr": "gh: network down", "exit": 1}])

    def test_us_dlv_46_ac6_ready_tickets_exclude_those_claimed_by_a_change_request_or_a_pushed_branch(self):
        self.push("upstream", "us-pay-04-a")
        self.push("origin", "us-pay-06-c")  # origin is not the configured remote: no claim
        self.host_answers("us-pay-05-b")
        out = self.status()
        self.assertEqual(section(out, "READY (in `next` order)"), ["  US-PAY-06 Pushed to origin", "  US-PAY-07 Free"])
        self.assertNotIn("NOTE", out)

    def test_us_dlv_46_ac6_an_unreadable_host_falls_back_to_the_last_fetch_of_the_configured_remote(self):
        self.push("upstream", "us-pay-04-a")
        self.push("origin", "us-pay-06-c")
        self.host_fails()
        out = self.status()
        self.assertIn("NOTE claimed branches read from the last fetch", out)
        self.assertEqual(section(out, "READY (in `next` order)"),
                         ["  US-PAY-05 Open request", "  US-PAY-06 Pushed to origin", "  US-PAY-07 Free"])

    def test_us_dlv_46_ac6_a_configured_remote_that_cannot_be_listed_falls_back_the_same_way(self):
        self.p.write("kitchen.yml", config("upstream", host="manual"), add=False)  # no host CLI to read
        self.push("upstream", "us-pay-04-a")
        self.push("origin", "us-pay-06-c")
        self.p.git("remote", "set-url", "upstream", str(self.p.tmp / "missing.git"))  # the fetch refs stay
        out = self.status()
        self.assertTrue(any(line.startswith("NOTE claimed branches read from the last fetch") for line in out.split("\n")), out)
        self.assertEqual(section(out, "READY (in `next` order)"),
                         ["  US-PAY-05 Open request", "  US-PAY-06 Pushed to origin", "  US-PAY-07 Free"])


class ReadyDefaultRemoteTest(StatusCase):
    REMOTE = None
    HOST = "github"

    def setUp(self):
        super().setUp(files=claims())

    def test_us_dlv_46_ac6_with_no_remote_key_the_fallback_reads_the_last_fetch_of_origin(self):
        self.push("origin", "us-pay-04-a")
        self.push("upstream", "us-pay-06-c")
        self.p.rules([{"cli": "gh", "args": GH_LIST, "stderr": "gh: network down", "exit": 1}])
        out = self.status()
        self.assertIn("NOTE claimed branches read from the last fetch", out)
        self.assertEqual(section(out, "READY (in `next` order)"),
                         ["  US-PAY-05 Open request", "  US-PAY-06 Pushed to origin", "  US-PAY-07 Free"])


if __name__ == "__main__":
    unittest.main()
