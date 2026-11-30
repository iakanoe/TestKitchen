"""Tests for US-GRD-13 (GRD-R28, DEC-GRD-03 option a): a `gh api graphql` call with the `deleteRef`
mutation is denied like the REST calls that write git refs, sandbox mode included;
`updatePullRequestBranch` is not denied and still asks as a host API call that may write.

The hook runs as in tests/test_guard.py: the installed guard as a subprocess fed the PreToolUse
JSON, in a throwaway project. The sandbox opt-in is `KITCHEN_GUARD_SANDBOX=1`, which
`run_hook(..., sandbox=True)` sets; it turns asks into allows but never a denial.

Run: python3 -m unittest tests.test_guard_graphql_deleteref -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_guard import make_project, run_hook  # noqa: E402

DELETE_REF = [
    "gh api graphql -f query='mutation { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api graphql -F query='mutation { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api graphql --raw-field query='mutation DeleteIt { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api graphql -f query='mutation{deleteRef(input:{refId:\"x\"}){clientMutationId}}'",
    "gh api graphql -f query='mutation { deleteRef (input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api graphql -f query='mutation { deleteRef(input: {refId: $id}) { clientMutationId } }' -f id=x",
    "gh api graphql --field query='mutation { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    'gh api graphql -f query="mutation { deleteRef(input: {refId: \\"x\\"}) { clientMutationId } }"',
    "gh api graphql -f query='mutation { gone: deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api graphql -f query='mutation { addComment(input: {}) { clientMutationId } "
    "deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "gh api -X POST -R o/r graphql -f query='mutation { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
    "cd /tmp && gh api graphql -f query='mutation { deleteRef(input: {refId: \"x\"}) { clientMutationId } }'",
]
# Not a deleteRef call: still asks as a host API call that may write (US-GRD-06/AC4).
OTHER_MUTATIONS = [
    "gh api graphql -f query='mutation { updatePullRequestBranch(input: {pullRequestId: \"x\"}) "
    "{ clientMutationId } }'",
    "gh api graphql -f query='mutation { addComment(input: {}) { clientMutationId } }'",
    # A name that only starts with deleteRef is no deleteRef mutation (the pattern has a word boundary).
    "gh api graphql -f query='mutation { deleteRefFoo(input: {}) { clientMutationId } }'",
    # Out of reach (ticket Notes): a mutation passed from a file cannot be read, so it still asks.
    "gh api graphql -F query=@delete.graphql",
    "gh api graphql --input delete.json",
]


class DeleteRefTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = make_project()

    @classmethod
    def tearDownClass(cls):
        cls.p.close()

    def test_us_grd_13_ac1_a_graphql_deleteref_call_is_denied(self):
        for c in DELETE_REF:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c)[0], "deny")

    def test_us_grd_13_ac2_a_graphql_deleteref_call_is_denied_in_sandbox_mode_too(self):
        for c in DELETE_REF:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c, sandbox=True)[0], "deny")

    # Not criteria of this ticket: GRD-R28's second clause, kept so the fix cannot grow wider.
    def test_other_graphql_mutations_are_not_denied(self):
        for c in OTHER_MUTATIONS:
            with self.subTest(command=c):
                self.assertEqual(run_hook(self.p, c)[0], "ask")
            with self.subTest(command=c, sandbox=True):
                self.assertEqual(run_hook(self.p, c, sandbox=True)[0], "allow")


if __name__ == "__main__":
    unittest.main()
