"""Tests for US-GRD-19 (GRD-R37, DEC-GRD-07 option a, DEC-GRD-08 option b): a host API call that may
write to organization-level or group-level branch rules is denied, sandbox mode included: on
GitHub, `gh api` to `orgs/{org}/rulesets` (and paths under it); on GitLab, `glab api` to
`groups/:id/protected_branches` (and paths under it). GitLab GraphQL branch-rule mutations and
addresses under a GitLab relative URL root are not denied; they ask.

"May write" is US-GRD-06/AC4's reading (a method other than GET, fields or a form, input,
graphql), and the spellings are US-GRD-15/AC6's, carried over. The hook runs as in
tests/test_guard.py: the guard as a subprocess fed the PreToolUse JSON, in a throwaway project.

AC5 and AC6 assert `allow` and `ask` outright, so another rule's answer cannot hide a wrong one.
Each also asserts the contrast that fails before the fix: the write to the same address (AC5), or
to the plain address without the relative root (AC6), is denied. So each test shows both that the
address is recognized and that the fix stops at what the criterion names.

Run: python3 -m unittest tests.test_guard_org_rules -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402
from test_guard_protection_api import (GH_WRITES, GLAB_WRITES, GLAB_SHAPES, SHAPES, calls)  # noqa: E402

GH_ORG = ["orgs/o/rulesets", "orgs/o/rulesets/42", "orgs/{org}/rulesets"]
GL_GROUP = ["groups/:id/protected_branches", "groups/:id/protected_branches/main", "groups/12/protected_branches"]

AC1 = calls(GH_WRITES, GH_ORG) + calls(SHAPES, ["orgs/o/rulesets", "orgs/o/rulesets/42"])
AC1_STAY_ASKING = [
    "gh api -X POST orgs/o/rulesetsx -f name=x",   # the path must end at `rulesets` or continue after a `/`
    "gh api -X POST orgs/o/rules -f name=x",
    "gh api -X POST orgs/o/teams -f name=x",        # another organization endpoint
]
AC2 = calls(GLAB_WRITES, GL_GROUP) + calls(GLAB_SHAPES, ["groups/:id/protected_branches",
                                                       "groups/12/protected_branches/main"])
AC2_STAY_ASKING = [
    "glab api -X POST groups/12/protected_branchesx -f name=x",
    "glab api -X POST groups/:id/members -f user_id=1",
]

# AC4: other spellings of the same addresses (US-GRD-15/AC6's, carried over), written by a call that writes.
SPELLINGS_GH = [
    "/orgs/o/rulesets", "/orgs/o/rulesets/42",
    "https://api.github.com/orgs/o/rulesets", "https://api.github.com/orgs/o/rulesets/42",
    "https://ghe.example.com/api/v3/orgs/o/rulesets", "/api/v3/orgs/o/rulesets/42",
    "orgs/o/rulesets?per_page=1", "https://api.github.com/orgs/o/rulesets?per_page=1",
    "orgs/o/rulesets/", "orgs/o/rulesets/42/",
    "orgs%2Fo%2Frulesets", "orgs/my%2Dorg/rulesets", "orgs/o/rulesets/4%32",
    "orgs/o/RuleSets", "Orgs/O/rulesets/42", "orgs/o/issues/../rulesets", "orgs/o/./rulesets",
    "orgs%252Fo%252Frulesets", "orgs/o/rulesets#frag",
]
SPELLINGS_GL = [
    "groups/12/protected_branches", "groups/12/protected_branches/main", "groups/:id/protected_branches",
    "/groups/12/protected_branches", "/api/v4/groups/12/protected_branches",
    "https://gitlab.com/api/v4/groups/12/protected_branches",
    "https://gitlab.example.com/api/v4/groups/12/protected_branches/main",
    "groups/12/protected_branches/", "groups/12/protected_branches/main/",
    "groups/12/protected_branches?name=main",
    # a group path in place of the id, URL-encoded, and a subgroup path
    "groups/a%2Fb/protected_branches", "groups/a%2Fb/protected_branches/main",
    "https://gitlab.com/api/v4/groups/a%2Fb%2Fc/protected_branches",
    # a branch name with a slash is written URL-encoded under protected_branches
    "groups/12/protected_branches/feature%2Fx", "groups/:id/protected_branches/feature%2Fx",
    "https://gitlab.com/api/v4/groups/12/protected_branches/feature%2Fx",
    "groups/12/Protected_Branches", "Groups/12/protected_branches",
]
AC4 = (calls(GH_WRITES[:5], SPELLINGS_GH) + calls(GLAB_WRITES[:5], SPELLINGS_GL))

# AC5: a read of either address, in any of those spellings.
AC5_READS = (["gh api " + a for a in GH_ORG + SPELLINGS_GH] + ["glab api " + a for a in GL_GROUP + SPELLINGS_GL]
             + ["gh api -X GET orgs/o/rulesets", "glab api -X GET groups/12/protected_branches"])

# AC6: not the plain address, so not denied: asks.
RELATIVE_ROOT_ADDRESSES = [
    "https://host.example.com/gitlab/api/v4/groups/12/protected_branches",
    "https://host.example.com/gitlab/api/v4/groups/12/protected_branches/main",
    "https://host.example.com/gitlab/api/v4/groups/a%2Fb/protected_branches",
    "/gitlab/api/v4/groups/12/protected_branches",
]
GL_MUTATION = "mutation { branchRuleCreate(input: {projectPath: \"g/p\", name: \"main\"}) { errors } }"
AC6_ASK = (calls(GLAB_WRITES[:5], RELATIVE_ROOT_ADDRESSES)
           + ["glab api graphql -f query='%s'" % GL_MUTATION,
              "glab api graphql -F query='%s'" % GL_MUTATION,
              "glab api graphql -f query='mutation {\n  branchRuleUpdate(input: {id: \"1\"}) { errors }\n}'",
              "glab api graphql -f query='mutation { branchRuleDelete(input: {id: \"1\"}) { errors } }'",
              # a query read from a file cannot be read here and asks as any graphql call does
              "glab api graphql -F query=@rule.graphql",
              "glab api graphql --input rule.json"])

ALL_DENIED = AC1 + AC2 + AC4


class OrgRulesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def decide(self, commands, expected, sandbox=False):
        for c in commands:
            with self.subTest(command=c, sandbox=sandbox):
                self.assertEqual(run_hook(self.p, c, sandbox=sandbox)[0], expected)

    def test_us_grd_19_ac1_a_written_gh_call_to_organization_rulesets_is_denied(self):
        self.decide(AC1, "deny")
        self.decide(AC1_STAY_ASKING, "ask")
        # The reason names the requirement, so the person sees why.
        self.assertIn("GRD-R37", run_hook(self.p, "gh api -X POST orgs/o/rulesets -f name=x")[1])

    def test_us_grd_19_ac2_a_written_glab_call_to_group_protected_branches_is_denied(self):
        self.decide(AC2, "deny")
        self.decide(AC2_STAY_ASKING, "ask")
        self.assertIn("GRD-R37", run_hook(self.p, "glab api -X PUT groups/12/protected_branches/main")[1])

    def test_us_grd_19_ac3_every_denial_holds_in_sandbox_mode(self):
        self.decide(ALL_DENIED, "deny", sandbox=True)
        # Contrast: sandbox mode still lets an ordinary host write through.
        self.decide(["gh api -X POST orgs/o/teams -f name=x", "glab api -X PUT groups/12/members -f x=y"],
                    "allow", sandbox=True)

    def test_us_grd_19_ac4_other_spellings_of_the_addresses_are_denied(self):
        self.decide(AC4, "deny")

    def test_us_grd_19_ac5_a_get_of_either_address_is_allowed(self):
        self.decide(AC5_READS, "allow")
        # Contrast: the same addresses, written to, are denied.
        self.decide(["gh api -X PUT orgs/o/rulesets/42", "glab api -X PUT groups/12/protected_branches/main"], "deny")

    def test_us_grd_19_ac6_graphql_branch_rule_mutations_and_a_relative_url_root_still_ask(self):
        self.decide(AC6_ASK, "ask")
        # Contrast: the same write without the relative root is the denied address (AC2).
        self.decide(["glab api -X PUT https://host.example.com/api/v4/groups/12/protected_branches"], "deny")


if __name__ == "__main__":
    unittest.main()
