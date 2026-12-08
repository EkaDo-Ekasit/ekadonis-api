#!/usr/bin/env python3
"""RUN035: human HESTA expressed-gene feature crosswalk against GRCh38.p12.

The workflow reads only the processed H5AD feature table (var), not expression
matrices or raw reads. It matches exact feature identifiers to NCBI GFF3 gene
records, then validates the annotated gene interval against the exact NCBI
reference FASTA sequence. It does not infer enhancer or peak coordinates.
"""
from __future__ import annotations
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
from urllib.parse import unquote

import h5py
from pyfaidx import Fasta

ROOT = Path(".")
WORK = ROOT / "work" / "hesta-run035"
OUT = ROOT / "results" / "hesta-run035"
WORK.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

SPECIES = "Homo sapiens"
ASSEMBLY = "GRCh38.p12"
ASSEMBLY_ACCESSION = "GCF_000001405.38"
GEO_SERIES = "GSE326326"
GEO_SAMPLE = "GSM9629291"
H5AD_URL = (
    "https://www.ncbi.nlm.nih.gov/geo/download/"
    "?acc=GSM9629291&file=GSM9629291_CS12-13_E1S2_HESTA.h5ad&format=file"
)

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def decode_value(value):
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if hasattr(value, "item"):
        try:
            value = value.item()
        except Exception:
            pass
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value)

def read_h5ad_vector(node):
    if isinstance(node, h5py.Dataset):
        values = node[()]
        return [decode_value(v) for v in values]
    if isinstance(node, h5py.Group) and "codes" in node and "categories" in node:
        codes = node["codes"][()]
        categories = [decode_value(v) for v in node["categories"][()]]
        return [categories[int(c)] if int(c) >= 0 else "" for c in codes]
    return None

def read_h5ad_features(path: Path):
    with h5py.File(path, "r") as h5:
        if "var" not in h5:
            raise ValueError("H5AD has no /var feature annotation group")
        var = h5["var"]
        index_name = decode_value(var.attrs.get("_index", "_index"))
        if index_name not in var:
            raise ValueError(f"H5AD var index {index_name!r} not found")
        feature_ids = read_h5ad_vector(var[index_name])
        if feature_ids is None:
            raise ValueError("H5AD var index is not a supported vector")
        columns = {}
        for key in var.keys():
            values = read_h5ad_vector(var[key])
            if values is not None and len(values) == len(feature_ids):
                columns[key] = values
        return feature_ids, columns

def parse_attrs(raw: str) -> dict:
    result = {}
    for item in raw.strip().split(";"):
        if not item or "=" not in item:
            continue
        key, value = item.split("=", 1)
        result[unquote(key)] = unquote(value)
    return result

def load_sequence_report(path: Path):
    aliases, lengths, rows = {}, {}, []
    with path.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            accession = rec.get("refseqAccession")
            length = int(rec.get("length", 0))
            if not accession or not length:
                continue
            for name in (rec.get("ucscStyleName"), rec.get("sequenceName"),
                         rec.get("chrName"), rec.get("genbankAccession")):
                if name:
                    aliases[name] = accession
            lengths[accession] = length
            rows.append(rec)
    return aliases, lengths, rows

def add_alias(index: dict, value: str, gene: dict):
    value = value.strip()
    if value:
        index.setdefault(value, {})[gene["gene_id"]] = gene

