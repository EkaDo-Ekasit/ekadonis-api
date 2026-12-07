#!/usr/bin/env python3
"""RUN027: coordinate-model diagnostics and context-matched peak/ATAC/RNA evidence.
No raw-read reprocessing. Ambiguous coordinates remain HOLD; associations are not causal.
"""
from pathlib import Path
import csv, gzip, hashlib, json, re, urllib.request

OUT=Path("results/isl1_run027"); OUT.mkdir(parents=True,exist_ok=True)
RAW=Path("work/isl1_run027_raw"); RAW.mkdir(parents=True,exist_ok=True)
UA="NEBULA-ISL1-RUN027/1.0 (public GEO research)"
AUDIT=[]
URLS={
 "chip":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",
 "atac":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
 "rna":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
 "bed7":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz",
 "xls7":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl1-7d_peaks.xls.gz",
 "chrom":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes",
 "refgene":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz",
}
def fetch(key):
    req=urllib.request.Request(URLS[key],headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=240) as r: data=r.read()
    p=RAW/(key+".dat"); p.write_bytes(data)
    return p,hashlib.sha256(data).hexdigest(),len(data)
def textfile(p):
    b=p.read_bytes()
    try: b=gzip.decompress(b)
    except (OSError,EOFError): pass
    return b.decode("utf-8",errors="replace")
def split(s): return s.rstrip("\r\n").split("\t")
def norm(s): return re.sub(r"[^a-z0-9]","",str(s).lower().lstrip("#"))
def canonical_symbol(s): return re.sub(r"[^a-z0-9]","",str(s).lower())
def read_peak_table(path):
    lines=[x for x in textfile(path).splitlines() if x.strip()]
    for i,line in enumerate(lines[:30]):
        h=split(line); nh=[norm(x) for x in h]
        if "start" in nh and "end" in nh and ("chr" in nh or "chrom" in nh):
            return h,lines[i+1:]
    raise ValueError("GSE126400 header with chr/start/end not found")
def parse_bed(path):
    rows=[]
    for line in textfile(path).splitlines():
        if not line.strip() or line.startswith("#"): continue
        a=split(line)
        if len(a)<3: continue
        try:
            st,en=int(a[1]),int(a[2])
            if st>=0 and en>st: rows.append((a[0],st,en))
        except ValueError: pass
    return rows
def parse_rna(path):
    lines=[x for x in textfile(path).splitlines() if x.strip() and not x.startswith("#")]
    if not lines: raise ValueError("RNA table empty")
    h=split(lines[0]); nh=[norm(x) for x in h]
    def idx(names):
        for n in names:
            if n in nh: return nh.index(n)
        return None
    gi=idx(["gene","genesymbol","symbol","geneid","gene_name","external_gene_name","transcript"])
    fi=idx(["log2foldchange","logfc","log2fc","logfoldchange"])
    pi=idx(["padj","fdr","adjpval","adjustedpvalue","qvalue"])
    vi=idx(["pvalue","pval"])
    if gi is None: raise ValueError("RNA gene column missing")
    out={}
    for line in lines[1:]:
        a=split(line)
        if len(a)<=gi or not a[gi].strip(): continue
        def val(i):
            try: return float(a[i]) if i is not None and len(a)>i and a[i] not in ("","NA","NaN") else None
            except ValueError: return None
        k=canonical_symbol(a[gi])
        rec={"gene":a[gi],"log2FC":val(fi),"padj":val(pi),"pvalue":val(vi)}
        if k and (k not in out or (rec["padj"] is not None and (out[k]["padj"] is None or rec["padj"]<out[k]["padj"]))): out[k]=rec
    return out,{"header":h,"rows":len(lines)-1,"unique_gene_symbols":len(out)}
# Download public processed files and pinned mm9 reference metadata.
FILES={}
for key in ("chip","atac","rna","bed7","xls7","chrom","refgene"):
    try:
        p,sha,size=fetch(key); FILES[key]=p
        AUDIT.append({"source":key,"url":URLS[key],"sha256":sha,"bytes":size,"status":"DOWNLOADED"})
    except Exception as e:
        AUDIT.append({"source":key,"url":URLS[key],"status":"DOWNLOAD_HOLD","error":str(e)})
if not all(k in FILES for k in ("chip","atac","rna","chrom","refgene")):
    (OUT/"RUN027_STATUS.txt").write_text("STATUS=HOLD_REQUIRED_SOURCE_DOWNLOAD\n")
    (OUT/"COORDINATE_MODEL_AUDIT_RUN027.json").write_text(json.dumps(AUDIT,indent=2))
    raise SystemExit("Required Day5 source or mm9 reference unavailable.")
CHRS={a[0]:int(a[1]) for a in (x.split() for x in textfile(FILES["chrom"]).splitlines()) if len(a)>=2}
REF={}
for line in textfile(FILES["refgene"]).splitlines():
    a=line.split("\t")
    if len(a)<13: continue
    try:
        tss=int(a[4]) if a[3]=="+" else int(a[5])-1
        REF[re.sub(r"\.\d+$","",a[1])]={"tss":tss,"strand":a[3],"symbol":a[12],"chrom":a[2]}
    except (ValueError,IndexError): pass
