#!/usr/bin/env python3
"""Download public GEO supplements; audit BED coordinates and gene-level RNA links.
No cross-stage pooling, liftover, or causal inference.
"""
from __future__ import annotations
import codecs, csv, gzip, hashlib, json, tarfile, time
from pathlib import Path
from urllib.request import Request, urlopen
import xlrd

ROOT=Path("geo_refresh"); RAW=ROOT/"raw"; REPORTS=ROOT/"reports"
RAW.mkdir(parents=True,exist_ok=True); REPORTS.mkdir(parents=True,exist_ok=True)
UA="NEBULA-N001-cardiac-evidence-refresh/1.1 (public GEO data audit)"
SOURCES={
"GSE79699_RAW.tar":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79699/suppl/GSE79699_RAW.tar",
"GSE79699_family.soft.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79699/soft/GSE79699_family.soft.gz",
"GSE79700_RAW.tar":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79700/suppl/GSE79700_RAW.tar",
"GSE79700_family.soft.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79700/soft/GSE79700_family.soft.gz",
"GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
"GSE81815_family.soft.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/soft/GSE81815_family.soft.gz",
"GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
"GSE126401_family.soft.gz":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/soft/GSE126401_family.soft.gz"}

def fetch(name,url):
    p=RAW/name
    if p.exists() and p.stat().st_size: return p,"CACHED"
    req=Request(url,headers={"User-Agent":UA})
    err=None
    for n in range(3):
        try:
            with urlopen(req,timeout=90) as r,p.open("wb") as out:
                while True:
                    b=r.read(1024*1024)
                    if not b: break
                    out.write(b)
            if p.stat().st_size: return p,"DOWNLOADED"
            raise ValueError("empty file")
        except Exception as e:
            err=repr(e); p.unlink(missing_ok=True); time.sleep(n+1)
    return None,"FAILED: "+str(err)

def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def open_text(p):
    return gzip.open(p,"rt",encoding="utf-8",errors="replace") if p.suffix==".gz" else p.open("rt",encoding="utf-8",errors="replace")

def parse_soft(p):
    if not p or not p.exists(): return []
    blocks=[]; cur=None
    with open_text(p) as f:
        for line in f:
            line=line.rstrip("\r\n")
            if line.startswith("^SAMPLE"):
                if cur: blocks.append(cur)
                cur={"gsm":line.split("=",1)[-1].strip()}
            elif cur and line.startswith("!Sample_"):
                k,_,v=line.partition("=")
                key=k.replace("!Sample_","").strip()
                cur.setdefault(key,[]).append(v.strip().strip('"'))
        if cur: blocks.append(cur)
    out=[]
    for s in blocks:
        def val(k): return " | ".join(s.get(k,[]))
        out.append({"gsm":s["gsm"],"title":val("title"),"source_name":val("source_name_ch1"),
          "organism":val("organism_ch1"),"characteristics":val("characteristics_ch1"),
          "library_strategy":val("library_strategy"),"supplementary_file":val("supplementary_file_1") or val("supplementary_file"),
          "data_processing":val("data_processing"),"relations":val("relation")})
    return out

def audit_bed(p,stage,assay):
    r={"file":p.name,"stage":stage,"assay":assay,"valid_intervals":0,"invalid_or_header_lines":0,
       "unique_gene_symbols":0,"examples":[],"coordinate_semantics":"raw BED-like start/end preserved; do not normalize or lift over without producer coordinate documentation"}
    genes=set()
    with (gzip.open(p,"rt",encoding="utf-8",errors="replace") if p.suffix==".gz" else p.open("rt",encoding="utf-8",errors="replace")) as f:
        for line in f:
            if not line.strip() or line.startswith(("#","track","browser")): continue
            c=line.rstrip("\r\n").split("\t")
            try:
                start,end=int(c[1]),int(c[2])
                if start<0 or end<=start: raise ValueError()
            except Exception:
                r["invalid_or_header_lines"]+=1; continue
            r["valid_intervals"]+=1
            # GEO PeakAnalyzer BED: Symbol is column 8 (index 7); CPC ATAC annotated BED: gene symbol column 6 (index 5).
            gene=(c[7] if stage=="DAY7_EB" and len(c)>7 else (c[5] if stage=="DAY5_CPC" and len(c)>5 else ""))
            if gene and gene not in (".","NA","-"): genes.add(gene)
            if len(r["examples"])<3: r["examples"].append({"chrom":c[0],"start_raw":start,"end_raw":end,"columns":c[3:9]})
    r["unique_gene_symbols"]=len(genes); r["gene_symbols"]=sorted(genes)
    return r

def open_geo_xls(p):
    def geo_codec(name):
        if name.startswith("unknown_codepage_"):
            codepage=name.rsplit("_",1)[-1]
            return codecs.lookup("gbk" if codepage=="10008" else "cp1252")
        return None
    codecs.register(geo_codec)
    raw=gzip.open(p,"rb").read()
    # BIFF CODEPAGE record 10008 is not mapped by xlrd; normalize metadata
    # to Windows-936 (GBK) for decoding only. Original source file is untouched.
    raw=raw.replace(bytes.fromhex("42 00 02 00 18 27"), bytes.fromhex("42 00 02 00 a8 03"))
    return xlrd.open_workbook(file_contents=raw)

def audit_xls_gz(p):
    wb=open_geo_xls(p)
    sh=wb.sheet_by_index(0)
    headers=[str(sh.cell_value(0,c)) for c in range(sh.ncols)]
    preview=[]
    for row in range(1,min(sh.nrows,4)):
        preview.append([str(sh.cell_value(row,c)) for c in range(min(sh.ncols,8))])
    return {"file":p.name,"format":"BIFF .xls","sheet":sh.name,"rows_excluding_header":max(0,sh.nrows-1),
            "columns":headers,"preview":preview,"nrows":sh.nrows,"ncols":sh.ncols}

def read_xls_records(p):
    sh=open_geo_xls(p).sheet_by_index(0)
    headers=[str(sh.cell_value(0,c)).strip() for c in range(sh.ncols)]
    records=[]
    for ri in range(1,sh.nrows):
        row={headers[ci]:sh.cell_value(ri,ci) for ci in range(sh.ncols)}
        records.append(row)
    return headers,records

def read_tsv(p):
    with gzip.open(p,"rt",encoding="utf-8",errors="replace",newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))

