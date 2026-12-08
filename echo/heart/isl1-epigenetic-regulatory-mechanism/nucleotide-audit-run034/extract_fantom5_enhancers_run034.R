args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 2) stop("usage: extract_fantom5_enhancers_run034.R input.RData output.tsv")
input_path <- args[[1]]
output_path <- args[[2]]
if (!file.exists(input_path)) stop("FANTOM5 mm9 enhancer RData is missing")
if (!requireNamespace("GenomicRanges", quietly = TRUE)) stop("Bioconductor GenomicRanges is required")

env <- new.env(parent = emptyenv())
loaded_names <- load(input_path, envir = env)
out <- list()
for (nm in loaded_names) {
  obj <- env[[nm]]
  if (inherits(obj, "GRangesList")) {
    obj <- unlist(obj, use.names = TRUE)
  }
  if (!inherits(obj, "GRanges")) next
  df <- as.data.frame(obj, stringsAsFactors = FALSE)
  required <- c("seqnames", "start", "end", "width", "strand")
  if (!all(required %in% names(df))) next
  keep <- intersect(c("seqnames", "start", "end", "width", "strand", "score", "name", "id"), names(df))
  x <- df[, keep, drop = FALSE]
  x$range_name <- names(obj)
  if (is.null(x$range_name)) x$range_name <- rep("", nrow(x))
  x$object_name <- nm
  out[[length(out) + 1L]] <- x
}
if (length(out) == 0L) stop("No GRanges/GRangesList enhancer-position object found in RData")
combined <- do.call(rbind, out)
combined$seqnames <- as.character(combined$seqnames)
write.table(combined, file = output_path, sep = "\t", quote = FALSE,
            row.names = FALSE, col.names = TRUE, na = "")
cat(sprintf("FANTOM5 enhancer GRanges objects: %d; intervals: %d\n",
            length(out), nrow(combined)))
