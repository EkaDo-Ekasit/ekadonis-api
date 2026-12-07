#!/usr/bin/env python3
"""Reproducible E8.75 ISL1 raw-read reanalysis. No results are asserted until this runs."""
from __future__ import annotations
import csv, gzip, json, os, re, shutil, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path("results/isl1_run022")
RAW = ROOT / "raw"
TRIM = ROOT / "fastq"
BAM = ROOT / "bam"
PEAKS = ROOT / "peaks"
QUANT = ROOT / "quant"
META = ROOT / "metadata"
OUT = ROOT / "results"
for p in (RAW, TRIM, BAM, PEAKS, QUANT, META, OUT): p.mkdir(parents=True, exist_ok=True)

BASE = Path("echo/heart/isl1-epigenetic-regulatory-mechanism/reanalysis-run022")
manifest = list(csv.DictReader((BASE / "sample_manifest.tsv").open(), delimiter="\t"))
run_chip = os.getenv("RUN_CHIP", "true").lower() == "true"
manifest = [x for x in manifest if run_chip or x["assay"] not in ("ChIP", "ChIPInput")]
# The embryonic ChIP series is one IP and one input: peak discovery only, not differential ChIP.
with (META / "sample_manifest_used.tsv").open("w") as f:
    w = csv.DictWriter(f, fieldnames=manifest[0].keys(), delimiter="\t"); w.writeheader(); w.writerows(manifest)

def run(args, **kw):
    print("+", " ".join(map(str,args)), flush=True)
    subprocess.run(list(map(str,args)), check=True, **kw)

def fetch(url: str, dest: Path):
    if dest.exists() and dest.stat().st_size > 1000: return
    dest.parent.mkdir(parents=True, exist_ok=True)
    print("DOWNLOAD", url, "->", dest, flush=True)
    urllib.request.urlretrieve(url, dest)

def sra_runs(gsm: str) -> list[str]:
    # GEO GSM is queried through NCBI SRA Entrez; all returned technical runs are retained.
    q = urllib.parse.quote(f"{gsm}[All Fields]")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={q}&retmode=json"
    with urllib.request.urlopen(url, timeout=90) as r: search = json.load(r)
    ids = search.get("esearchresult", {}).get("idlist", [])
    found = set()
    for uid in ids:
        u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=sra&id={uid}&retmode=json"
        with urllib.request.urlopen(u, timeout=90) as r: summary = json.load(r)
        rec = summary.get("result", {}).get(str(uid), {})
        blob = json.dumps(rec)
        found.update(re.findall(r"SRR\d+", blob))
    if not found:
        raise RuntimeError(f"Could not resolve an SRA run accession for {gsm}; stop rather than guess.")
    return sorted(found)

def fastq_for_sample(sample):
    sid, gsm = sample["sample_id"], sample["gsm"]
    runs = sra_runs(gsm)
    (META / f"{sid}.sra_runs.txt").write_text("\n".join(runs)+"\n")
    merged = []
    for i, acc in enumerate(runs, 1):
        dest = RAW / sid / acc
        dest.mkdir(parents=True, exist_ok=True)
        if not list(dest.glob("*.fastq")):
            run(["fasterq-dump", acc, "--split-files", "--threads", "4", "--outdir", dest, "--temp", dest / "tmp"])
        r1 = dest / f"{acc}_1.fastq"
        r2 = dest / f"{acc}_2.fastq"
        single = dest / f"{acc}.fastq"
        if r1.exists():
            merged.append((r1, r2 if r2.exists() else None))
        elif single.exists():
            merged.append((single, None))
        else:
            candidates = list(dest.glob("*.fastq"))
            if not candidates: raise RuntimeError(f"No FASTQ output for {acc}")
            merged.append((candidates[0], None))
    paired = all(x[1] is not None for x in merged)
    if any((x[1] is None) != (not paired) for x in merged):
        raise RuntimeError(f"Mixed single/paired SRA runs within {gsm}; inspect run metadata.")
    raw1, raw2 = TRIM / f"{sid}.raw_R1.fastq", TRIM / f"{sid}.raw_R2.fastq"
    with raw1.open("wb") as o1:
        for a,b in merged:
            with a.open("rb") as f: shutil.copyfileobj(f,o1)
    if paired:
        with raw2.open("wb") as o2:
            for a,b in merged:
                with b.open("rb") as f: shutil.copyfileobj(f,o2)
    # Remove per-run temporary FASTQs after the merged sample FASTQ is safely written.
    for a,b in merged:
        a.unlink(missing_ok=True)
        if b: b.unlink(missing_ok=True)
    clean1, clean2 = TRIM / f"{sid}_R1.fastq.gz", TRIM / f"{sid}_R2.fastq.gz"
    if paired:
        run(["fastp","-i",raw1,"-I",raw2,"-o",clean1,"-O",clean2,"--thread","4",
             "--html",TRIM/f"{sid}.fastp.html","--json",TRIM/f"{sid}.fastp.json"])
        raw2.unlink(missing_ok=True)
    else:
        run(["fastp","-i",raw1,"-o",clean1,"--thread","4",
             "--html",TRIM/f"{sid}.fastp.html","--json",TRIM/f"{sid}.fastp.json"])
    raw1.unlink(missing_ok=True)
    return clean1, clean2 if paired else None

