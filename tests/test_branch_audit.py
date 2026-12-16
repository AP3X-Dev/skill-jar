import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "collaboration" / "repo-hygiene-watch" / "scripts" / "branch-audit.py"
spec = importlib.util.spec_from_file_location("branch_audit", PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def pr(number, state, head, base="main", oid="aaa", fork=False):
    return dict(number=number, state=state, headRefName=head, baseRefName=base, headRefOid=oid, isCrossRepository=fork)


class ClassifyTests(unittest.TestCase):
    def verdict(self, name="b", sha="aaa", in_default=False, prs=(), mentions=(), protected=False):
        return mod.classify(name, sha, "main", in_default, list(prs), list(mentions), protected)[0]

    def test_live_branches_are_kept_even_when_fully_merged(self):
        self.assertEqual(self.verdict(name="main", in_default=True), "keep")
        self.assertEqual(self.verdict(in_default=True, prs=[pr(1, "OPEN", "x", base="b")]), "keep")
        self.assertEqual(self.verdict(in_default=True, prs=[pr(1, "OPEN", "b")]), "keep")
        self.assertEqual(self.verdict(in_default=True, mentions=["docs/ops.md"]), "keep")
        self.assertEqual(self.verdict(in_default=True, protected=True), "keep")
        self.assertEqual(self.verdict(in_default=True, prs=[pr(1, "MERGED", "x", base="b")]), "keep")

    def test_level_with_default_is_not_proof_that_a_branch_is_dead(self):
        self.assertEqual(self.verdict(name="staging", in_default=True), "ask")
        self.assertEqual(self.verdict(in_default=True, prs=[pr(9, "MERGED", "b", oid="zzz")]), "ask")

    def test_merge_into_another_branch_has_not_landed(self):
        self.assertEqual(self.verdict(prs=[pr(5, "MERGED", "b", base="feature-a"), pr(4, "CLOSED", "feature-a")]), "ask")

    def test_proven_merges_are_safe(self):
        self.assertEqual(self.verdict(in_default=True, prs=[pr(1, "MERGED", "b", oid="aaa")]), "safe")
        self.assertEqual(self.verdict(prs=[pr(1, "MERGED", "b", oid="aaa")]), "safe")

    def test_unproven_branches_need_a_person(self):
        self.assertEqual(self.verdict(sha="bbb", prs=[pr(1, "MERGED", "b", oid="aaa")]), "ask")
        self.assertEqual(self.verdict(prs=[pr(1, "CLOSED", "b")]), "ask")
        self.assertEqual(self.verdict(), "ask")

    def test_fork_branch_with_same_name_proves_nothing(self):
        self.assertEqual(self.verdict(prs=[pr(1, "MERGED", "b", oid="aaa", fork=True)]), "ask")

    def test_branch_merged_repeatedly_may_be_long_lived(self):
        self.assertEqual(self.verdict(sha="bbb", prs=[pr(2, "MERGED", "b", oid="aaa"), pr(1, "MERGED", "b", oid="bbb")]), "ask")


if __name__ == "__main__":
    unittest.main()
