#!/usr/bin/env python3
"""Recompute ISL1 ChIP-seq peaks from public SRA raw reads. No causal claims."""
from __future__ import annotations
import csv, gzip, hashlib, json, os, re, shutil, subprocess, time, urllib.parse, urllib.request
from pathlib import Path
import pandas as pd

BASE=Path("echo/heart/isl1-epigenetic-regulatory-mechanism/reanalysis-run024")
ROOT=Path("results/isl1_run024")
for d in ("raw","fastq","bam","peaks","qc","metadata","reference","annotations"):
    (ROOT/d).mkdir(parents=True,exist_ok=True)
manifest=list(csv.DictReader((BASE/"sample_manifest.tsv").open(),delimiter="\t"))

def run(cmd, stdout=None):
    print("+"," ".join(map(str,cmd)),flush=True)
    subprocess.run(list(map(str,cmd)),check=True,stdout=stdout)

def fetch(url,dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists() or dest.stat().st_size<1000:
        print("DOWNLOAD",url,flush=True)
        urllib.request.urlretrieve(url,dest)

def resolve_runs(gsm):
    term=urllib.parse.quote(gsm+"[All Fields]")
    url=f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={term}&retmode=json"
    with urllib.request.urlopen(url,timeout=90) as r: ids=json.load(r).get("esearchresult",{}).get("idlist",[])
    if not ids: raise RuntimeError(f"No SRA UID resolved for {gsm}")
    found={}
    for uid in ids:
        u=f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=sra&id={uid}&rettype=runinfo&retmode=text"
        with urllib.request.urlopen(u,timeout=90) as r: body=r.read().decode("utf-8","replace")
        lines=list(csv.DictReader(body.splitlines()))
        for row in lines:
            acc=row.get("Run","")
            if re.fullmatch(r"SRR\d+",acc):
                found[acc]=row.get("LibraryLayout","")
    if not found: raise RuntimeError(f"No SRR run accessions found for {gsm}; stop rather than guess.")
    layouts={v for v in found.values() if v}
    if len(layouts)>1: raise RuntimeError(f"Mixed SRA layouts for {gsm}: {layouts}")
    return sorted(found), next(iter(layouts),"")

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

# One fixed reference assembly and annotation for all samples.
ref=ROOT/"reference"
fa_gz=ref/"GRCm39.primary_assembly.genome.fa.gz"
gtf_gz=ref/"gencode.vM36.primary_assembly.annotation.gtf.gz"
fetch("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M36/GRCm39.primary_assembly.genome.fa.gz",fa_gz)
fetch("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M36/gencode.vM36.primary_assembly.annotation.gtf.gz",gtf_gz)
fa=ref/"GRCm39.primary_assembly.genome.fa"; gtf=ref/"gencode.vM36.annotation.gtf"
if not fa.exists():
    with gzip.open(fa_gz,"rb") as src,fa.open("wb") as dst: shutil.copyfileobj(src,dst)
if not gtf.exists():
    with gzip.open(gtf_gz,"rb") as src,gtf.open("wb") as dst: shutil.copyfileobj(src,dst)
idx=ref/"bowtie2"/"GRCm39"; idx.parent.mkdir(exist_ok=True)
if not Path(str(idx)+".1.bt2").exists() and not Path(str(idx)+".1.bt2l").exists():
    run(["bowtie2-build",fa,idx])

# Download, QC, align each SRA run independently, then merge per GSM.
bam_by_gsm={}; provenance=[]
for sample in manifest:
    gsm=sample["gsm"]; sid=sample["sample_id"]
    runs,layout=resolve_runs(gsm)
    (ROOT/"metadata"/f"{sid}.srr.txt").write_text("\n".join(runs)+"\n")
    per_run_bams=[]
    for acc in runs:
        rdir=ROOT/"raw"/sid/acc; rdir.mkdir(parents=True,exist_ok=True)
        if layout=="PAIRED":
            expected=[rdir/f"{acc}_1.fastq",rdir/f"{acc}_2.fastq"]
        else:
            expected=[rdir/f"{acc}.fastq"]
        if not all(p.exists() and p.stat().st_size>1000 for p in expected):
            run(["fasterq-dump",acc,"--split-files","--threads","4","--outdir",rdir,"--temp",rdir/"tmp"])
        if layout=="PAIRED":
            r1,r2=expected
            if not r1.exists() or not r2.exists(): raise RuntimeError(f"Paired FASTQ missing for {acc}")
            c1=ROOT/"fastq"/f"{sid}_{acc}_R1.fastq.gz"; c2=ROOT/"fastq"/f"{sid}_{acc}_R2.fastq.gz"
            run(["fastp","-i",r1,"-I",r2,"-o",c1,"-O",c2,"--thread","4","--html",ROOT/"qc"/f"{sid}_{acc}.html","--json",ROOT/"qc"/f"{sid}_{acc}.json"])
            sam=ROOT/"bam"/f"{sid}_{acc}.sam"
            with sam.open("w") as out: run(["bowtie2","--very-sensitive","-x",idx,"-1",c1,"-2",c2,"-p","6"],stdout=out)
            c1.unlink(missing_ok=True); c2.unlink(missing_ok=True)
            r1.unlink(missing_ok=True); r2.unlink(missing_ok=True)
            qname=ROOT/"bam"/f"{sid}_{acc}.qname.bam"; fix=ROOT/"bam"/f"{sid}_{acc}.fixmate.bam"; coord=ROOT/"bam"/f"{sid}_{acc}.coord.bam"
            run(["samtools","view","-b","-q","30","-F","1804",sam,"-o",qname]); sam.unlink(missing_ok=True)
            run(["samtools","sort","-n","-@", "4","-o",fix,qname]); qname.unlink(missing_ok=True)
            run(["samtools","fixmate","-m",fix,ROOT/"bam"/f"{sid}_{acc}.fix.bam"]); fix.unlink(missing_ok=True)
            run(["samtools","sort","-@", "4","-o",coord,ROOT/"bam"/f"{sid}_{acc}.fix.bam"]); (ROOT/"bam"/f"{sid}_{acc}.fix.bam").unlink(missing_ok=True)
            dedup=ROOT/"bam"/f"{sid}_{acc}.dedup.bam"
            run(["samtools","markdup","-r","-@", "4",coord,dedup]); coord.unlink(missing_ok=True)
        else:
            r1=expected[0]
            c1=ROOT/"fastq"/f"{sid}_{acc}_R1.fastq.gz"
            run(["fastp","-i",r1,"-o",c1,"--thread","4","--html",ROOT/"qc"/f"{sid}_{acc}.html","--json",ROOT/"qc"/f"{sid}_{acc}.json"])
            sam=ROOT/"bam"/f"{sid}_{acc}.sam"
            with sam.open("w") as out: run(["bowtie2","--very-sensitive","-x",idx,"-U",c1,"-p","6"],stdout=out)
            c1.unlink(missing_ok=True); r1.unlink(missing_ok=True)
            rawbam=ROOT/"bam"/f"{sid}_{acc}.bam"
            qname=ROOT/"bam"/f"{sid}_{acc}.qname.bam"; fix=ROOT/"bam"/f"{sid}_{acc}.fixmate.bam"; coord=ROOT/"bam"/f"{sid}_{acc}.coord.bam"
            run(["samtools","view","-b","-q","30","-F","1804",sam,"-o",rawbam]); sam.unlink(missing_ok=True)
            run(["samtools","sort","-n","-@", "4","-o",qname,rawbam]); rawbam.unlink(missing_ok=True)
            run(["samtools","fixmate","-m",qname,fix]); qname.unlink(missing_ok=True)
            run(["samtools","sort","-@", "4","-o",coord,fix]); fix.unlink(missing_ok=True)
            dedup=ROOT/"bam"/f"{sid}_{acc}.dedup.bam"
            run(["samtools","markdup","-r","-@", "4",coord,dedup]); coord.unlink(missing_ok=True)
        run(["samtools","index",dedup])
        per_run_bams.append(dedup)
        stat=subprocess.run(["samtools","flagstat",dedup],check=True,capture_output=True,text=True).stdout
        (ROOT/"qc"/f"{sid}_{acc}.flagstat.txt").write_text(stat)
        provenance.append({"gsm":gsm,"srr":acc,"library_layout":layout,"bam_sha256":sha256(dedup)})
    merged=ROOT/"bam"/f"{sid}.merged.bam"
    if len(per_run_bams)==1: shutil.copy2(per_run_bams[0],merged)
    else: run(["samtools","merge","-f","-@", "4",merged,*per_run_bams])
    run(["samtools","index",merged])
    bam_by_gsm[gsm]=merged

# MACS3 peak calling: embryonic single IP and two separate CPC IP replicates.
peak_calls=[]
for sample in manifest:
    if sample["assay"]!="ChIP": continue
    gsm=sample["gsm"]; sid=sample["sample_id"]; control=bam_by_gsm[sample["control_gsm"]]
    outdir=ROOT/"peaks"/sid; outdir.mkdir(parents=True,exist_ok=True)
    # MACS3 BAMPE handles paired fragments; BAM single-end uses explicit extension.
    layout=next(x for x in provenance if x["gsm"]==gsm)["library_layout"]
    fmt="BAMPE" if layout=="PAIRED" else "BAM"
    extra=[] if fmt=="BAMPE" else ["--nomodel","--extsize","150"]
    run(["macs3","callpeak","-t",bam_by_gsm[gsm],"-c",control,"-f",fmt,"-g","mm","-n",sid,"--outdir",outdir,"-q","0.01",*extra])
    peak=outdir/f"{sid}_peaks.narrowPeak"
    summit=outdir/f"{sid}_summits.bed"
    if not peak.exists(): raise RuntimeError(f"MACS3 did not produce {peak}")
    peak_calls.append({"sample_id":sid,"gsm":gsm,"context":sample["context"],"peak_file":str(peak),"peak_count":sum(1 for _ in peak.open())})

# CPC consensus: intervals supported by both separately called IP replicates.
cpc=[Path(x["peak_file"]) for x in peak_calls if x["context"]=="Day5_CPC_in_vitro"]
if len(cpc)!=2: raise RuntimeError(f"Expected two CPC replicate peak files; found {len(cpc)}")
consensus=ROOT/"peaks"/"CPC_replicate_overlap_consensus.bed"
run(["bedtools","intersect","-a",cpc[0],"-b",cpc[1],"-u"],stdout=consensus.open("w"))

# Parse GENCODE gene TSS and annotate nearest TSS for every peak, explicitly as proximity only.
genes=[]
with gtf.open() as f:
    for line in f:
        if line.startswith("#"): continue
        z=line.rstrip("\n").split("\t")
        if len(z)<9 or z[2]!="gene": continue
        attrs=dict(re.findall(r'([A-Za-z0-9_]+) "([^"]+)"',z[8]))
        name=attrs.get("gene_name",""); gid=attrs.get("gene_id","")
        if not name or not gid: continue
        start=int(z[3])-1; end=int(z[4]); tss=start if z[6]=="+" else end-1
        genes.append((z[0],tss,name,gid,z[6]))
ann=ROOT/"annotations"/"peak_nearest_TSS.tsv"
with ann.open("w") as out:
    out.write("context\tpeak_file\tchrom\tstart\tend\tpeak_name\tpeak_score\tnearest_gene\tgene_id\tstrand\ttss_distance_bp\tlink_status\n")
    for item in peak_calls:
        with open(item["peak_file"]) as pf:
            for line in pf:
                z=line.rstrip("\n").split("\t")
                chrom,start,end,name,score=z[:5]; s=int(start); e=int(end); center=(s+e)//2
                same=[g for g in genes if g[0]==chrom]
                if not same: continue
                g=min(same,key=lambda x:abs(x[1]-center))
                dist=abs(g[1]-center)
                out.write(f'{item["context"]}\t{item["peak_file"]}\t{chrom}\t{s}\t{e}\t{name}\t{score}\t{g[2]}\t{g[3]}\t{g[4]}\t{dist}\tPROXIMITY_ONLY_NOT_ENHANCER_LINK\n')

# Embryo vs CPC coordinate overlap is reported, never collapsed into a shared biological result.
embryo=[Path(x["peak_file"]) for x in peak_calls if x["context"]=="E8.25_E9.0_embryo"]
if len(embryo)!=1: raise RuntimeError("Expected one embryonic IP peak set.")
overlap=ROOT/"annotations"/"embryo_vs_CPC_peak_overlap.tsv"
run(["bedtools","intersect","-a",embryo[0],"-b",consensus,"-wa","-wb"],stdout=overlap.open("w"))

manifest_out={
 "run_id":"RUN024","spec_version":"NO_VERSION","reference":"GRCm39 primary assembly",
 "annotation":"GENCODE mouse M36","coordinate_convention":"0-based half-open BED/narrowPeak",
 "datasets":{"embryonic":"GSE126398 GSM3597759 IP / GSM3597760 input; n=1 IP",
             "day5_cpc":"GSE126400 GSM3597784 and GSM3597785 IP replicates / GSM3597783 input; n=2 IP"},
 "sra_runs":provenance,"peak_calls":peak_calls,
 "causal_status":"NOT_ESTABLISHED",
 "limitations":["Embryonic ChIP has one IP and one input; descriptive occupancy only.",
                "Day-5 CPC is a distinct in-vitro context and is not pooled with embryonic tissue.",
                "Nearest-TSS is proximity only; no enhancer-to-gene causal link is inferred.",
                "No wet-lab validation or gene-control claim is made."],
 "completed_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
}
(ROOT/"run_manifest.json").write_text(json.dumps(manifest_out,indent=2)+"\n")
print(json.dumps(manifest_out,indent=2))