# One GRCm39 reference for ATAC, ChIP and RNA annotation/quantification.
ref = ROOT / "reference"; ref.mkdir(exist_ok=True)
genome_gz = ref / "GRCm39.primary_assembly.genome.fa.gz"
gtf_gz = ref / "gencode.vM36.primary_assembly.annotation.gtf.gz"
fetch("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M36/GRCm39.primary_assembly.genome.fa.gz", genome_gz)
fetch("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M36/gencode.vM36.primary_assembly.annotation.gtf.gz", gtf_gz)
genome = ref / "GRCm39.fa"; gtf = ref / "annotation.gtf"
for src,dst in ((genome_gz,genome),(gtf_gz,gtf)):
    if not dst.exists():
        with gzip.open(src,"rb") as fi, dst.open("wb") as fo: shutil.copyfileobj(fi,fo)

bowtie_prefix = ref / "bt2" / "GRCm39"
bowtie_prefix.parent.mkdir(exist_ok=True)
if not Path(str(bowtie_prefix)+".1.bt2").exists() and not Path(str(bowtie_prefix)+".1.bt2l").exists():
    run(["bowtie2-build",genome,bowtie_prefix])
hisat_prefix = ref / "hisat2" / "GRCm39"
hisat_prefix.parent.mkdir(exist_ok=True)
if not Path(str(hisat_prefix)+".1.ht2").exists() and not Path(str(hisat_prefix)+".1.ht2l").exists():
    run(["hisat2-build","-p","6",genome,hisat_prefix])
genome.unlink(missing_ok=True)

# Gene TSS table from the same GENCODE M36 / GRCm39 annotation.
tss = META / "gene_tss.bed"
if not tss.exists():
    genes = {}
    with gtf.open() as f:
        for line in f:
            if line.startswith("#"): continue
            z=line.rstrip("\n").split("\t")
            if len(z)<9 or z[2]!="gene": continue
            attrs=dict(re.findall(r'([A-Za-z0-9_]+) "([^"]+)"',z[8]))
            gid=attrs.get("gene_id")
            if not gid: continue
            start=int(z[3])-1; end=int(z[4]); pos=start if z[6]=="+" else end-1
            genes[gid]=(z[0],pos,z[6],attrs.get("gene_name",gid))
    with tss.open("w") as f:
        for gid,(chrom,pos,strand,name) in genes.items():
            f.write(f"{chrom}\t{pos}\t{pos+1}\t{gid}\t{name}\t{strand}\n")

bam_by_id, layout_by_id = {}, {}

