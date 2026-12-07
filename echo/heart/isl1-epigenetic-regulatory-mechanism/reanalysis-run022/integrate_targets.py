#!/usr/bin/env python3
"""Conservative peak-to-gene integration: overlap evidence + nearest-TSS label + RNA-DE lookup."""
import csv, subprocess, sys
from pathlib import Path
import pandas as pd

root=Path(sys.argv[1]); out=root/"results"; peaks=root/"peaks"; meta=root/"metadata"
chip=peaks/"ISL1_embryo_ChIP"/"ISL1_embryo_peaks.narrowPeak"
if not chip.exists(): raise SystemExit("Embryonic ISL1 ChIP peak file absent; cannot construct peak links.")
atac=root/"atac_consensus_peaks.bed"
tss=meta/"gene_tss.bed"
# Keep only reproducible differential-accessibility calls passing BH FDR < 0.05.
def make_diff_bed(result_csv, dest):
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
    d=make_diff_bed(res,root/f"ATAC_{contrast}_FDR05.bed")
    # ISL1 ChIP overlap with differential ATAC peaks.
    overlap=root/f"ISL1_ChIP_x_ATAC_{contrast}_FDR05.tsv"
    with overlap.open("w") as f:
        subprocess.run(["bedtools","intersect","-wa","-wb","-a",str(chip)," -b",str(root/f"ATAC_{contrast}_FDR05.bed")],
                       check=False,stdout=f)
    # bedtools closest assigns nearest gene TSS; it is NOT enhancer validation.
    linkbed=root/f"ISL1_ATAC_{contrast}_nearest_TSS.tsv"
    with linkbed.open("w") as f:
        subprocess.run(["bedtools","closest","-a",str(root/f"ATAC_{contrast}_FDR05.bed"),"-b",str(tss),"-d"],check=True,stdout=f)
    cols=["chrom","start","end","peak_id","gene_chrom","gene_tss_start","gene_tss_end","gene_id","gene_name","strand","distance_bp"]
    links=pd.read_csv(linkbed,sep="\t",header=None,names=cols)
    links["link_class"]=links["distance_bp"].apply(lambda x:"promoter_proximal_2kb" if x<=2000 else ("proximity_only_100kb" if x<=100000 else "distant_unassigned"))
    de=pd.read_csv(out/"RNA_Isl1KO_vs_WT.csv")
    de["gene_id"]=de["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
    links["gene_id"]=links["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
    merged=links.merge(de,on="gene_id",how="left",suffixes=("","_RNA"))
    merged.to_csv(out/f"ISL1_ATAC_{contrast}_RNA_candidate_links.csv",index=False)
print("Wrote conservative ISL1/ATAC/RNA candidate link tables.")
