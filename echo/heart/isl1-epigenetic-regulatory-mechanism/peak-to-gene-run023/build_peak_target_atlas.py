#!/usr/bin/env python3
"""Build conservative ISL1 ChIP peak -> E8.75 ATAC -> independent RNA candidate atlas."""
from pathlib import Path
import sys
import pandas as pd

if len(sys.argv) != 2:
    raise SystemExit("Usage: build_peak_target_atlas.py <RUN022 results/isl1_run022 directory>")
root=Path(sys.argv[1]); out=root/"results"; meta=root/"metadata"
overlap=root/"ISL1_ChIP_x_ATAC_Isl1KO_FDR05.tsv"
nearest=root/"ISL1_ATAC_Isl1KO_nearest_TSS.tsv"
rna=out/"RNA_Isl1KO_vs_WT.csv"
if not overlap.exists() or not nearest.exists() or not rna.exists():
    raise SystemExit("RUN022 ChIP x ATAC overlap, nearest-TSS table or RNA DE file missing; no atlas emitted.")

# MACS narrowPeak (10 cols) followed by ATAC BED4 (4 cols), produced by bedtools intersect -wa -wb.
ov=pd.read_csv(overlap,sep="\t",header=None)
if ov.shape[1] < 14:
    raise SystemExit(f"Expected >=14 columns (narrowPeak10 + ATAC4), found {ov.shape[1]}.")
ov=ov.iloc[:,:14].copy()
ov.columns=["chip_chrom","chip_start","chip_end","chip_peak_name","chip_score","chip_strand","chip_signal","chip_p","chip_q","chip_summit",
            "atac_chrom","atac_start","atac_end","atac_peak_id"]
near=pd.read_csv(nearest,sep="\t",header=None,
 names=["atac_chrom","atac_start","atac_end","atac_peak_id","gene_chrom","tss_start","tss_end","gene_id","gene_name","gene_strand","distance_bp"])
de=pd.read_csv(rna)
de["gene_id"]=de["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
near["gene_id"]=near["gene_id"].astype(str).str.replace(r"\.\d+$","",regex=True)
near["gene_name"]=near["gene_name"].astype(str).str.upper()
ov["atac_peak_id"]=ov["atac_peak_id"].astype(str)
near["atac_peak_id"]=near["atac_peak_id"].astype(str)
de["gene_id"]=de["gene_id"].astype(str)
joined=ov.merge(near,on=["atac_chrom","atac_start","atac_end","atac_peak_id"],how="left")
joined=joined.merge(de,on="gene_id",how="left",suffixes=("","_RNA"))
joined["distance_bp"]=pd.to_numeric(joined["distance_bp"],errors="coerce")
joined["padj"]=pd.to_numeric(joined["padj"],errors="coerce")
joined["log2FoldChange"]=pd.to_numeric(joined["log2FoldChange"],errors="coerce")
joined["gene_name"]=joined["gene_name"].fillna("").astype(str).str.upper()
# Literature registry is embedded here so output remains self-contained.
lit={
"MYOCD":("A","ISL1 ChIP at distal regulatory region; ISL1/JMJD3-associated H3K27me3 regulation at enhancer","mouse ESC-derived cardiac progenitor / differentiating EB"),
"MEF2C":("A","ISL1/JMJD3-associated enhancer H3K27me3 regulation; cardiac differentiation target","mouse ESC-derived cardiac progenitor / differentiating EB"),
"FGF10":("A","ISL1 ChIP-seq binding at distal regulatory region","day-7 differentiating mouse ESC embryoid bodies"),
"TBX3":("A","ISL1 ChIP-seq binding at distal regulatory region","day-7 differentiating mouse ESC embryoid bodies"),
"GATA6":("B","ISL1 ChIP-seq-bound candidate locus","day-7 differentiating mouse ESC embryoid bodies"),
"SMARCD3":("B","ISL1 ChIP-seq-bound candidate; SWI/SNF cardiac chromatin context","day-7 differentiating mouse ESC embryoid bodies"),
"TBX20":("B","ISL1 ChIP-seq-bound candidate locus","day-7 differentiating mouse ESC embryoid bodies"),
"MYL4":("B","ISL1 occupancy at CP-specific locus","human iPSC-derived cardiac progenitors"),
"TTN":("B","selected Ttn promoter probe in in-vitro nucleosomal DNA binding assay","mouse cardiac progenitor mechanistic study"),
"TBX5":("HOLD","ISL1 occupancy increases after NKX2.5 loss; perturbation-specific ectopic redistribution","human iPSC-derived CP with NKX2.5 perturbation"),
}
joined["literature_tier"]=joined["gene_name"].map(lambda g:lit.get(g,("C","",""))[0])
joined["literature_evidence"]=joined["gene_name"].map(lambda g:lit.get(g,("","",""))[1])
joined["literature_model"]=joined["gene_name"].map(lambda g:lit.get(g,("","",""))[2])
joined["tss_class"]=joined["distance_bp"].apply(lambda x:"promoter_proximal_2kb" if pd.notna(x) and x<=2000 else ("proximity_only_100kb" if pd.notna(x) and x<=100000 else "distant_unassigned"))
def tier(r):
    if r["gene_name"]=="TBX5": return "HOLD_context_specific"
    if pd.notna(r["padj"]) and r["padj"]<0.05 and r["literature_tier"] in ("A","B"): return "Tier_1_integrated_candidate_not_causal"
    if r["literature_tier"] in ("A","B"): return "Tier_2_peak_overlap_candidate"
    return "Tier_3_new_or_unannotated_peak_candidate"
joined["atlas_tier"]=joined.apply(tier,axis=1)
joined["causal_status"]="NOT_ESTABLISHED"
joined["interpretation_note"]="Independent E8.75 RNA cohort; nearest-TSS is candidate assignment only; ChIP n=1 IP plus input."
cols=["chip_chrom","chip_start","chip_end","chip_peak_name","chip_score","chip_signal","chip_q","chip_summit",
      "atac_chrom","atac_start","atac_end","atac_peak_id","gene_id","gene_name","distance_bp","tss_class",
      "baseMean","log2FoldChange","lfcSE","stat","pvalue","padj","literature_tier","literature_evidence","literature_model","atlas_tier","causal_status","interpretation_note"]
result=joined[cols].sort_values(["atlas_tier","padj"],na_position="last")
dest=out/"ISL1_PEAK_TO_CARDIAC_TARGET_ATLAS_RUN023.tsv"
result.to_csv(dest,sep="\t",index=False)
print(f"Rows: {len(result)}; genes: {result.gene_name.nunique()}; output: {dest}")
