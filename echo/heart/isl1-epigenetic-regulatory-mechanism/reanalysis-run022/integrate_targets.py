#!/usr/bin/env python3
"""Conservative ISL1 ChIP x differential ATAC x RNA integration."""
import subprocess, sys
from pathlib import Path
import pandas as pd

root=Path(sys.argv[1]); out=root/"results"; peaks=root/"peaks"; meta=root/"metadata"
chip=peaks/"ISL1_embryo_ChIP"/"ISL1_embryo_peaks.narrowPeak"
atac=root/"atac_consensus_peaks.bed"
tss=meta/"gene_tss.bed"
if not chip.exists(): raise SystemExit("Embryonic ISL1 ChIP peak file absent.")
if not tss.exists(): raise SystemExit("GRCm39 gene TSS map absent.")

def write_diff_bed(result_csv, dest):
    d=pd.read_csv(result_csv)
    d=d[(d["padj"].notna()) & (d["padj"]<0.05)]
    ids=set(d["peak_id"].astype(str))
    with atac.open() as src, dest.open("w") as dst:
        for line in src:
            if line.rstrip().split("\t")[3] in ids: dst.write(line)
    return d

for contrast in ("Isl1KO","Brg1KO"):
    res=out/f"ATAC_{contrast}_vs_WT.csv"
    if not res.exists(): continue
    diff_bed=root/f"ATAC_{contrast}_FDR05.bed"
    write_diff_bed(res,diff_bed)
    bound_bed=root/f"ISL1_bound_ATAC_{contrast}_FDR05.bed"
    with bound_bed.open("w") as f:
        subprocess.run(["bedtools","intersect","-u","-a",str(diff_bed),"-b",str(chip)],check=True,stdout=f)
    if bound_bed.stat().st_size == 0:
        print(f"No FDR<0.05 differential ATAC intervals overlap embryonic ISL1 ChIP peaks for {contrast}; no candidate links emitted.")
        continue
    overlap=root/f"ISL1_ChIP_x_ATAC_{contrast}_FDR05.tsv"
    with overlap.open("w") as f:
        subprocess.run(["bedtools","intersect","-wa","-wb","-a",str(chip),"-b",str(bound_bed)],check=True,stdout=f)
    nearest=root/f"ISL1_ATAC_{contrast}_nearest_TSS.tsv"
    with nearest.open("w") as f:
        subprocess.run(["bedtools","closest","-a",str(bound_bed),"-b",str(tss),"-d"],check=True,stdout=f)
    cols=["chrom","start","end","peak_id","gene_chrom","gene_tss_start","gene_tss_end","gene_id","gene_name","strand","distance_bp"]
    links=pd.read_csv(nearest,sep="\t",header=None,names=cols)
    links["link_class"]=links["distance_bp"].apply(lambda x:"promoter_proximal_2kb" if x<=2000 else ("proximity_only_100kb" if x<=100000 else "distant_unassigned"))
    de=pd.read_csv(out/"RNA_Isl1KO_vs_WT.csv")
    de["gene_id"]=de["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
    links["gene_id"]=links["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
    merged=links.merge(de,on="gene_id",how="left",suffixes=("","_RNA"))
    merged.to_csv(out/f"ISL1_ATAC_{contrast}_RNA_candidate_links.csv",index=False)
print("Completed conservative ISL1-bound differential-ATAC to nearest-TSS and independent RNA-DE joins.")
