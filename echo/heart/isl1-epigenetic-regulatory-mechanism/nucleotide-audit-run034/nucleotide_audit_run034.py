#!/usr/bin/env python3
"""RUN034: species-locked nucleotide sequence and feature-coordinate audit.

Only explicitly declared mm9 BED sources are interpreted as BED 0-based,
half-open. GSE126400's coordinate table remains HOLD. This script does not
infer enhancer function from ChIP/ATAC peaks and does not join species.
"""
from __future__ import annotations
import csv
import gzip
import hashlib
import json
import os
import re
from bisect import bisect_left
import urllib.request
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(".")
WORK = ROOT / "work" / "run034"
OUT = ROOT / "results" / "run034"
WORK.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

MOUSE = {
    "species": "Mus musculus",
    "taxid": 10090,
    "assembly_name": "NCBI37 / MGSCv37 (UCSC mm9)",
    "assembly_accession": "GCF_000001635.18",
    "assembly_alias": "mm9",
}
HUMAN_FIREWALL = {
    "species": "Homo sapiens",
    "taxid": 9606,
    "assembly_name": "GRCh38.p12",
    "assembly_accession": "GCF_000001405.38",
    "status": "SEPARATE_FIREWALL_NO_MOUSE_COORDINATE_JOIN",
}
SOURCES = [
    ("GSE81815_ATAC_DAY5_CPC",
     "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
     "BED0_HALF_OPEN", "DAY5_CPC", "ATAC"),
    ("GSE79699_ISL1_DAY7_EB",
     "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz",
     "BED0_HALF_OPEN", "DAY7_EB", "ISL1_ChIP"),
    ("GSE79699_JMJD3_DAY7_EB",
     "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101277/suppl/GSM2101277_jmjd3-7d_peaks.tss.bed.gz",
     "BED0_HALF_OPEN", "DAY7_EB", "JMJD3_ChIP"),
    ("GSE126400_ISL1_DAY5_CPC",
     "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",
     "UNKNOWN_HOLD", "DAY5_CPC", "ISL1_ChIP"),
]

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def download(url: str, dest: Path) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "NEBULA-N001-RUN034/1.0"})
    tmp = dest.with_suffix(dest.suffix + ".part")
    h = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(req, timeout=300) as response, tmp.open("wb") as out:
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            out.write(chunk)
            h.update(chunk)
            size += len(chunk)
    tmp.replace(dest)
    return {"url": url, "path": str(dest), "bytes": size, "sha256": h.hexdigest()}

