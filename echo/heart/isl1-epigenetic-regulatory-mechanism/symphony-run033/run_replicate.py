#!/usr/bin/env python3
"""RUN033 per-replicate raw-read -> mm9 -> MACS14 pipeline."""
import csv, hashlib, json, os, pathlib, subprocess, sys, urllib.request, gzip, shutil, datetime
from urllib.parse import urlencode

SAMPLES = {
 "chip_rep1": ("SRR8558630", "chip", "single"),
 "chip_rep2": ("SRR8558631", "chip", "single"),
 "atac_rep1": ("SRR3583295", "atac", "paired"),
 "atac_rep2": ("SRR3583296", "atac", "paired"),
}
sample = os.environ["SAMPLE"]
run, assay, layout = SAMPLES[sample]
root = pathlib.Path("run033") / sample
raw = root / "fastq"; work = root / "work"; out = pathlib.Path("results") / sample
for p in (raw, work, out): p.mkdir(parents=True, exist_ok=True)
manifest = {"run_id":run,"sample":sample,"assay":assay,"layout":layout,
 "started_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "source":"ENA Portal filereport","status":"RUNNING","files":[]}
def run_cmd(cmd, **kw):
 print("+", " ".join(map(str,cmd)), flush=True)
 subprocess.run(list(map(str,cmd)), check=True, **kw)
def sha(path, algo="sha256"):
 h=hashlib.new(algo)
 with open(path,"rb") as f:
  for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
 return h.hexdigest()
# ENA reports authoritative URLs, per-file MD5 and byte count.
url="https://www.ebi.ac.uk/ena/portal/api/filereport?"+urlencode({
 "accession":run,"result":"read_run","fields":"run_accession,fastq_ftp,fastq_md5,fastq_bytes","format":"json"})
with urllib.request.urlopen(url,timeout=120) as r: rows=json.loads(r.read().decode())
if len(rows)!=1 or rows[0].get("run_accession")!=run: raise RuntimeError("ENA run metadata mismatch: "+repr(rows))
row=rows[0]
urls=row.get("fastq_ftp","").split(";"); md5s=row.get("fastq_md5","").split(";"); sizes=row.get("fastq_bytes","").split(";")
if not urls or len(urls)!=len(md5s) or len(urls)!=len(sizes): raise RuntimeError("ENA FASTQ URL/MD5/size cardinality mismatch")
if layout=="paired" and len(urls)!=2: raise RuntimeError("Expected exactly two paired FASTQ files")
if layout=="single" and len(urls)!=1: raise RuntimeError("Expected exactly one single-end FASTQ file")
fastqs=[]
for i,(u,m,s) in enumerate(zip(urls,md5s,sizes),1):
 name=pathlib.Path(u).name
 dest=raw/name
 https="https://"+u.replace("ftp://","").lstrip("/")
 run_cmd(["curl","--fail","--location","--retry","5","--retry-delay","5","--output",dest,https])
 got_size=dest.stat().st_size; got_md5=sha(dest,"md5")
 if got_size!=int(s) or got_md5.lower()!=m.lower():
  raise RuntimeError("FASTQ integrity failure for %s expected bytes=%s md5=%s got bytes=%s md5=%s"%(name,s,m,got_size,got_md5))
 manifest["files"].append({"url":https,"filename":name,"expected_bytes":int(s),"observed_bytes":got_size,"expected_md5":m,"observed_md5":got_md5,"verified":True})
 fastqs.append(dest)
manifest["ena_metadata_url"]=url
# Fetch UCSC mm9 FASTA and ENCODE mm9 blacklist; record immutable content checksums.
ref=work/"mm9.fa.gz"
if not ref.exists():
 run_cmd(["curl","--fail","--location","--retry","5","--output",ref,"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.fa.gz"])
manifest["reference"]={"url":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.fa.gz","sha256_gzip":sha(ref)}
fa=work/"mm9.fa"
if not fa.exists():
 run_cmd(["bash","-lc","gzip -dc %s > %s"%(ref,fa)])
idx=work/"mm9"
if not (work/"mm9.1.bt2").exists() and not (work/"mm9.1.bt2l").exists():
 run_cmd(["bowtie2-build",fa,idx])
manifest["bowtie2_index"]="built from recorded mm9 FASTA"
black=work/"mm9-blacklist.bed.gz"
if not black.exists():
 run_cmd(["curl","--fail","--location","--retry","5","--output",black,"https://storage.googleapis.com/encode-pipeline-genome-data/mm9/mm9-blacklist.bed.gz"])
manifest["blacklist"]={"url":"https://storage.googleapis.com/encode-pipeline-genome-data/mm9/mm9-blacklist.bed.gz","sha256_gzip":sha(black)}
blackbed=work/"mm9-blacklist.bed"
if not blackbed.exists(): run_cmd(["bash","-lc","gzip -dc %s > %s"%(black,blackbed)])
# Bowtie2 default settings as stated by Gao et al. BAM is coordinate-sorted.
sam=work/(sample+".sam"); bam0=work/(sample+".sorted.bam"); bam=out/(sample+".dedup.bam")
if layout=="single":
 cmd=["bowtie2","-x",idx,"-U",fastqs[0],"-S",sam,"-p","2"]
else:
 cmd=["bowtie2","-x",idx,"-1",fastqs[0],"-2",fastqs[1],"-S",sam,"-p","2"]
run_cmd(cmd,stdout=subprocess.DEVNULL)
if assay=="atac":
 filtered=work/(sample+".filtered.bam")
 run_cmd(["samtools","view","-b","-F","1804","-f","2","-o",filtered,sam])
 run_cmd(["samtools","sort","-@", "2","-o",bam0,filtered])
else:
 run_cmd(["samtools","view","-b","-o",work/(sample+".raw.bam"),sam])
 run_cmd(["samtools","sort","-@", "2","-o",bam0,work/(sample+".raw.bam")])
picard=work/"picard-1.136.jar"
if not picard.exists():
 run_cmd(["curl","--fail","--location","--retry","5","--output",picard,"https://repo1.maven.org/maven2/net/sf/picard/picard/1.136/picard-1.136.jar"])
manifest["picard_jar_sha256"]=sha(picard)
metrics=out/(sample+".picard_metrics.txt")
run_cmd(["java","-Xmx4g","-jar",picard,"MarkDuplicates","INPUT="+bam0,"OUTPUT="+bam,"METRICS_FILE="+metrics,"REMOVE_DUPLICATES=true","ASSUME_SORTED=true","VALIDATION_STRINGENCY=LENIENT"])
run_cmd(["samtools","index",bam])
manifest["alignment"]={"bowtie2_version":subprocess.check_output(["bowtie2","--version"],text=True).splitlines()[0],
 "samtools_version":subprocess.check_output(["samtools","--version"],text=True).splitlines()[0],
 "picard":"1.136","bam":str(bam),"bam_sha256":sha(bam),"bam_bytes":bam.stat().st_size}
# MACS14 parameters from the publication; do not add a control or tune cutoffs.
prefix=out/sample
if assay=="chip": params=["-p","1e-8","--nomodel","--shiftsize","80"]
else: params=["-p","1e-5","--nomodel","--shiftsize","100"]
run_cmd(["macs14","-t",bam,"-f","BAM","-n",prefix]+params)
peaks=pathlib.Path(str(prefix)+"_peaks.bed")
if not peaks.exists(): raise RuntimeError("MACS14 did not produce expected BED: "+str(peaks))
filteredpeaks=out/(sample+".blacklist_filtered.bed")
run_cmd(["bedtools","intersect","-a",peaks,"-b",blackbed,"-v"])
with open(filteredpeaks,"w") as f:
 subprocess.run(["bedtools","intersect","-a",peaks,"-b",blackbed,"-v"],stdout=f,check=True)
manifest["peak_calling"]={"caller":"MACS14","version":subprocess.check_output(["macs14","--version"],stderr=subprocess.STDOUT,text=True).strip(),
 "parameters":params,"input_control_argument":None,"blacklist_filtered_peak_count":sum(1 for x in open(filteredpeaks) if x.strip()),
 "raw_peak_bed":str(peaks),"filtered_peak_bed":str(filteredpeaks)}
manifest["tool_versions"]={"bedtools":subprocess.check_output(["bedtools","--version"],text=True).strip()}
manifest["finished_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
manifest["status"]="REPLICATE_COMPLETE"
(out/"REPLICATE_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
# Remove raw reads and large transient SAM/sorted intermediates after successful QC; retain BAM.
shutil.rmtree(raw)
for p in (sam,bam0,work/(sample+".raw.bam"),work/(sample+".filtered.bam")):
 if p.exists(): p.unlink()