for sample in manifest:
    assay, sid = sample["assay"], sample["sample_id"]
    if assay not in ("ATAC","ChIP","ChIPInput","RNA"): continue
    r1,r2 = fastq_for_sample(sample)
    if assay == "RNA":
        sam=BAM/f"{sid}.sam"; bam=BAM/f"{sid}.sorted.bam"
        cmd=["hisat2","--very-sensitive","-x",hisat_prefix,"-p","6"]
        cmd += ["-1",r1,"-2",r2] if r2 else ["-U",r1]
        with sam.open("w") as out: run(cmd,stdout=out)
        run(["samtools","view","-b","-q","30","-F","1804",sam,"-o",BAM/f"{sid}.bam"])
        run(["samtools","sort","-@","4","-o",bam,BAM/f"{sid}.bam"])
        run(["samtools","index",bam])
        sam.unlink(missing_ok=True); (BAM/f"{sid}.bam").unlink(missing_ok=True)
        r1.unlink(missing_ok=True)
        if r2: r2.unlink(missing_ok=True)
        bam_by_id[sid]=bam
        layout_by_id[sid]=(r2 is not None)
        continue
    sam = BAM / f"{sid}.sam"
    bam = BAM / f"{sid}.sorted.bam"
    cmd=["bowtie2","--very-sensitive","-x",bowtie_prefix,"-p","6"]
    cmd += ["-1",r1,"-2",r2] if r2 else ["-U",r1]
    with sam.open("w") as out: run(cmd,stdout=out)
    run(["samtools","view","-b","-q","30","-F","1804",sam,"-o",BAM/f"{sid}.bam"])
    run(["samtools","sort","-@","4","-o",bam,BAM/f"{sid}.bam"])
    run(["samtools","index",bam])
    sam.unlink(missing_ok=True); (BAM/f"{sid}.bam").unlink(missing_ok=True)
    r1.unlink(missing_ok=True)
    if r2: r2.unlink(missing_ok=True)
    bam_by_id[sid]=bam\n    layout_by_id[sid]=(r2 is not None)
    if assay=="ATAC":
        peakdir=PEAKS/sid; peakdir.mkdir(exist_ok=True)
        fmt="BAMPE" if r2 else "BAM"
        extra=[] if r2 else ["--nomodel","--shift","-100","--extsize","200"]
        run(["macs3","callpeak","-t",bam,"-f",fmt,"-g","mm","-n",sid,"--outdir",peakdir,"-q","0.01",*extra])
    elif assay=="ChIP":
        inp=sample["control_gsm"]
        input_sample=next(x for x in manifest if x["gsm"]==inp)
        input_bam=bam_by_id.get(input_sample["sample_id"])
        if input_bam is None: raise RuntimeError("ChIP input must be processed before IP; manifest order is invalid.")
        peakdir=PEAKS/"ISL1_embryo_ChIP"; peakdir.mkdir(exist_ok=True)
        fmt="BAMPE" if r2 else "BAM"
        extra=[] if r2 else ["--nomodel"]
        run(["macs3","callpeak","-t",bam,"-c",input_bam,"-f",fmt,"-g","mm","-n","ISL1_embryo","--outdir",peakdir,"-q","0.01",*extra])

# Unified ATAC peak universe; count fragments/read pairs on the same intervals.
narrow=sorted(PEAKS.glob("ATAC_*/*_peaks.narrowPeak"))
if not narrow: raise RuntimeError("No ATAC narrowPeak files were produced.")
merged=ROOT/"atac_consensus_peaks.bed"
with subprocess.Popen(["bash","-lc","cat "+ " ".join("'" + str(p) + "'" for p in narrow) + " | sort -k1,1 -k2,2n | bedtools merge -i -"],stdout=subprocess.PIPE) as proc:
    data=proc.communicate()[0]
    if proc.returncode: raise RuntimeError("bedtools merge failed")
with merged.open("w") as f:
    for i,line in enumerate(data.decode().splitlines(),1):
        a=line.split("\t"); f.write("\t".join(a[:3]+[f"peak_{i:07d}"])+"\n")
saf=ROOT/"atac_consensus_peaks.saf"
with merged.open() as src, saf.open("w") as dst:
    dst.write("GeneID\tChr\tStart\tEnd\tStrand\n")
    for line in src:
        chrom,start0,end,peak_id=line.rstrip("\n").split("\t")
        dst.write(f"{peak_id}\t{chrom}\t{int(start0)+1}\t{end}\t.\n")
bam_samples=[x for x in manifest if x["assay"]=="ATAC"]
layouts={layout_by_id[x["sample_id"]] for x in bam_samples}
if len(layouts)!=1:
    raise RuntimeError("ATAC samples have mixed single/paired-end layouts; split the count model rather than mix incompatible count units.")
fc=ROOT/"featureCounts_atac.txt"
fc_cmd=["featureCounts","-T","6","-Q","30","-F","SAF","-a",saf,"-o",fc]
if True in layouts:
    fc_cmd += ["-p","--countReadPairs","-B","-C"]
fc_cmd += [bam_by_id[x["sample_id"]] for x in bam_samples]
run(fc_cmd)
fc_table=__import__("pandas").read_csv(fc,sep="\t",comment="#")
count_cols=list(fc_table.columns[6:])
if len(count_cols)!=len(bam_samples): raise RuntimeError("featureCounts sample-column count mismatch.")
counts_out=ROOT/"atac_peak_counts.tsv"
with counts_out.open("w") as f:
    f.write("chrom\tstart\tend\tpeak_id\t"+"\t".join(x["sample_id"] for x in bam_samples)+"\n")
    for _,row in fc_table.iterrows():
        values=[str(int(row[c])) for c in count_cols]
        f.write("\t".join([str(row["Chr"]),str(int(row["Start"])-1),str(int(row["End"])),str(row["Geneid"]),*values])+"\n")