def bed_gene_counts(p,stage,assay):
    out={}
    with gzip.open(p,"rt",encoding="utf-8",errors="replace") as f:
        for line in f:
            c=line.rstrip("\r\n").split("\t")
            if len(c)<6: continue
            try:
                a,b=int(c[1]),int(c[2])
                if a<0 or b<=a: continue
            except Exception: continue
            if stage=="DAY7_EB":
                if c[0].lower()=="chromosome": continue
                gene=c[7] if len(c)>7 else ""
            else:
                gene=c[5]
            if gene and gene not in (".","NA","-"): out[gene]=out.get(gene,0)+1
    return out


def write_peak_coordinates(files,specs):
    out=REPORTS/"peak_coordinates.tsv"
    cols=["stage","assay","series_accession","source_file","genome_build","chrom","start_raw","end_raw","coordinate_convention","gene_symbol","raw_extra_columns"]
    with out.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols,delimiter="\t"); w.writeheader()
        for name,stage,assay in specs:
            p=files.get(name)
            if not p: continue
            with gzip.open(p,"rt",encoding="utf-8",errors="replace") as src:
                for line in src:
                    c=line.rstrip("\r\n").split("\t")
                    if len(c)<6: continue
                    if stage=="DAY7_EB" and c[0].lower()=="chromosome": continue
                    try:
                        start,end=int(c[1]),int(c[2])
                        if start<0 or end<=start: continue
                    except Exception: continue
                    gene=c[7] if stage=="DAY7_EB" and len(c)>7 else (c[5] if stage=="DAY5_CPC" else "")
                    w.writerow({"stage":stage,"assay":assay,"series_accession":"GSE79699" if stage=="DAY7_EB" else "GSE81815",
                      "source_file":name,"genome_build":"mm9","chrom":c[0],"start_raw":start,"end_raw":end,
                      "coordinate_convention":"UNCONFIRMED_BEDLIKE_RAW","gene_symbol":gene,
                      "raw_extra_columns":"|".join(c[3:])})
    return out


def bed_interval_set(p,stage):
    out=set()
    if not p: return out
    with gzip.open(p,"rt",encoding="utf-8",errors="replace") as f:
        for line in f:
            cols=line.rstrip("\r\n").split("\t")
            if len(cols)<3 or (stage=="DAY7_EB" and cols[0].lower()=="chromosome"): continue
            try:
                start,end=int(cols[1]),int(cols[2])
                if start>=0 and end>start: out.add((cols[0],start,end))
            except Exception: pass
    return out

