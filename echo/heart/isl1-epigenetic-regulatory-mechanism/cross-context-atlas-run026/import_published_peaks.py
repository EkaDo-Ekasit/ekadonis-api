#!/usr/bin/env python3
"""Download and schema-audit published ISL1 peak files; never label these as raw-read recalculations."""
from pathlib import Path
import csv, gzip, hashlib, io, json, re, sys, urllib.request

OUT=Path("results/isl1_run026"); RAW=OUT/"published_raw"; RAW.mkdir(parents=True,exist_ok=True)
SOURCES=[
 {"dataset":"GSE126400","context":"Day5_mouse_CPC","build":"mm9","url":"https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE126400&file=GSE126400_Day5_CPC_Isl1_peaks.txt.gz&format=file","format":"table"},
 {"dataset":"GSE79699","context":"Day7_mESC_cardiac_EB","build":"mm9","url":"https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE79699&file=GSM2101276_isl-7d_peaks.tss.bed.gz&format=file","format":"bed"},
 {"dataset":"GSE79699","context":"Day7_mESC_cardiac_EB","build":"mm9","url":"https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE79699&file=GSM2101276_isl1-7d_peaks.xls.gz&format=file","format":"macs_xls"},
]
def fetch(s):
 p=RAW/(s["dataset"]+"_"+s["format"]+(".gz"))
 req=urllib.request.Request(s["url"],headers={"User-Agent":"NEBULA-ISL1-research/1.0 contact: public-GEO"})
 with urllib.request.urlopen(req,timeout=180) as r: data=r.read()
 p.write_bytes(data)
 return p,hashlib.sha256(data).hexdigest()
def text_open(p):
 b=p.read_bytes()
 try: return gzip.decompress(b).decode("utf-8",errors="replace")
 except OSError: return b.decode("utf-8",errors="replace")
def norm_header(x): return re.sub(r"[^a-z0-9]","",x.lower())
def parse(s,p):
 txt=text_open(p); lines=[x for x in txt.splitlines() if x.strip() and not x.startswith("#")]
 if not lines: raise ValueError("empty source file "+str(p))
 if s["format"]=="bed":
  rows=[]
  for ln in lines:
   a=ln.split("\t")
   if len(a)>=3 and a[1].isdigit() and a[2].isdigit():
    st,en=int(a[1]),int(a[2]); rows.append((a[0],st,en,(st+en)//2,float(a[4]) if len(a)>4 and re.match(r"^-?\\d+(\\.\\d+)?$",a[4]) else None))
  return rows,{"schema":"BED_no_header","columns_observed":len(lines[0].split("\t"))}
 # Parse tabular files; detect header with chrom/start/end tokens.
 sample=lines[:30]; header_idx=None
 for i,ln in enumerate(sample):
  h=[norm_header(v) for v in ln.split("\t")]
  if any(v in ("chrom","chr","chromosome") for v in h) and any(v in ("start","chromstart") for v in h) and any(v in ("end","chromend") for v in h):
   header_idx=i; break
 if header_idx is None:
  # MACS XLS commonly begins with comment lines then a tabular header; do not guess a schema.
  raise ValueError("Could not identify chromosome/start/end header in "+str(p)+"; inspect raw file manually")
 reader=csv.DictReader(io.StringIO("\n".join(lines[header_idx:])),delimiter="\t")
 fields=reader.fieldnames or []; m={norm_header(k):k for k in fields}
 ck=next(m[k] for k in ("chrom","chr","chromosome") if k in m)
 sk=next(m[k] for k in ("start","chromstart") if k in m)
 ek=next(m[k] for k in ("end","chromend") if k in m)
 scorek=next((m[k] for k in ("score","pileup","foldenrichment","foldenrich","-log10pvalue","pvalue") if k in m),None)
 summk=next((m[k] for k in ("summit","peak") if k in m),None)
 rows=[]
 for r in reader:
  try:
   st,en=int(float(r[sk])),int(float(r[ek]))
   if en<=st: continue
   su=st+(int(float(r[summk])) if summk and str(r.get(summk,"")).strip() not in ("",".","-1") else (en-st)//2)
   sc=float(r[scorek]) if scorek and str(r.get(scorek,"")).strip() not in ("",".") else None
   rows.append((r[ck],st,en,su,sc))
  except (ValueError,TypeError,KeyError): continue
 return rows,{"schema":"tabular","header":fields,"chrom_column":ck,"start_column":sk,"end_column":ek,"score_column":scorek,"summit_column":summk}
allrows=[]; audit=[]
for s in SOURCES:
 p,sha=fetch(s); rows,meta=parse(s,p)
 for chrom,st,en,summit,score in rows:
  allrows.append([s["dataset"],s["context"],s["build"],s["format"],chrom,st,en,summit,score,"PUBLISHED_COORDINATE","NOT_RAW_READ_RECOMPUTED","NEAREST_GENE_NOT_ASSIGNED"])
 audit.append({"dataset":s["dataset"],"context":s["context"],"build":s["build"],"source_url":s["url"],"downloaded_file":str(p),"sha256":sha,"rows_parsed":len(rows),"schema":meta})
out=OUT/"PUBLISHED_PEAKS_NORMALIZED_RUN026.tsv"
with out.open("w",newline="") as f:
 w=csv.writer(f,delimiter="\t"); w.writerow(["dataset","cell_context","genome_build","source_format","chromosome","start_0based","end_exclusive","summit_0based","score","coordinate_origin","raw_read_status","gene_link_status"]); w.writerows(allrows)
(OUT/"SCHEMA_AUDIT_RUN026.json").write_text(json.dumps(audit,indent=2))
(OUT/"RUN026_STATUS.txt").write_text("PUBLISHED_FILES_DOWNLOADED_AND_SCHEMA_AUDITED\nRAW_READS_RECOMPUTED=NO\nGSE126398_PROCESSED_ARCHIVE_NOT_YET_NORMALIZED\nGENE_LINK=NOT_ASSIGNED\nCAUSALITY=NOT_ESTABLISHED\n")
print(json.dumps({"normalized_rows":len(allrows),"audits":audit},indent=2))
