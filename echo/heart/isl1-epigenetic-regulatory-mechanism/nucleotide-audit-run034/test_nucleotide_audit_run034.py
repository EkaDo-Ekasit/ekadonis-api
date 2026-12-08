import gzip
import json
import tempfile
import unittest
from pathlib import Path
from nucleotide_audit_run034 import parse_bed, parse_attrs, sequence_metrics, load_sequence_report

class Run034Tests(unittest.TestCase):
    def test_sequence_metrics_hash_and_length(self):
        x = sequence_metrics("ACGTNN")
        self.assertEqual(x["sequence_length"], 6)
        self.assertEqual(x["ambiguous_bases"], 2)
        self.assertEqual(len(x["sequence_sha256"]), 64)

    def test_bed_parser_keeps_half_open_coordinates(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.bed.gz"
            with gzip.open(p, "wt") as f:
                f.write("track name=x\nchr1\t0\t4\tpeakA\nchr1\t4\t9\tpeakB\n")
            rows = parse_bed(p)
            self.assertEqual([(r[1], r[2], r[3]) for r in rows],
                             [("chr1", 0, 4), ("chr1", 4, 9)])

    def test_gff_attributes_decode(self):
        a = parse_attrs("ID=gene-X;Name=Gata6%20gene;Dbxref=GeneID:1")
        self.assertEqual(a["Name"], "Gata6 gene")
        self.assertEqual(a["ID"], "gene-X")

    def test_sequence_report_builds_alias_map(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sequence_report.jsonl"
            p.write_text(json.dumps({
                "refseqAccession": "NC_000067.5", "length": 195471971,
                "ucscStyleName": "chr1", "sequenceName": "1",
                "chrName": "1", "assignedMoleculeLocationType": "Chromosome"
            }) + "\n")
            aliases, lengths, rows = load_sequence_report(p)
            self.assertEqual(aliases["chr1"], "NC_000067.5")
            self.assertEqual(aliases["1"], "NC_000067.5")
            self.assertEqual(lengths["NC_000067.5"], 195471971)
            self.assertEqual(len(rows), 1)

if __name__ == "__main__":
    unittest.main()
