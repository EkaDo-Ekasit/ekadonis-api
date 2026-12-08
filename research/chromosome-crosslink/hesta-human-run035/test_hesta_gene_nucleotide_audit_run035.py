import sys
import tempfile
import unittest
from pathlib import Path
import h5py
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import hesta_gene_nucleotide_audit_run035 as audit

class HestaAuditTests(unittest.TestCase):
    def test_parse_gff3_attributes(self):
        attrs = audit.parse_attrs("ID=gene-GeneID:1;Name=A1BG;Dbxref=GeneID:1,Ensembl:ENSG00000121410")
        self.assertEqual(attrs["Name"], "A1BG")
        self.assertIn("Ensembl:ENSG00000121410", attrs["Dbxref"])

    def test_read_h5ad_plain_vector(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "tiny.h5"
            with h5py.File(p, "w") as h:
                var = h.create_group("var")
                var.attrs["_index"] = "_index"
                var.create_dataset("_index", data=np.array([b"A1BG", b"A2M"]))
            ids, cols = audit.read_h5ad_features(p)
            self.assertEqual(ids, ["A1BG", "A2M"])
            self.assertIn("_index", cols)

    def test_read_h5ad_categorical_vector(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "tiny.h5"
            with h5py.File(p, "w") as h:
                var = h.create_group("var")
                var.attrs["_index"] = "_index"
                cat = var.create_group("_index")
                cat.create_dataset("codes", data=np.array([0, 1, -1]))
                cat.create_dataset("categories", data=np.array([b"A1BG", b"A2M"]))
            ids, _ = audit.read_h5ad_features(p)
            self.assertEqual(ids, ["A1BG", "A2M", ""])

    def test_feature_identifiers_use_explicit_columns(self):
        cols = {"gene_ids": ["ENSG00000121410"], "gene_symbols": ["A1BG"]}
        ids = audit.feature_identifiers("feature-0", cols, 0)
        self.assertEqual(ids, ["feature-0", "ENSG00000121410", "A1BG"])

    def test_alias_index_preserves_ambiguity(self):
        index = {}
        gene_a = {"gene_id": "gene-A"}
        gene_b = {"gene_id": "gene-B"}
        audit.add_alias(index, "SHARED", gene_a)
        audit.add_alias(index, "SHARED", gene_b)
        self.assertEqual(set(index["SHARED"]), {"gene-A", "gene-B"})

if __name__ == "__main__":
    unittest.main()