def open_text(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", errors="strict")
    return path.open("rt", encoding="utf-8", errors="strict")

def parse_bed(path: Path):
    rows = []
    with open_text(path) as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip() or line.startswith(("#", "track", "browser")):
                continue
            cols = line.rstrip("\r\n").split("\t")
            if len(cols) < 3:
                cols = line.split()
            if len(cols) < 3:
                continue
            try:
                start, end = int(cols[1]), int(cols[2])
            except ValueError:
                continue
            rows.append((line_no, cols[0], start, end, cols[3] if len(cols) > 3 else ""))
    return rows

def parse_attrs(raw: str) -> dict:
    out = {}
    for item in raw.strip().split(";"):
        if not item or "=" not in item:
            continue
        k, v = item.split("=", 1)
        out[unquote(k)] = unquote(v)
    return out

def sequence_metrics(sequence: str) -> dict:
    seq = str(sequence).upper()
    n = len(seq)
    return {
        "sequence_length": n,
        "sequence_sha256": hashlib.sha256(seq.encode("ascii")).hexdigest(),
        "gc_percent": round(100.0 * (seq.count("G") + seq.count("C")) / n, 5) if n else "",
        "ambiguous_bases": sum(1 for b in seq if b not in "ACGT"),
    }

def load_sequence_report(path: Path):
    alias = {}
    lengths = {}
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            acc = rec.get("refseqAccession")
            length = int(rec.get("length", 0))
            if not acc or not length:
                continue
            names = {
                rec.get("ucscStyleName"), rec.get("sequenceName"),
                rec.get("chrName"), rec.get("genbankAccession")
            }
            for name in names:
                if name:
                    alias[name] = acc
            lengths[acc] = length
            rows.append({
                "refseq_accession": acc,
                "genbank_accession": rec.get("genbankAccession", ""),
                "ucsc_style_name": rec.get("ucscStyleName", ""),
                "sequence_name": rec.get("sequenceName", ""),
                "chromosome_name": rec.get("chrName", ""),
                "molecule_type": rec.get("assignedMoleculeLocationType", ""),
                "assembly_unit": rec.get("assemblyUnit", ""),
                "role": rec.get("role", ""),
                "length_bp": length,
            })
    return alias, lengths, rows

def write_tsv(path: Path, rows: list, fields: list):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def main():
    try:
        from pyfaidx import Fasta
    except ImportError as exc:
        raise SystemExit("pyfaidx is required; install from the pinned workflow environment") from exc

    assembly_dir = Path(os.environ.get(
        "N001_MM9_DATA_DIR",
        "work/mm9/ncbi_dataset/data/GCF_000001635.18"
    ))
    seq_report = assembly_dir / "sequence_report.jsonl"
    fasta_paths = list(assembly_dir.glob("*_genomic.fna"))
    gff_paths = list(assembly_dir.glob("*.gff"))
    if not seq_report.exists() or len(fasta_paths) != 1 or len(gff_paths) != 1:
        raise SystemExit("NCBI package incomplete: expected one genomic FASTA, GFF3 and sequence_report.jsonl")

    alias, seq_lengths, sequence_rows = load_sequence_report(seq_report)
    fasta_path, gff_path = fasta_paths[0], gff_paths[0]
    fasta = Fasta(str(fasta_path), as_raw=True)
    for accession, length in seq_lengths.items():
        if accession not in fasta:
            raise SystemExit("Sequence report accession missing from FASTA: " + accession)
        if len(fasta[accession]) != length:
            raise SystemExit("FASTA length differs from NCBI sequence report: " + accession)

    source_receipts = []
    peak_rows = []
    held_sources = []
    for key, url, convention, context, assay in SOURCES:
        dest = WORK / (key + (".txt.gz" if url.endswith(".gz") else ".txt"))
        try:
            receipt = download(url, dest)
            receipt.update({"source_id": key, "species": MOUSE["species"],
                            "assembly_accession": MOUSE["assembly_accession"],
                            "context": context, "assay": assay,
                            "declared_coordinate_convention": convention})
            source_receipts.append(receipt)
            if convention == "UNKNOWN_HOLD":
                held_sources.append({"source_id": key, "status": "HOLD_COORDINATE_CONVENTION_UNRESOLVED",
                                     "bytes": receipt["bytes"], "sha256": receipt["sha256"],
                                     "coordinate_records_interpreted": 0})
                continue
            for line_no, chrom, start, end, name in parse_bed(dest):
                accession = alias.get(chrom)
                row = {
                    "source_id": key, "context": context, "assay": assay,
                    "species": MOUSE["species"], "taxid": MOUSE["taxid"],
                    "assembly_name": MOUSE["assembly_name"],
                    "assembly_accession": MOUSE["assembly_accession"],
                    "chromosome_label": chrom, "sequence_accession": accession or "",
                    "source_line": line_no, "feature_name": name,
                    "start_0based": start, "end_exclusive": end,
                    "coordinate_convention": convention,
                }
                if not accession:
                    row.update({"status": "HOLD_UNKNOWN_SEQUENCE", "sequence_length": "",
                                "sequence_sha256": "", "gc_percent": "", "ambiguous_bases": ""})
                elif start < 0 or end <= start or end > seq_lengths.get(accession, 0):
                    row.update({"status": "HOLD_OUT_OF_BOUNDS", "sequence_length": "",
                                "sequence_sha256": "", "gc_percent": "", "ambiguous_bases": ""})
                else:
                    seq = fasta[accession][start:end]
                    metrics = sequence_metrics(seq)
                    if metrics["sequence_length"] != end - start:
                        row.update({"status": "HOLD_SEQUENCE_LENGTH_MISMATCH", **metrics})
                    else:
                        row.update({"status": "PASS_EXACT_REFERENCE_SLICE", **metrics})
                peak_rows.append(row)
        except Exception as exc:
            source_receipts.append({"source_id": key, "url": url, "status": "DOWNLOAD_HOLD",
                                    "error": str(exc), "declared_coordinate_convention": convention})
            held_sources.append({"source_id": key, "status": "HOLD_DOWNLOAD_FAILURE",
                                 "error": str(exc)})

    # FANTOM5 mm9 enhancer positions are supplied as a Bioconductor GRanges object.
    # The R extractor exports native 1-based closed coordinates; no convention is guessed.
    fantom_rdata = WORK / "fantom.enh.pos.mm9.RData"
    fantom_tsv = WORK / "fantom5_enhancer_positions.tsv"
    focs_url = "https://acgt.cs.tau.ac.il/focs/data/fantom_mm9_interactions.txt"
    focs_path = WORK / "fantom_mm9_interactions.txt"
    enhancer_rows = []
    focs_links = []
    fantom_receipt = None
    focs_receipt = None
    if fantom_rdata.exists() and fantom_tsv.exists():
        fantom_receipt = {
            "source_id": "FANTOM5_MOUSE_MM9_ENHANCER_GRANGES",
            "url": "https://acgt.cs.tau.ac.il/focs/data/fantom.enh.pos.mm9.RData",
            "path": str(fantom_rdata), "bytes": fantom_rdata.stat().st_size,
            "sha256": sha256_file(fantom_rdata),
            "format": "RData_GRanges", "coordinate_convention": "1-based_closed",
            "assembly": "mm9", "species": MOUSE["species"],
        }
        source_receipts.append(fantom_receipt)
        with fantom_tsv.open(encoding="utf-8", newline="") as f:
            for line_no, rec in enumerate(csv.DictReader(f, delimiter="\t"), 2):
                try:
                    chrom = rec["seqnames"]
                    start1, end1 = int(rec["start"]), int(rec["end"])
                except (KeyError, ValueError):
                    continue
                accession = alias.get(chrom)
                row = {
                    "source_id": "FANTOM5_MOUSE_MM9_ENHANCER_GRANGES",
                    "species": MOUSE["species"], "taxid": MOUSE["taxid"],
                    "assembly_accession": MOUSE["assembly_accession"],
                    "chromosome_label": chrom, "sequence_accession": accession or "",
                    "source_line": line_no, "range_name": rec.get("range_name", ""),
                    "feature_name": rec.get("name", "") or rec.get("id", ""),
                    "object_name": rec.get("object_name", ""),
                    "start_1based": start1, "end_1based_inclusive": end1,
                    "start_0based": start1 - 1, "end_exclusive": end1,
                    "coordinate_convention": "GRANGES_1_BASED_CLOSED",
                    "strand": rec.get("strand", ""), "score": rec.get("score", ""),
                }
                if not accession:
                    row.update({"status": "HOLD_UNKNOWN_SEQUENCE", "sequence_length": "",
                                "sequence_sha256": "", "gc_percent": "", "ambiguous_bases": ""})
                elif start1 < 1 or end1 < start1 or end1 > seq_lengths.get(accession, 0):
                    row.update({"status": "HOLD_OUT_OF_BOUNDS", "sequence_length": "",
                                "sequence_sha256": "", "gc_percent": "", "ambiguous_bases": ""})
                else:
                    seq = fasta[accession][start1 - 1:end1]
                    metrics = sequence_metrics(seq)
                    if metrics["sequence_length"] != end1 - start1 + 1:
                        row.update({"status": "HOLD_SEQUENCE_LENGTH_MISMATCH", **metrics})
                    else:
                        row.update({"status": "PASS_EXACT_REFERENCE_SLICE", **metrics})
                enhancer_rows.append(row)
    else:
        held_sources.append({
            "source_id": "FANTOM5_MOUSE_MM9_ENHANCER_GRANGES",
            "status": "HOLD_ENHANCER_SOURCE_OR_GRANGES_EXPORT_MISSING",
            "rdata_exists": fantom_rdata.exists(), "export_exists": fantom_tsv.exists(),
        })

    # FOCS interaction rows are joined to GRanges enhancer IDs only; raw text
    # coordinates are retained but not reinterpreted. Links are inferred candidates.
    try:
        focs_receipt = download(focs_url, focs_path)
        focs_receipt.update({
            "source_id": "FOCS_FANTOM5_MOUSE_MM9_ENHANCER_PROMOTER_LINKS",
            "species": MOUSE["species"], "assembly": "mm9",
            "format": "TAB_DELIMITED_15_FIELD_INTERACTION_TABLE",
            "coordinate_policy": "raw_interaction_coordinates_not_used_for_sequence_slicing",
        })
        source_receipts.append(focs_receipt)
        id_map = {}
        for e in enhancer_rows:
            for ident in (e.get("range_name"), e.get("feature_name")):
                if ident:
                    id_map[ident] = e
        focs_fields = ["p_chr","p_start","p_end","p_strand","e_chr","e_start","e_end",
                       "e_strand","prom_id","enh_id","ep_dist","sym_id","ent_id","ens_id","ref_id"]
        with focs_path.open(encoding="utf-8", errors="replace") as f:
            for line_no, line in enumerate(f, 1):
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                cols = line.rstrip("\r\n").split("\t")
                if len(cols) < 15 or cols[0].strip().lower() == "p_chr":
                    continue
                raw = dict(zip(focs_fields, cols[:15]))
                matched = id_map.get(raw["enh_id"])
                focs_links.append({
                    "source_id": "FOCS_FANTOM5_MOUSE_MM9_ENHANCER_PROMOTER_LINKS",
                    "source_line": line_no, "species": MOUSE["species"],
                    "assembly_accession": MOUSE["assembly_accession"],
                    "promoter_id": raw["prom_id"], "enhancer_id": raw["enh_id"],
                    "promoter_chromosome_raw": raw["p_chr"],
                    "promoter_start_raw": raw["p_start"], "promoter_end_raw": raw["p_end"],
                    "enhancer_chromosome_raw": raw["e_chr"],
                    "enhancer_start_raw": raw["e_start"], "enhancer_end_raw": raw["e_end"],
                    "distance_raw": raw["ep_dist"], "gene_symbols": raw["sym_id"],
                    "entrez_ids": raw["ent_id"], "ensembl_ids": raw["ens_id"],
                    "refseq_ids": raw["ref_id"],
                    "enhancer_id_match_status": "MATCHED_TO_FANTOM5_GRANGES_ID" if matched else "ID_MATCH_NOT_FOUND",
                    "validated_enhancer_sequence_sha256": matched.get("sequence_sha256", "") if matched else "",
                    "enhancer_sequence_status": matched.get("status", "HOLD") if matched else "HOLD",
                    "evidence_class": "INFERRED_CANDIDATE_LINK",
                    "causal_status": "NOT_ESTABLISHED",
                })
    except Exception as exc:
        held_sources.append({
            "source_id": "FOCS_FANTOM5_MOUSE_MM9_ENHANCER_PROMOTER_LINKS",
            "status": "HOLD_DOWNLOAD_FAILURE", "error": str(exc),
        })

    # Parse NCBI GFF3 gene features (1-based closed) and explicitly convert to BED-like
    # 0-based half-open only for reference slicing; source coordinates remain recorded.
    gene_rows = []
    gff_sha = sha256_file(gff_path)
    for line_no, line in enumerate(gff_path.open(encoding="utf-8"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.rstrip("\n").split("\t")
        if len(cols) != 9 or cols[2] != "gene":
            continue
        seqid, start1, end1 = cols[0], int(cols[3]), int(cols[4])
        strand, attrs = cols[6], parse_attrs(cols[8])
        if seqid not in fasta or start1 < 1 or end1 < start1 or end1 > len(fasta[seqid]):
            gene_rows.append({
                "source": "NCBI_GFF3", "source_line": line_no, "sequence_accession": seqid,
                "gene_id": attrs.get("ID", ""), "gene_name": attrs.get("Name", attrs.get("gene", "")),
                "start_1based": start1, "end_1based_inclusive": end1,
                "start_0based": start1 - 1, "end_exclusive": end1, "strand": strand,
                "status": "HOLD_GFF_FASTA_MISMATCH", "gff_sha256": gff_sha,
            })
            continue
        seq = fasta[seqid][start1 - 1:end1]
        metrics = sequence_metrics(seq)
        gene_rows.append({
            "source": "NCBI_GFF3", "source_line": line_no, "sequence_accession": seqid,
            "gene_id": attrs.get("ID", ""), "gene_name": attrs.get("Name", attrs.get("gene", "")),
            "start_1based": start1, "end_1based_inclusive": end1,
            "start_0based": start1 - 1, "end_exclusive": end1, "strand": strand,
            "status": "PASS_EXACT_REFERENCE_SLICE" if metrics["sequence_length"] == end1-start1+1 else "HOLD_LENGTH_MISMATCH",
            "gff_sha256": gff_sha, **metrics,
        })

    # Build interval indexes for exact positional overlaps. These are not causal links.
    def build_interval_indexes(records):
        by_seq = {}
        for record in records:
            if record["status"] == "PASS_EXACT_REFERENCE_SLICE":
                by_seq.setdefault(record["sequence_accession"], []).append(record)
        indexes = {}
        for accession, items in by_seq.items():
            items.sort(key=lambda x: x["start_0based"])
            starts = [x["start_0based"] for x in items]
            prefix_max_end = []
            current = 0
            for item in items:
                current = max(current, item["end_exclusive"])
                prefix_max_end.append(current)
            indexes[accession] = (items, starts, prefix_max_end)
        return indexes

    def find_overlaps(query, indexes):
        indexed = indexes.get(query["sequence_accession"])
        if not indexed:
            return []
        items, starts, prefix_max_end = indexed
        stop = bisect_left(starts, query["end_exclusive"])
        found = []
        j = stop - 1
        while j >= 0 and prefix_max_end[j] > query["start_0based"]:
            item = items[j]
            ov_start = max(query["start_0based"], item["start_0based"])
            ov_end = min(query["end_exclusive"], item["end_exclusive"])
            if ov_start < ov_end:
                found.append((item, ov_start, ov_end))
            j -= 1
        return found

    gene_indexes = build_interval_indexes(gene_rows)
    gene_overlap_rows = []
    for p in peak_rows:
        if p["status"] != "PASS_EXACT_REFERENCE_SLICE":
            continue
        for g, ov_start, ov_end in find_overlaps(p, gene_indexes):
            gene_overlap_rows.append({
                "source_id": p["source_id"], "context": p["context"],
                "peak_sequence_accession": p["sequence_accession"],
                "peak_start_0based": p["start_0based"], "peak_end_exclusive": p["end_exclusive"],
                "gene_id": g["gene_id"], "gene_name": g["gene_name"],
                "gene_start_0based": g["start_0based"], "gene_end_exclusive": g["end_exclusive"],
                "overlap_start_0based": ov_start, "overlap_end_exclusive": ov_end,
                "overlap_bp": ov_end - ov_start,
                "link_type": "GENE_BODY_OVERLAP_POSITIONAL_ONLY",
                "causal_or_enhancer_claim": "NOT_ESTABLISHED",
            })

    enhancer_indexes = build_interval_indexes(enhancer_rows)
    peak_enhancer_rows = []
    for p in peak_rows:
        if p["status"] != "PASS_EXACT_REFERENCE_SLICE":
            continue
        for e, ov_start, ov_end in find_overlaps(p, enhancer_indexes):
            peak_enhancer_rows.append({
                "peak_source_id": p["source_id"], "context": p["context"],
                "peak_sequence_accession": p["sequence_accession"],
                "peak_start_0based": p["start_0based"], "peak_end_exclusive": p["end_exclusive"],
                "enhancer_source_id": e["source_id"], "enhancer_id": e.get("range_name", "") or e.get("feature_name", ""),
                "enhancer_start_0based": e["start_0based"], "enhancer_end_exclusive": e["end_exclusive"],
                "overlap_start_0based": ov_start, "overlap_end_exclusive": ov_end,
                "overlap_bp": ov_end - ov_start,
                "link_type": "PEAK_TO_FANTOM5_ENHANCER_POSITIONAL_OVERLAP",
                "evidence_class": "CALCULATED_POSITIONAL",
                "causal_status": "NOT_ESTABLISHED",
            })

    write_tsv(OUT / "SEQUENCE_ACCESSION_INVENTORY_RUN034.tsv", sequence_rows,
              ["refseq_accession","genbank_accession","ucsc_style_name","sequence_name",
               "chromosome_name","molecule_type","assembly_unit","role","length_bp"])
    write_tsv(OUT / "PEAK_NUCLEOTIDE_AUDIT_RUN034.tsv", peak_rows,
              ["source_id","context","assay","species","taxid","assembly_name","assembly_accession",
               "chromosome_label","sequence_accession","source_line","feature_name","start_0based",
               "end_exclusive","coordinate_convention","status","sequence_length","sequence_sha256",
               "gc_percent","ambiguous_bases"])
    write_tsv(OUT / "GENE_NUCLEOTIDE_AUDIT_RUN034.tsv", gene_rows,
              ["source","source_line","sequence_accession","gene_id","gene_name","start_1based",
               "end_1based_inclusive","start_0based","end_exclusive","strand","status",
               "gff_sha256","sequence_length","sequence_sha256","gc_percent","ambiguous_bases"])
    write_tsv(OUT / "PEAK_GENE_BODY_OVERLAPS_RUN034.tsv", gene_overlap_rows,
              ["source_id","context","peak_sequence_accession","peak_start_0based",
               "peak_end_exclusive","gene_id","gene_name","gene_start_0based","gene_end_exclusive",
               "overlap_start_0based","overlap_end_exclusive","overlap_bp","link_type",
               "causal_or_enhancer_claim"])
    write_tsv(OUT / "ENHANCER_NUCLEOTIDE_AUDIT_RUN034.tsv", enhancer_rows,
              ["source_id","species","taxid","assembly_accession","chromosome_label",
               "sequence_accession","source_line","range_name","feature_name","object_name",
               "start_1based","end_1based_inclusive","start_0based","end_exclusive",
               "coordinate_convention","strand","score","status","sequence_length",
               "sequence_sha256","gc_percent","ambiguous_bases"])
    write_tsv(OUT / "PEAK_ENHANCER_OVERLAPS_RUN034.tsv", peak_enhancer_rows,
              ["peak_source_id","context","peak_sequence_accession","peak_start_0based",
               "peak_end_exclusive","enhancer_source_id","enhancer_id","enhancer_start_0based",
               "enhancer_end_exclusive","overlap_start_0based","overlap_end_exclusive",
               "overlap_bp","link_type","evidence_class","causal_status"])
    write_tsv(OUT / "FOCS_ENHANCER_PROMOTER_CANDIDATE_LINKS_RUN034.tsv", focs_links,
              ["source_id","source_line","species","assembly_accession","promoter_id","enhancer_id",
               "promoter_chromosome_raw","promoter_start_raw","promoter_end_raw",
               "enhancer_chromosome_raw","enhancer_start_raw","enhancer_end_raw","distance_raw",
               "gene_symbols","entrez_ids","ensembl_ids","refseq_ids","enhancer_id_match_status",
               "validated_enhancer_sequence_sha256","enhancer_sequence_status","evidence_class","causal_status"])
    enhancer_pass = sum(x["status"] == "PASS_EXACT_REFERENCE_SLICE" for x in enhancer_rows)
    enhancer_held = sum(x["status"] != "PASS_EXACT_REFERENCE_SLICE" for x in enhancer_rows)
    write_tsv(OUT / "ENHANCER_ANNOTATION_STATUS_RUN034.tsv", [{
        "species": MOUSE["species"], "assembly_accession": MOUSE["assembly_accession"],
        "status": "FANTOM5_MM9_ENHANCER_SOURCE_CAPTURED_AND_SEQUENCE_AUDITED" if enhancer_rows and enhancer_held == 0 else "HOLD_ENHANCER_COORDINATE_OR_SOURCE_VALIDATION",
        "source": "FANTOM5 mm9 enhancer GRanges; FOCS mouse mm9 E-P map",
        "enhancer_intervals": len(enhancer_rows),
        "exact_reference_slice_pass": enhancer_pass,
        "held_intervals": enhancer_held,
        "focs_candidate_links": len(focs_links),
        "focs_id_matches_to_fantom_granges": sum(x["enhancer_id_match_status"] == "MATCHED_TO_FANTOM5_GRANGES_ID" for x in focs_links),
        "rule": "FANTOM5 coordinates are putative enhancer positions; FOCS links are inferred candidates, not causal proof",
    }], ["species","assembly_accession","status","rule"])

    audit = {
        "run_id": "N001-NUCLEOTIDE-AUDIT-RUN034",
        "mode": ["RESEARCH_ONLY", "SIMULATION_ONLY", "NO_VERSION"],
        "branch": "n001-bridge-live",
        "species_firewall": {
            "mouse_stream": MOUSE,
            "human_stream": HUMAN_FIREWALL,
            "cross_species_coordinate_join": "PROHIBITED",
            "human_features_imported_into_mouse_run": 0,
        },
        "reference": {
            "assembly_accession": MOUSE["assembly_accession"],
            "sequence_report": str(seq_report),
            "sequence_report_rows": len(sequence_rows),
            "fasta_path": str(fasta_path),
            "fasta_sha256": sha256_file(fasta_path),
            "gff3_path": str(gff_path),
            "gff3_sha256": gff_sha,
            "sequence_accessions_verified_against_fasta": len(seq_lengths),
        },
        "sources": source_receipts,
        "held_sources": held_sources,
        "counts": {
            "peak_records": len(peak_rows),
            "peak_pass_exact_reference_slice": sum(x["status"] == "PASS_EXACT_REFERENCE_SLICE" for x in peak_rows),
            "peak_held": sum(x["status"] != "PASS_EXACT_REFERENCE_SLICE" for x in peak_rows),
            "gene_records": len(gene_rows),
            "gene_pass_exact_reference_slice": sum(x["status"] == "PASS_EXACT_REFERENCE_SLICE" for x in gene_rows),
            "gene_held": sum(not x["status"].startswith("PASS") for x in gene_rows),
            "positional_gene_body_overlaps": len(gene_overlap_rows),
            "enhancer_records": len(enhancer_rows),
            "enhancer_pass_exact_reference_slice": enhancer_pass,
            "enhancer_held": enhancer_held,
            "peak_enhancer_positional_overlaps": len(peak_enhancer_rows),
            "focs_candidate_links": len(focs_links),
            "focs_enhancer_id_matches": sum(x["enhancer_id_match_status"] == "MATCHED_TO_FANTOM5_GRANGES_ID" for x in focs_links),
        },
        "coordinate_policy": {
            "BED": "0-based half-open [start,end)",
            "GFF3": "1-based closed; converted to [start-1,end) only for sequence slicing",
            "GSE126400": "HOLD; source convention unresolved; no coordinates interpreted",
        },
        "enhancer_status": "FANTOM5_MM9_SEQUENCE_AUDITED; FOCS_LINKS_INFERRED_NOT_CAUSAL" if enhancer_rows and enhancer_held == 0 else "HOLD_ENHANCER_COORDINATE_OR_SOURCE_VALIDATION",
        "interpretation_limits": [
            "Exact sequence extraction validates interval-to-reference consistency, not biological function.",
            "Gene-body overlap is positional only and is not an enhancer-to-gene link.",
            "FANTOM5 enhancer coordinates are putative enhancer annotations; FOCS enhancer-promoter links are inferred candidates, not causal proof.",
            "FOCS raw interaction coordinates are retained as source fields and are not used for sequence slicing.",
            "Nearest-TSS association is not causal evidence.",
            "Day5 CPC and Day7 EB contexts remain separate.",
            "The 1,004 historical JMJD3 MACS-only intervals remain HOLD until reconciled.",
        ],
    }
    (OUT / "NUCLEOTIDE_AUDIT_RUN034.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit["counts"], sort_keys=True))
    if audit["counts"]["peak_held"] or audit["counts"]["gene_held"] or audit["counts"]["enhancer_held"]:
        raise SystemExit("Audit completed with HOLD records; inspect output artifact. No records were promoted.")
    print("RUN034_SEQUENCE_AUDIT_PASS")

if __name__ == "__main__":
    main()