# Parse ISL1 ChIP peak coordinates and original RefSeq/SYMBOL annotation.
h,lines=read_peak_table(FILES["chip"]); nh=[norm(x) for x in h]
def col(names):
    for n in names:
        if n in nh: return nh.index(n)
    return None
ci,si,ei=col(["chr","chrom","chromosome"]),col(["start"]),col(["end"])
di,ri,gi=col(["distancetotss"]),col(["refseq"]),col(["symbol","genesymbol"])
if None in (ci,si,ei): raise SystemExit("GSE126400 coordinate schema HOLD")
PEAKS=[]
for line in lines:
    a=split(line)
    try:
        chrom=a[ci]; rs=int(float(a[si])); re_=int(float(a[ei]))
        if chrom not in CHRS or rs<0 or re_<=rs: continue
        d=int(float(a[di])) if di is not None and len(a)>di and re.match(r"^-?\d+$",a[di]) else None
        ref=a[ri].strip() if ri is not None and len(a)>ri else ""
        sym=a[gi].strip() if gi is not None and len(a)>gi else ""
        PEAKS.append({"chrom":chrom,"raw_start":rs,"raw_end":re_,"reported_tss_distance":d,"refseq":ref,"symbol":sym})
    except (ValueError,IndexError): pass
# Compare multiple plausible distance-to-TSS conventions for each coordinate hypothesis.
models={}
for conv in ("BED0_HALF_OPEN","ONE_BASED_INCLUSIVE"):
    for mode in ("GENOMIC_SIGNED","REVERSE_SIGNED","STRAND_ORIENTED","ABSOLUTE"):
        matches=0; n=0
        for p in PEAKS:
            if p["reported_tss_distance"] is None or not p["refseq"]: continue
            g=REF.get(re.sub(r"\.\d+$","",p["refseq"]))
            if not g or g["chrom"]!=p["chrom"]: continue
            n+=1
            mid=(p["raw_start"]+p["raw_end"])/2 if conv=="BED0_HALF_OPEN" else (p["raw_start"]-1+p["raw_end"])/2
            delta=mid-g["tss"]
            if mode=="GENOMIC_SIGNED": pred=delta
            elif mode=="REVERSE_SIGNED": pred=-delta
            elif mode=="STRAND_ORIENTED": pred=delta*(1 if g["strand"]=="+" else -1)
            else: pred=abs(delta)
            if round(pred)==p["reported_tss_distance"]: matches+=1
        models[conv+"|"+mode]={"tested":n,"matches":matches,"rate":matches/n if n else 0}
byconv={c:max([v["rate"] for k,v in models.items() if k.startswith(c+"|")]+[0]) for c in ("BED0_HALF_OPEN","ONE_BASED_INCLUSIVE")}
ranked=sorted(models.items(),key=lambda kv:kv[1]["rate"],reverse=True)
chosen=None
if ranked and ranked[0][1]["tested"]>=500 and ranked[0][1]["rate"]>=0.80:
    topconv=ranked[0][0].split("|")[0]
    other=max(v for c,v in byconv.items() if c!=topconv)
    same=sorted([v["rate"] for k,v in models.items() if k.startswith(topconv+"|")],reverse=True)
    if byconv[topconv]-other>=0.05 and len(same)>1 and same[0]-same[1]>=0.02:
        chosen=topconv
AUDIT.append({"source":"GSE126400_coordinate_model_diagnostic","rows":len(PEAKS),"models":models,"best_models":ranked[:8],"best_rate_by_convention":byconv,"selected_convention":chosen or "HOLD_AMBIGUOUS_OR_LOW_SUPPORT"})
# Day5 CPC ATAC and RNA: keep context, assay and perturbation differences explicit.
ATAC=parse_bed(FILES["atac"])
RNA,rmeta=parse_rna(FILES["rna"])
AUDIT.append({"source":"GSE81815","context":"Day5_mouse_CPC","build":"mm9","kind":"published_control_ATAC_peak_set","rows":len(ATAC),"coordinate_convention":"BED_0_BASED_HALF_OPEN"})
AUDIT.append({"source":"GSE126401","context":"Day5_mouse_CPC","build":"mm9","kind":"control_vs_Isl1_KO_RNA_DE","schema":rmeta})
ATAC_BY={}
for c,s,e in ATAC: ATAC_BY.setdefault(c,[]).append((s,e))
def overlaps(chrom,st,en):
    return sum(1 for s,e in ATAC_BY.get(chrom,[]) if s<en and e>st)
