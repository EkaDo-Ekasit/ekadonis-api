import json
import unittest
from pathlib import Path

class Run030OutputTests(unittest.TestCase):
    def test_audit_is_context_separated(self):
        p = Path("results/isl1_run030/AUDIT_RUN030.json")
        self.assertTrue(p.exists(), "Run pipeline before output tests")
        d = json.loads(p.read_text(encoding="utf-8"))
        self.assertTrue(d["contexts_kept_separate"])
        self.assertFalse(d["cross_context_peak_join"])
        self.assertFalse(d["causal_peak_to_gene_claims"])

    def test_wang_assays_are_not_mislabeled(self):
        d = json.loads(Path("results/isl1_run030/AUDIT_RUN030.json").read_text(encoding="utf-8"))
        self.assertEqual(d["matched_atac_in_wang_study"], "NOT_AVAILABLE")
        self.assertEqual(d["genomewide_h3k27me3_chipseq_in_wang_study"], "NOT_AVAILABLE")

if __name__ == "__main__":
    unittest.main()
