"""Tests for US-GRD-15 (GRD-R35, DEC-GRD-04 option a): a host API call that may write to branch
protection is denied, sandbox mode included: on GitHub, `gh api` to a branch's protection (and
paths under it), to repository rulesets (and paths under them), and `gh api graphql` with one of
six mutations; on GitLab, `glab api` to a project's protected branches (and paths under it).

"May write" is US-GRD-06/AC4's reading (a method other than GET, fields or a form, input,
graphql). A read of the same address stays allowed (US-GRD-06/AC1), asserted `allow` outright
so another rule's ask cannot hide a wrong denial.

The hook runs as in tests/test_guard.py: the guard as a subprocess fed the PreToolUse JSON, in a
throwaway project. The sandbox opt-in is `KITCHEN_GUARD_SANDBOX=1`, which `run_hook(...,
sandbox=True)` sets; it turns asks into allows but never a denial.

Run: python3 -m unittest tests.test_guard_protection_api -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

# The ways a call may write (US-GRD-06/AC4), put in front of or behind an address.
GH_WRITES = ["gh api -X PUT {a}", "gh api -X DELETE {a}", "gh api --method PATCH {a}", "gh api -X POST {a}",
             "gh api {a} -f x=y", "gh api {a} -F x=y", "gh api {a} --input body.json",
             # the method after the address, attached, lower case, or with `=`; fields that make a GET write
             "gh api {a} -X DELETE", "gh api {a} --method=PUT", "gh api {a} -XPUT", "gh api -X put {a}",
             "gh api -X GET {a} -f x=y"]
GLAB_WRITES = [w.replace("gh api", "glab api") for w in GH_WRITES]
# The same call in the shapes a shell command comes in: quoted address, after a chain, in a pipeline,
# behind a variable assignment, inside `bash -c`. Applied to a few addresses of each host.
SHAPES = ["gh api -X PUT '{a}'", 'gh api -X PUT "{a}"', "cd /tmp && gh api -X PUT {a}", "true; gh api -X PUT {a}",
          "echo x | gh api {a} --input -", "FOO=1 gh api -X PUT {a}", "bash -c 'gh api -X PUT {a}'",
          "false || gh api -X PUT {a}"]
GLAB_SHAPES = [w.replace("gh api", "glab api") for w in SHAPES]

# Subpaths GitHub documents under a branch's protection (ticket Notes).
PROTECTION_SUBS = ["", "/required_status_checks", "/required_status_checks/contexts", "/enforce_admins",
                   "/required_pull_request_reviews", "/required_signatures", "/restrictions",
                   "/restrictions/users", "/restrictions/apps", "/restrictions/teams"]
MUTATIONS = ["createBranchProtectionRule", "updateBranchProtectionRule", "deleteBranchProtectionRule",
             "createRepositoryRuleset", "updateRepositoryRuleset", "deleteRepositoryRuleset"]


def calls(templates, addresses):
    return [t.format(a=a) for a in addresses for t in templates]


def mutation_calls(m):
    """One mutation in the forms a graphql call comes in."""
    q = "mutation { %s(input: {}) { clientMutationId } }"
    v = "mutation($i: %sInput!) { %s(input: $i) { clientMutationId } }" % (m[0].upper() + m[1:], m)
    return [
        # variables, and a query over several lines
        "gh api graphql -f query='%s' -f i=x" % v,
        "gh api graphql -f query='mutation {\n  %s(input: {})\n  { clientMutationId }\n}'" % m,
        "gh api graphql -f query='mutation(\n  $i: X!\n) {\n  %s(input: $i) { clientMutationId }\n}' -f i=x" % m,
        "gh api graphql -f query='%s'" % (q % m),
        "gh api graphql -F query='%s'" % (q % m),
        "gh api graphql --raw-field query='%s'" % (q % m),
        "gh api graphql --field query='%s'" % (q % m),
        "gh api graphql -f query='mutation{%s(input:{}){clientMutationId}}'" % m,
        "gh api graphql -f query='mutation { gone: %s(input: {}) { clientMutationId } }'" % m,
        "gh api graphql -f query='mutation Do { %s (input: {}) { clientMutationId } }'" % m,
        "gh api graphql -f query='mutation { addComment(input: {}) { clientMutationId } "
        "%s(input: {}) { clientMutationId } }'" % m,
        'gh api graphql -f query="mutation { %s(input: {}) { clientMutationId } }"' % m,
        "gh api -X POST -R o/r graphql -f query='%s'" % (q % m),
    ]


# --- AC1: branch protection (GitHub REST) --------------------------------------------------------
AC1 = calls(GH_WRITES, ["repos/o/r/branches/main/protection" + s for s in PROTECTION_SUBS])
AC1 += calls(GH_WRITES[:2], ["repos/{owner}/{repo}/branches/{branch}/protection",
                             "repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins",
                             "repos/o/r/branches/feature%2Fx/protection",
                             "repos/o/r/branches/feature/x/protection"])
AC1 += calls(SHAPES, ["repos/o/r/branches/main/protection", "repos/o/r/branches/main/protection/enforce_admins"])
AC1_READS = [
    "gh api repos/o/r/branches/main/protection",
    "gh api -X GET repos/o/r/branches/main/protection/required_status_checks",
    "gh api repos/o/r/branches/main",                 # the branch, not its protection
    "gh api repos/o/r/branches/protection",           # a branch named protection
    "gh api repos/o/r/rules/branches/main",           # rules that apply to a branch: a read-only endpoint
    "gh api repos/{owner}/{repo}/branches/{branch}/protection",
]

# --- AC2: rulesets (GitHub REST) -------------------------------------------------------------------
AC2 = calls(GH_WRITES, ["repos/o/r/rulesets", "repos/o/r/rulesets/42", "repos/{owner}/{repo}/rulesets"])
AC2 += calls(SHAPES, ["repos/o/r/rulesets", "repos/o/r/rulesets/42"])
AC2_READS = ["gh api repos/o/r/rulesets", "gh api repos/o/r/rulesets/42", "gh api repos/{owner}/{repo}/rulesets",
             "gh api repos/o/r/rules/branches/main"]

# --- AC3: GraphQL mutations -------------------------------------------------------------------------
AC3 = [c for m in MUTATIONS for c in mutation_calls(m)]
AC3_STILL_ASK = [
    "gh api graphql -f query='mutation { addComment(input: {}) { clientMutationId } }'",
    "gh api graphql -f query='mutation { deleteBranchProtectionRuleFoo(input: {}) { clientMutationId } }'",
    "gh api graphql -f query='mutation { xcreateRepositoryRuleset(input: {}) { clientMutationId } }'",
    # Out of reach: a query read from a file cannot be read here, so it asks as any graphql call does.
    "gh api graphql -F query=@protect.graphql",
    "gh api graphql --input protect.json",
    # A listed name inside a field of a call that is no graphql call is no mutation.
    "gh api -X POST repos/o/r/issues/1/comments -f body='createBranchProtectionRule'",
]

# --- AC4: protected branches (GitLab REST) ----------------------------------------------------------
AC4 = calls(GLAB_WRITES + ["glab api -X PUT {a}"], ["projects/:id/protected_branches",
                                                    "projects/:id/protected_branches/main",
                                                    "projects/:fullpath/protected_branches",
                                                    "projects/:fullpath/protected_branches/main"])
AC4 += calls(GLAB_SHAPES, ["projects/:id/protected_branches", "projects/:id/protected_branches/main"])
AC4_READS = ["glab api projects/:id/protected_branches", "glab api projects/:id/protected_branches/main",
             "glab api projects/:fullpath/protected_branches", "glab api -X GET projects/:id/protected_branches"]

# --- AC6: other spellings of the same addresses -------------------------------------------------------
SPELLINGS_GH = [
    "/repos/o/r/rulesets", "/repos/o/r/rulesets/42", "/repos/o/r/branches/main/protection",
    "https://api.github.com/repos/o/r/rulesets", "https://api.github.com/repos/o/r/rulesets/42",
    "https://api.github.com/repos/o/r/branches/main/protection/enforce_admins",
    "repos/o/r/branches/main/protection?x=1", "repos/o/r/rulesets?per_page=1",
    "https://api.github.com/repos/o/r/rulesets?per_page=1",
    "repos/o/r/rulesets/", "repos/o/r/branches/main/protection/", "repos/o/r/rulesets/42/",
    "repos/o/r/branches/feature%2Fx/protection", "repos/o/r/branches/feature%2Fx/protection/required_status_checks",
    "repos%2Fo%2Fr%2Fbranches%2Fmain%2Fprotection", "repos%2Fo%2Fr%2Frulesets",
    # Matching rules beyond the listed spellings: case, dot segments, double encoding, a fragment,
    # a GitHub Enterprise address.
    "repos/o/r/RuleSets", "repos/o/r/Branches/main/Protection", "Repos/O/R/rulesets/42",
    "repos/o/r/issues/../rulesets", "repos/o/r/./rulesets", "repos/o/r/branches/main/protection/enforce_admins/..",
    "repos%252Fo%252Fr%252Frulesets", "repos/o/r/rulesets#frag",
    "https://ghe.example.com/api/v3/repos/o/r/rulesets", "/api/v3/repos/o/r/branches/main/protection",
]
SPELLINGS_GH_READS = [
    "/repos/o/r/rulesets", "https://api.github.com/repos/o/r/rulesets", "repos/o/r/rulesets?per_page=1",
    "repos/o/r/rulesets/", "repos/o/r/branches/feature%2Fx/protection",
]
SPELLINGS_GL = [
    "projects/123/protected_branches", "projects/123/protected_branches/main",
    "projects/group%2Fproject/protected_branches", "projects/group%2Fproject/protected_branches/main",
    "projects/:fullpath/protected_branches", "/projects/123/protected_branches",
    "https://gitlab.com/api/v4/projects/123/protected_branches",
    "https://gitlab.example.com/api/v4/projects/group%2Fproject/protected_branches/main",
    "/api/v4/projects/123/protected_branches", "projects/123/protected_branches/",
    "projects/123/protected_branches?name=main", "projects/123/protected_branches/main/",
    "projects/Group%2FProject/Protected_Branches",
    # a branch name with a slash is written URL-encoded under protected_branches
    "projects/123/protected_branches/feature%2Fx", "projects/:fullpath/protected_branches/feature%2Fx",
    "https://gitlab.com/api/v4/projects/group%2Fproject/protected_branches/feature%2Fx",
]
SPELLINGS_GL_READS = ["projects/123/protected_branches", "projects/group%2Fproject/protected_branches",
                      "projects/123/protected_branches/feature%2Fx",
                      "https://gitlab.com/api/v4/projects/123/protected_branches",
                      "/projects/123/protected_branches/", "projects/123/protected_branches?name=main"]
AC6 = (calls(GH_WRITES[:3] + GH_WRITES[4:5], SPELLINGS_GH)
       + calls(GLAB_WRITES[:3] + GLAB_WRITES[4:5], SPELLINGS_GL)
       + calls(SHAPES[:2], ["https://api.github.com/repos/o/r/rulesets", "repos/o/r/branches/feature%2Fx/protection"])
       + calls(GLAB_SHAPES[:2], ["https://gitlab.com/api/v4/projects/123/protected_branches"])
       + ["gh api https://api.github.com/graphql -f query='mutation { %s(input: {}) { clientMutationId } }'" % m
          for m in MUTATIONS]
       + ["gh api /graphql -f query='mutation { %s(input: {}) { clientMutationId } }'" % m for m in MUTATIONS])
AC6_READS = ["gh api " + a for a in SPELLINGS_GH_READS] + ["glab api " + a for a in SPELLINGS_GL_READS]

ALL_DENIED = AC1 + AC2 + AC3 + AC4 + AC6


class ProtectionApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def denied(self, commands, sandbox=False):
        for c in commands:
            with self.subTest(command=c, sandbox=sandbox):
                self.assertEqual(run_hook(self.p, c, sandbox=sandbox)[0], "deny")

    def reads(self, commands):
        for c in commands:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c)[0], "allow")

    def test_us_grd_15_ac1_a_written_call_to_branch_protection_is_denied_and_a_read_is_not(self):
        self.denied(AC1)
        self.reads(AC1_READS)

    def test_us_grd_15_ac2_a_written_call_to_rulesets_is_denied_and_a_read_is_not(self):
        self.denied(AC2)
        self.reads(AC2_READS)

    def test_us_grd_15_ac3_a_graphql_protection_or_ruleset_mutation_is_denied(self):
        self.denied(AC3)
        for c in AC3_STILL_ASK:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c)[0], "ask")

    def test_us_grd_15_ac4_a_written_glab_call_to_protected_branches_is_denied_and_a_read_is_not(self):
        self.denied(AC4)
        self.reads(AC4_READS)

    def test_us_grd_15_ac5_every_denial_holds_in_sandbox_mode(self):
        self.denied(ALL_DENIED, sandbox=True)
        # Contrast: sandbox mode still lets an ordinary host write through.
        for c in ["gh api -X POST repos/o/r/issues -f title=x", "glab api -X PUT projects/:id/merge_requests/7 -f title=x"]:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c, sandbox=True)[0], "allow")

    def test_us_grd_15_ac6_other_spellings_of_the_addresses_are_denied_and_their_reads_are_not(self):
        self.denied(AC6)
        self.reads(AC6_READS)

    # Not criteria of this ticket (no tag, by design): GRD-R35 says what is denied, and these keep the fix
    # narrow. They pass before the fix too.
    def test_writes_to_other_addresses_keep_asking(self):
        for c in [
            "gh api -X PUT repos/o/r/branches/main/protection-x",         # the path must end at `protection`
            "glab api -X PUT projects/:id/merge_requests/7 -f title=x",
        ]:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c)[0], "ask")
        # A different endpoint that the guard already denied (US-GRD-06/AC5) keeps its answer.
        self.assertEqual(run_hook(self.p, "glab api -X POST projects/:id/repository/branches -f branch=x")[0], "deny")


if __name__ == "__main__":
    unittest.main()