def load_gene_annotation(gff_path: Path):
    aliases = {}
    with gff_path.open(encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip() or line.startswith("#"):
                continue
            cols = line.rstrip("\n").split("\t")
            if len(cols) != 9 or cols[2] != "gene":
                continue
            attrs = parse_attrs(cols[8])
            gene_id = attrs.get("ID", "")
            if not gene_id:
                continue
            gene = {
                "gene_id": gene_id,
                "gene_name": attrs.get("Name", attrs.get("gene", "")),
                "seqid": cols[0],
                "start_1based": int(cols[3]),
                "end_1based_inclusive": int(cols[4]),
                "strand": cols[6],
                "source_line": line_no,
                "attributes": attrs,
            }
            add_alias(aliases, gene_id, gene)
            add_alias(aliases, gene_id.removeprefix("gene-"), gene)
            add_alias(aliases, attrs.get("Name", ""), gene)
            add_alias(aliases, attrs.get("gene", ""), gene)
            for dbxref in attrs.get("Dbxref", "").split(","):
                if ":" in dbxref:
                    _, ident = dbxref.split(":", 1)
                    add_alias(aliases, ident, gene)
                    add_alias(aliases, dbxref, gene)
    return aliases

def feature_identifiers(feature_id: str, columns: dict, index: int):
    identifiers = [feature_id.strip()]
    preferred = ("gene_ids", "gene_id", "gene_symbols", "gene_symbol",
                 "gene_names", "gene_name", "feature_name")
    for name in preferred:
        if name in columns:
            value = columns[name][index].strip()
            if value:
                identifiers.append(value)
    return list(dict.fromkeys(x for x in identifiers if x))

def main():
    genome_dir = Path(os.environ.get(
        "N001_HUMAN_DATA_DIR",
        "work/human/package/ncbi_dataset/data/GCF_000001405.38"
    ))
    h5ad_path = WORK / "GSM9629291_CS12-13_E1S2_HESTA.h5ad"
    if not h5ad_path.exists():
        raise FileNotFoundError("HESTA processed H5AD file missing")
    fasta_files = list(genome_dir.glob("*.fna"))
    gff_files = list(genome_dir.glob("*.gff"))
    report_files = list(genome_dir.glob("sequence_report.jsonl"))
    if not fasta_files or not gff_files or not report_files:
        raise FileNotFoundError("NCBI genome package missing FASTA, GFF3, or sequence report")
    fasta_path, gff_path, report_path = fasta_files[0], gff_files[0], report_files[0]
    fasta = Fasta(str(fasta_path), as_raw=True, sequence_always_upper=True)
    seq_alias, seq_lengths, sequence_rows = load_sequence_report(report_path)
    gene_aliases = load_gene_annotation(gff_path)
    feature_ids, columns = read_h5ad_features(h5ad_path)

    output = []
    for i, feature_id in enumerate(feature_ids):
        ids = feature_identifiers(feature_id, columns, i)
        matches = {}
        matched_by = []
        for ident in ids:
            for gene_id, gene in gene_aliases.get(ident, {}).items():
                matches[gene_id] = gene
                matched_by.append((ident, gene_id))
        row = {
            "species": SPECIES,
            "geo_series": GEO_SERIES,
            "geo_sample": GEO_SAMPLE,
            "assembly": ASSEMBLY,
            "assembly_accession": ASSEMBLY_ACCESSION,
            "h5ad_feature_index": i,
            "h5ad_feature_id": feature_id,
            "candidate_identifiers": "|".join(ids),
            "feature_match_status": "",
            "matched_gene_id": "",
            "gene_name": "",
            "sequence_accession": "",
            "chromosome_label": "",
            "start_1based": "",
            "end_1based_inclusive": "",
            "start_0based": "",
            "end_exclusive": "",
            "strand": "",
            "coordinate_status": "HOLD",
            "sequence_length": "",
            "sequence_sha256": "",
            "ambiguous_bases": "",
            "gff_source_line": "",
        }
        if len(matches) == 0:
            row["feature_match_status"] = "HOLD_NO_UNAMBIGUOUS_GFF3_MATCH"
        elif len(matches) > 1:
            row["feature_match_status"] = "HOLD_MULTIPLE_GFF3_GENE_MATCHES"
        else:
            gene = next(iter(matches.values()))
            row["feature_match_status"] = "MATCHED_UNAMBIGUOUS"
            row["matched_gene_id"] = gene["gene_id"]
            row["gene_name"] = gene["gene_name"]
            row["gff_source_line"] = gene["source_line"]
            row["sequence_accession"] = gene["seqid"]
            row["chromosome_label"] = next(
                (k for k, v in seq_alias.items() if v == gene["seqid"]), ""
            )
            start1, end1 = gene["start_1based"], gene["end_1based_inclusive"]
            row.update({
                "start_1based": start1, "end_1based_inclusive": end1,
                "start_0based": start1 - 1, "end_exclusive": end1,
                "strand": gene["strand"],
            })
            if gene["seqid"] not in fasta or start1 < 1 or end1 < start1 or end1 > seq_lengths.get(gene["seqid"], 0):
                row["coordinate_status"] = "HOLD_REFERENCE_SEQUENCE_OR_BOUNDS"
            else:
                seq = str(fasta[gene["seqid"]][start1 - 1:end1]).upper()
                if len(seq) != end1 - start1 + 1:
                    row["coordinate_status"] = "HOLD_SEQUENCE_LENGTH_MISMATCH"
                else:
                    row["coordinate_status"] = "PASS_EXACT_REFERENCE_SLICE"
                    row["sequence_length"] = len(seq)
                    row["sequence_sha256"] = hashlib.sha256(seq.encode("ascii")).hexdigest()
                    row["ambiguous_bases"] = sum(1 for base in seq if base not in "ACGT")
        output.append(row)

    fields = list(output[0].keys()) if output else [
        "species", "geo_series", "geo_sample", "assembly", "assembly_accession",
        "h5ad_feature_index", "h5ad_feature_id", "feature_match_status", "coordinate_status"
    ]
    out_path = OUT / "HESTA_FEATURE_GENE_NUCLEOTIDE_AUDIT_RUN035.tsv"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(output)

    counts = {
        "h5ad_features": len(feature_ids),
        "matched_unambiguous": sum(x["feature_match_status"] == "MATCHED_UNAMBIGUOUS" for x in output),
        "no_or_ambiguous_match": sum(x["feature_match_status"] != "MATCHED_UNAMBIGUOUS" for x in output),
        "exact_reference_slice_pass": sum(x["coordinate_status"] == "PASS_EXACT_REFERENCE_SLICE" for x in output),
        "coordinate_hold": sum(x["coordinate_status"] != "PASS_EXACT_REFERENCE_SLICE" for x in output),
        "reference_sequence_accessions": len(seq_lengths),
    }
    audit = {
        "run_id": "N001-HESTA-HUMAN-GENE-NUCLEOTIDE-AUDIT-RUN035",
        "mode": ["RESEARCH_ONLY", "SIMULATION_ONLY", "NO_VERSION"],
        "species": SPECIES,
        "dataset": GEO_SERIES,
        "sample": GEO_SAMPLE,
        "developmental_context": "CS12-13 Embryo1 Section2",
        "assembly": ASSEMBLY,
        "assembly_accession": ASSEMBLY_ACCESSION,
        "h5ad_sha256": sha256_file(h5ad_path),
        "gff3_sha256": sha256_file(gff_path),
        "fasta_sha256": sha256_file(fasta_path),
        "sequence_report_rows": len(sequence_rows),
        "counts": counts,
        "policy": {
            "cross_species_coordinate_join": "PROHIBITED",
            "feature_to_gene": "EXACT_IDENTIFIER_MATCH_ONLY; AMBIGUOUS_MATCH_HELD",
            "enhancer_and_peak_coordinates": "NOT_PROVIDED_BY_THIS_SPATIAL_RNA_SAMPLE; NO_INFERENCE",
            "gene_body_coordinates": "NCBI_GFF3_1_BASED_CLOSED; CONVERTED_TO_0_BASED_HALF_OPEN_FOR_SEQUENCE_SLICING",
        },
        "interpretation_limits": [
            "This audit maps H5AD feature identifiers to NCBI gene annotation and verifies those gene intervals against the exact GRCh38.p12 reference sequence.",
            "A matched expressed-gene feature is not evidence of enhancer activity or ChIP/ATAC peak occupancy.",
            "The HESTA sample is spatial transcriptomics; no enhancer or peak positions are inferred from expression values.",
            "No human coordinates are joined to mouse mm9 coordinates.",
        ],
    }
    (OUT / "HESTA_NUCLEOTIDE_AUDIT_RUN035.json").write_text(
        json.dumps(audit, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(counts, sort_keys=True))
    if counts["coordinate_hold"]:
        raise SystemExit("Audit contains HOLD records; inspect output. No held features promoted.")

if __name__ == "__main__":
    main()