OUTROWS=[]
for p in PEAKS:
    bounds_bed=0<=p["raw_start"]<p["raw_end"]<=CHRS[p["chrom"]]
    bounds_1b=0<=p["raw_start"]-1<p["raw_end"]<=CHRS[p["chrom"]]
    ov_bed=overlaps(p["chrom"],p["raw_start"],p["raw_end"]) if bounds_bed else ""
    ov_1b=overlaps(p["chrom"],p["raw_start"]-1,p["raw_end"]) if bounds_1b else ""
    if chosen=="BED0_HALF_OPEN": st,en=p["raw_start"],p["raw_end"]; coord="VERIFIED_BY_TSS_MODEL"; ov=ov_bed
    elif chosen=="ONE_BASED_INCLUSIVE": st,en=p["raw_start"]-1,p["raw_end"]; coord="VERIFIED_BY_TSS_MODEL"; ov=ov_1b
    else: st,en="",""; coord="HOLD"; ov=""
    rna=RNA.get(canonical_symbol(p["symbol"]))
    OUTROWS.append({
        "dataset":"GSE126400","context":"Day5_mouse_CPC","build":"mm9","chromosome":p["chrom"],
        "raw_start":p["raw_start"],"raw_end":p["raw_end"],"start_0based":st,"end_exclusive":en,
        "coordinate_status":coord,"coordinate_hypothesis_selected":chosen or "HOLD",
        "bounds_valid_bed0":bounds_bed,"bounds_valid_1based":bounds_1b,
        "ATAC_overlap_count_bed0_sensitivity":ov_bed,"ATAC_overlap_count_1based_sensitivity":ov_1b,
        "ATAC_overlap_count_selected":ov,"ATAC_link_status":"OVERLAP_VALIDATED" if chosen and ov else ("NO_OVERLAP_VALIDATED" if chosen else "PROVISIONAL_ONLY_COORDINATE_HOLD"),
        "source_annotated_symbol":p["symbol"],"source_refseq":p["refseq"],
        "RNA_symbol_match":rna["gene"] if rna else "NO_MATCH",
        "RNA_log2FC":rna["log2FC"] if rna else "","RNA_padj":rna["padj"] if rna else "",
        "RNA_pvalue":rna["pvalue"] if rna else "",
        "RNA_link_status":"SOURCE_ANNOTATED_SYMBOL_ASSOCIATION_ONLY" if rna else "NO_SYMBOL_MATCH",
        "causal_peak_to_gene_claim":"NOT_ESTABLISHED"
    })
# Day7 mESC-derived EB is retained separately and is never joined to Day5 CPC assays.
bed7=parse_bed(FILES["bed7"]) if "bed7" in FILES else []
if "bed7" in FILES:
    AUDIT.append({"source":"GSE79699","context":"Day7_mESC_cardiac_EB","kind":"published_ISL1_BED","rows":len(bed7),"coordinate_convention":"BED_0_BASED_HALF_OPEN","cross_context_join":"PROHIBITED"})
if "xls7" in FILES:
    AUDIT.append({"source":"GSE79699_MACS_XLS","status":"HOLD_BINARY_EXCEL_NOT_PARSED","bytes":FILES["xls7"].stat().st_size})
with (OUT/"DAY5_CPC_PEAK_ATAC_RNA_RUN027.tsv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(OUTROWS[0].keys()),delimiter="\t"); w.writeheader(); w.writerows(OUTROWS)
with (OUT/"ATAC_PEAKS_GSE81815_RUN027.tsv").open("w",newline="") as f:
    w=csv.writer(f,delimiter="\t"); w.writerow(["chromosome","start_0based","end_exclusive","context","build"])
    for c,s,e in ATAC: w.writerow([c,s,e,"Day5_mouse_CPC","mm9"])
with (OUT/"RNA_DE_GSE126401_RUN027.tsv").open("w",newline="") as f:
    w=csv.writer(f,delimiter="\t"); w.writerow(["gene_symbol","log2FC","padj","pvalue"])
    for r in RNA.values(): w.writerow([r["gene"],r["log2FC"],r["padj"],r["pvalue"]])
summary={
 "RUN":"RUN027","branch":"n001-bridge-live","build":"mm9",
 "GSE126400_ISL1_ChIP_peaks":len(PEAKS),"GSE81815_Day5_CPC_ATAC_peaks":len(ATAC),
 "GSE126401_RNA_DE_unique_symbols":len(RNA),"GSE79699_Day7_BED_peaks":len(bed7),
 "GSE126400_coordinate_convention":chosen or "HOLD",
 "GSE126400_coordinate_models":models,"raw_reads_recomputed":False,
 "GSE126398_embryo_single_IP":"NOT_IMPORTED_EXPLORATORY_ONLY",
 "causal_peak_to_gene":"NOT_ESTABLISHED",
 "context_rule":"Day5 CPC joins only; Day7 EB and E8.25-E9.0 embryo remain separate",
 "ATAC_join":"VALIDATED_ONLY_IF_COORDINATE_MODEL_ACCEPTED; otherwise sensitivity counts are provisional",
 "RNA_join":"source-annotated SYMBOL association only; not enhancer-target proof"
}
(OUT/"COORDINATE_MODEL_AUDIT_RUN027.json").write_text(json.dumps(AUDIT,indent=2))
(OUT/"RUN027_STATUS.json").write_text(json.dumps(summary,indent=2))
(OUT/"RUN027_STATUS.txt").write_text("\n".join(f"{k}={v}" for k,v in summary.items())+"\n")
print(json.dumps(summary,indent=2))
