#!/usr/bin/env Rscript
suppressPackageStartupMessages({
  library(DESeq2)
  library(tximport)
})

args <- commandArgs(trailingOnly=TRUE)
if (length(args) != 3) stop("Usage: deseq2_analysis.R <root> <counts.tsv> <tx2gene.tsv>")
root <- args[[1]]
counts_path <- args[[2]]
tx2gene_path <- args[[3]]
out <- file.path(root, "results")
dir.create(out, recursive=TRUE, showWarnings=FALSE)

# ATAC: feature counts over a single merged peak universe; samples remain independent.
counts <- read.delim(counts_path, check.names=FALSE, stringsAsFactors=FALSE)
meta <- read.delim(file.path(root, "metadata", "atac_samples.tsv"), stringsAsFactors=FALSE)
count_cols <- meta$sample_id
stopifnot(all(count_cols %in% names(counts)))
mat <- as.matrix(counts[, count_cols, drop=FALSE])
storage.mode(mat) <- "integer"
rownames(mat) <- counts$peak_id
meta$condition <- factor(meta$condition, levels=c("WT", "Isl1KO", "Brg1KO"))
rownames(meta) <- meta$sample_id
dds <- DESeqDataSetFromMatrix(round(mat), meta, design=~condition)
dds <- dds[rowSums(counts(dds)) >= 10, ]
dds <- DESeq(dds)
for (grp in c("Isl1KO", "Brg1KO")) {
  res <- results(dds, contrast=c("condition", grp, "WT"), alpha=0.05)
  tab <- as.data.frame(res)
  tab$peak_id <- rownames(tab)
  write.csv(tab, file.path(out, paste0("ATAC_", grp, "_vs_WT.csv")), row.names=FALSE)
}

# RNA: Salmon transcript quantification summarized to gene-level counts.
rna_meta <- read.delim(file.path(root, "metadata", "rna_samples.tsv"), stringsAsFactors=FALSE)
files <- file.path(root, "quant", rna_meta$sample_id, "quant.sf")
names(files) <- rna_meta$sample_id
stopifnot(all(file.exists(files)))
tx2gene <- read.delim(tx2gene_path, header=TRUE, stringsAsFactors=FALSE)
txi <- tximport(files, type="salmon", tx2gene=tx2gene, ignoreTxVersion=TRUE)
rna_meta$condition <- factor(rna_meta$condition, levels=c("WT", "Isl1KO"))
rownames(rna_meta) <- rna_meta$sample_id
dds_rna <- DESeqDataSetFromTximport(txi, colData=rna_meta, design=~condition)
dds_rna <- dds_rna[rowSums(counts(dds_rna)) >= 10, ]
dds_rna <- DESeq(dds_rna)
res_rna <- results(dds_rna, contrast=c("condition", "Isl1KO", "WT"), alpha=0.05)
rna_tab <- as.data.frame(res_rna)
rna_tab$gene_id <- rownames(rna_tab)
write.csv(rna_tab, file.path(out, "RNA_Isl1KO_vs_WT.csv"), row.names=FALSE)

writeLines(capture.output(sessionInfo()), file.path(out, "R_sessionInfo.txt"))