with (META/"atac_samples.tsv").open("w") as f:
    f.write("sample_id\tcondition\n")
    for x in bam_samples: f.write(f'{x["sample_id"]}\t{x["condition"]}\n')
with (META/"rna_samples.tsv").open("w") as f:
    f.write("sample_id\tcondition\n")
    for x in manifest:
        if x["assay"]=="RNA": f.write(f'{x["sample_id"]}\t{x["condition"]}\n')

# Gene-level exon counts from HISAT2 spliced alignments on GRCm39.
rna_samples=[x for x in manifest if x["assay"]=="RNA"]
rna_layouts={layout_by_id[x["sample_id"]] for x in rna_samples}
if len(rna_layouts)!=1:
    raise RuntimeError("RNA samples have mixed single/paired-end layouts; do not mix count units.")
rna_fc=ROOT/"featureCounts_rna.txt"
rna_fc_cmd=["featureCounts","-T","6","-Q","30","-a",gtf,"-o",rna_fc,"-t","exon","-g","gene_id"]
if True in rna_layouts:
    rna_fc_cmd += ["-p","--countReadPairs","-B","-C"]
rna_fc_cmd += [bam_by_id[x["sample_id"]] for x in rna_samples]
run(rna_fc_cmd)
rna_table=__import__("pandas").read_csv(rna_fc,sep="\t",comment="#")
rna_count_cols=list(rna_table.columns[6:])
if len(rna_count_cols)!=len(rna_samples): raise RuntimeError("RNA featureCounts sample-column count mismatch.")
rna_counts_out=ROOT/"rna_gene_counts.tsv"
with rna_counts_out.open("w") as f:
    f.write("gene_id\t"+"\t".join(x["sample_id"] for x in rna_samples)+"\n")
    for _,row in rna_table.iterrows():
        f.write("\t".join([str(row["Geneid"]),*[str(int(row[c])) for c in rna_count_cols]])+"\n")

# Published processed tracks/tables are retained as external comparison inputs, not substituted for raw-read results.
processed = ROOT/"published_processed"; processed.mkdir(exist_ok=True)
geo = "https://ftp.ncbi.nlm.nih.gov/geo/series"
for series,folder,filenames in [
 ("GSE110nnn","GSE110436",["GSE110436_E8_75_Brg1_KO_ATAC-seq.bw","GSE110436_E8_75_Isl1_KO_ATAC-seq.bw","GSE110436_E8_75_control_ATAC-seq.bw","GSE110436_E8_75_control_ATAC-seq_peaks_annot.txt.gz"]),
 ("GSE126nnn","GSE126406",["GSE126406_E8_75_Isl1_KO_RNA_seq.bw.gz","GSE126406_E8_75_Isl1_wt_RNA_seq.bw.gz","GSE126406_E8_75_Isl1_KO_quanty_transcripts_diff_expr.txt.gz"])
]:
    for fn in filenames:
        try: fetch(f"{geo}/{series}/{folder}/suppl/{fn}",processed/fn)
        except Exception as e: print("WARN processed supplement unavailable:",fn,str(e),flush=True)

# Run DESeq2 and build conservative ISL1-peak / differential-ATAC / RNA candidate table.
run(["Rscript",str(BASE/"deseq2_analysis.R"),str(ROOT),str(multicov),str(rna_counts_out)])
if run_chip:\n    run([sys.executable,str(BASE/"integrate_targets.py"),str(ROOT)])\nelse:\n    print("ChIP disabled: peak-to-gene integration intentionally skipped.", flush=True)
summary = {
 "reference":"GRCm39 / GENCODE M36",
 "raw_read_samples":len(manifest),
 "assay_counts":{a:sum(x["assay"]==a for x in manifest) for a in sorted(set(x["assay"] for x in manifest))},
 "sra_run_accessions":{p.stem:p.read_text().splitlines() for p in META.glob("*.sra_runs.txt")},
 "limitations":["ATAC and RNA are different embryos/sample sets; cross-study integration only.",
                "Embryonic ISL1 ChIP has one IP and one input; peak list is descriptive, not a replicated occupancy contrast.",
                "Distal peak-to-gene links are proximity-only without enhancer perturbation or validated enhancer-gene maps.",
                "No temporal precedence can be inferred from these cross-sectional samples."],
 "completed_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
}
(OUT/"run_manifest.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