def write_macs_peak_coordinates(xls_records,files):
    specs=[
      ("GSE79699_RAW__GSM2101276_isl1-7d_peaks.xls.gz","DAY7_EB","ISL1_ChIP","GSE79699","GSE79699_RAW__GSM2101276_isl-7d_peaks.tss.bed.gz"),
      ("GSE79699_RAW__GSM2101277_jmjd3-7d_peaks.xls.gz","DAY7_EB","JMJD3_ChIP","GSE79699","GSE79699_RAW__GSM2101277_jmjd3-7d_peaks.tss.bed.gz")]
    out=REPORTS/"macs_peak_coordinates.tsv"
    reconciliation=REPORTS/"macs_bed_reconciliation.tsv"
    cols=["stage","assay","series_accession","source_file","genome_build","chrom","start_raw","end_raw","length","summit","tags","fold_enrichment","FDR_percent","coordinate_convention"]
    rec_cols=["stage","assay","chrom","macs_start_raw","macs_end_raw","bed_start_raw","bed_end_raw","transform","match_status"]
    comparisons=[]
    with out.open("w",encoding="utf-8",newline="") as f, reconciliation.open("w",encoding="utf-8",newline="") as rf:
        w=csv.DictWriter(f,fieldnames=cols,delimiter="\t"); w.writeheader()
        rw=csv.DictWriter(rf,fieldnames=rec_cols,delimiter="\t"); rw.writeheader()
        for xls_name,stage,assay,series,bed_name in specs:
            records=xls_records.get(xls_name,(None,[]))[1]
            xls_set=set()
            for row in records:
                try:
                    chrom=str(row.get("chr","")).strip()
                    start,end=int(row.get("start")),int(row.get("end"))
                    if chrom and start>=0 and end>start:
                        xls_set.add((chrom,start,end))
                        w.writerow({"stage":stage,"assay":assay,"series_accession":series,"source_file":xls_name,
                          "genome_build":"mm9","chrom":chrom,"start_raw":start,"end_raw":end,
                          "length":row.get("length"),"summit":row.get("summit"),"tags":row.get("tags"),
                          "fold_enrichment":row.get("fold_enrichment"),"FDR_percent":row.get("FDR(%)"),
                          "coordinate_convention":"MACS_XLS_RAW; observed BED conversion is start-1, end unchanged"})
                except Exception: continue
            bed_set=bed_interval_set(files.get(bed_name),stage)
            transformed={(chrom,start-1,end) for chrom,start,end in xls_set}
            for chrom,start,end in sorted(xls_set):
                bed_key=(chrom,start-1,end)
                matched=bed_key in bed_set
                rw.writerow({"stage":stage,"assay":assay,"chrom":chrom,"macs_start_raw":start,"macs_end_raw":end,
                  "bed_start_raw":bed_key[1] if matched else "","bed_end_raw":end if matched else "",
                  "transform":"BED_start=MACS_start-1; BED_end=MACS_end",
                  "match_status":"MATCH_AFTER_START_MINUS_1" if matched else "NO_BED_MATCH"})
            comparisons.append({"stage":stage,"assay":assay,"macs_xls_coordinate_rows":len(xls_set),
              "peak_analyzer_bed_coordinate_rows":len(bed_set),"exact_raw_interval_intersection":len(xls_set & bed_set),
              "exact_after_start_minus_1":len(transformed & bed_set),
              "xls_only_after_transform":len(transformed-bed_set),"bed_only_after_transform":len(bed_set-transformed),
              "observed_transform":"BED_start=MACS_start-1; BED_end=MACS_end"})
    return comparisons

def main():
    manifest=[]; files={}
    for name,url in SOURCES.items():
        p,status=fetch(name,url); e={"name":name,"url":url,"status":status}
        if p: e.update({"bytes":p.stat().st_size,"sha256":sha(p)}); files[name]=p
        manifest.append(e)
    samples={a:parse_soft(files.get(a+"_family.soft.gz")) for a in ("GSE79699","GSE79700","GSE81815","GSE126401")}
    extracted=[]
    for name,p in list(files.items()):
        if not name.endswith(".tar"): continue
        try:
            with tarfile.open(p,"r:*") as tf:
                for m in tf.getmembers():
                    extracted.append({"archive":name,"member":m.name,"size":m.size})
                    if m.isfile() and m.name.lower().endswith((".bed.gz",".xls.gz")):
                        dest=RAW/(Path(name).stem+"__"+Path(m.name).name)
                        with tf.extractfile(m) as src,dest.open("wb") as dst: dst.write(src.read())
                        files[dest.name]=dest
        except Exception as e: extracted.append({"archive":name,"error":repr(e)})
    bed_specs=[
      ("GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz","DAY5_CPC","ATAC"),
      ("GSE79699_RAW__GSM2101276_isl-7d_peaks.tss.bed.gz","DAY7_EB","ISL1_ChIP"),
      ("GSE79699_RAW__GSM2101277_jmjd3-7d_peaks.tss.bed.gz","DAY7_EB","JMJD3_ChIP")]
    bed_audits=[]; gene_counts={}
    for name,stage,assay in bed_specs:
        p=files.get(name)
        if p:
            bed_audits.append(audit_bed(p,stage,assay))
            gene_counts[(stage,assay)]=bed_gene_counts(p,stage,assay)
    write_peak_coordinates(files,bed_specs)
    xls_audits=[]
    xls_specs=["GSE79699_RAW__GSM2101276_isl1-7d_peaks.xls.gz","GSE79699_RAW__GSM2101277_jmjd3-7d_peaks.xls.gz","GSE79700_RAW__GSM2101279_gene_exp.diff.xls.gz"]
    xls_records={}
    for name in xls_specs:
        p=files.get(name)
        if p:
            info=audit_xls_gz(p); xls_audits.append(info)
            xls_records[name]=read_xls_records(p)
    day5_rna=files.get("GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz")
    day5_links=[]
    if day5_rna:
        records=read_tsv(day5_rna)
        by_symbol={r.get("SYMBOL",""):r for r in records if r.get("SYMBOL")}
        peaks=gene_counts.get(("DAY5_CPC","ATAC"),{})
        for gene,npeak in sorted(peaks.items()):
            r=by_symbol.get(gene)
            if r:
                day5_links.append({"stage":"DAY5_CPC","gene_symbol":gene,"atac_peak_count":npeak,
                  "Refseq":r.get("Refseq"),"baseMean":r.get("baseMean"),"log2FoldChange":r.get("log2FoldChange"),
                  "pvalue":r.get("pvalue"),"padj":r.get("padj"),
                  "CTRL_1_raw":r.get("CTRL_1_raw"),"CTRL_2_raw":r.get("CTRL_2_raw"),
                  "Isl1_KO_1_raw":r.get("Isl1_KO_1_raw"),"Isl1_KO_2_raw":r.get("Isl1_KO_2_raw"),
                  "CTRL_1_rpkm":r.get("CTRL_1_rpkm"),"CTRL_2_rpkm":r.get("CTRL_2_rpkm"),
                  "Isl1_KO_1_rpkm":r.get("Isl1_KO_1_rpkm"),"Isl1_KO_2_rpkm":r.get("Isl1_KO_2_rpkm")})
        with (REPORTS/"day5_cpc_atac_to_rna_gene_link.tsv").open("w",encoding="utf-8",newline="") as f:
            cols=list(day5_links[0]) if day5_links else ["stage","gene_symbol","atac_peak_count"]
            w=csv.DictWriter(f,fieldnames=cols,delimiter="\t"); w.writeheader(); w.writerows(day5_links)
    macs_bed_comparison=write_macs_peak_coordinates(xls_records,files)
    # Day-7 Cuffdiff output is a condition-level comparison, not replicate-level RNA counts.
    day7_xls=xls_records.get("GSE79700_RAW__GSM2101279_gene_exp.diff.xls.gz")
    day7_xls_headers=day7_xls[0] if day7_xls else []
    day7_xls_rows=day7_xls[1] if day7_xls else []
    day7_peak_counts={}
    for assay in ("ISL1_ChIP","JMJD3_ChIP"):
        day7_peak_counts[assay]=gene_counts.get(("DAY7_EB",assay),{})
    day7_rna_map={}
    if day7_xls_headers and day7_xls_rows:
        for row in day7_xls_rows:
            gene=""
            for key in ("gene","gene_name","gene_short_name","gene_id"):
                value=row.get(key)
                if value not in (None,"","-"):
                    gene=str(value).strip()
                    if gene: break
            if gene: day7_rna_map[gene]=row
    day7_links=[]
    for gene in sorted(set(day7_peak_counts["ISL1_ChIP"])|set(day7_peak_counts["JMJD3_ChIP"])):
        row=day7_rna_map.get(gene)
        if row:
            day7_links.append({"stage":"DAY7_EB","gene_symbol_or_id":gene,
              "isl1_peak_count":day7_peak_counts["ISL1_ChIP"].get(gene,0),
              "jmjd3_peak_count":day7_peak_counts["JMJD3_ChIP"].get(gene,0),
              "rna_gene_id":row.get("gene_id"),"rna_sample_1":row.get("sample_1"),
              "rna_sample_2":row.get("sample_2"),"rna_value_1":row.get("value_1"),
              "rna_value_2":row.get("value_2"),"log2_fold_change":row.get("log2(fold_change)"),
              "p_value":row.get("p_value"),"q_value":row.get("q_value"),"significant":row.get("significant")})
    with (REPORTS/"day7_eb_chip_to_rna_gene_link.tsv").open("w",encoding="utf-8",newline="") as f:
        cols=list(day7_links[0]) if day7_links else ["stage","gene_symbol_or_id","isl1_peak_count","jmjd3_peak_count"]
        w=csv.DictWriter(f,fieldnames=cols,delimiter="\t"); w.writeheader(); w.writerows(day7_links)
    report={
      "record_date":"2026-12-08","mode":"public_GEO_download_and_gene_link_audit",
      "strata":{
        "WANG_2016_DAY7_EB":{"chip":"GSE79699","rna":"GSE79700","umbrella":"GSE79701",
          "rna_samples":["GSM2101278 control shRNA","GSM2101279 Isl1 knockdown shRNA"],"genome_build":"mm9",
          "rna_processed_file":"GSM2101279_gene_exp.diff.xls.gz","rna_file_level":"Cuffdiff condition-level differential table; not per-replicate count matrix"},
        "DOBREVA_2019_DAY5_CPC":{"atac":"GSE81815","rna":"GSE126401","rna_samples":["GSM3597786","GSM3597787","GSM3597788","GSM3597789"],"genome_build":"mm9",
          "rna_file_level":"processed differential table includes two control and two Isl1-KO raw count/RPKM columns"}
      },
      "downloads":manifest,"samples_by_series":samples,"bed_coordinate_audits":bed_audits,
      "xls_audits":xls_audits,"macs_bed_coordinate_comparison":macs_bed_comparison,"archive_members":extracted,
      "gene_linkage":{"day5_cpc_atac_genes":len(gene_counts.get(("DAY5_CPC","ATAC"),{})),
        "day5_cpc_rna_genes":len({r.get("SYMBOL") for r in read_tsv(day5_rna) if r.get("SYMBOL")}) if day5_rna else 0,
        "day5_cpc_matched_genes":len(day5_links),"day5_cpc_link_rows":len(day5_links),"peak_coordinate_rows":sum(x["valid_intervals"] for x in bed_audits),
        "day7_eb_rna_xls_headers":day7_xls_headers,
        "day7_eb_rna_xls_rows":len(day7_xls_rows),"day7_eb_peak_rna_matched_gene_rows":len(day7_links),
        "day7_eb_sample_level_counts_available":False},
      "interpretation_limits":[
        "Day-7 EB and Day-5 CPC remain separate strata; no pooled model or cross-stage replicate merge.",
        "BED start/end values are retained as supplied; coordinate convention requires producer-level confirmation before interval arithmetic.",
        "All GEO records identify mm9 for these listed datasets; no liftover was performed.",
        "Day-5 CPC gene link is by annotated gene symbol, not physical same-cell matching; ATAC and RNA are separate assays/cohorts.",
        "Day-7 EB RNA supplement is a Cuffdiff differential-expression table; GSM2101278/1279 are control and shISL1 sample records, but this supplement does not provide replicate-level RNA counts.",
        "Peak-to-gene links are candidate associations, not causal proof."
      ]}
    (REPORTS/"cardiac_geo_refresh_audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    with (REPORTS/"geo_download_manifest.tsv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["name","url","status","bytes","sha256"],delimiter="\t",extrasaction="ignore"); w.writeheader(); w.writerows(manifest)
    print(json.dumps({"downloads":[{k:v for k,v in x.items() if k!="url"} for x in manifest],
      "bed_audits":[{k:v for k,v in x.items() if k!="gene_symbols"} for x in bed_audits],"macs_bed_coordinate_comparison":macs_bed_comparison,
      "xls_audits":[{k:v for k,v in x.items() if k!="preview"} for x in xls_audits],
      "sample_counts":{k:len(v) for k,v in samples.items()},"gene_linkage":report["gene_linkage"]},indent=2))
    if any(x["status"].startswith("FAILED") for x in manifest): raise SystemExit("GEO source download failed")

if __name__=="__main__": main()
