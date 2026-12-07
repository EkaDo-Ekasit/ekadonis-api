"""RUN021 static GEO pairing and temporal-identifiability audit.

This file validates the authored sample manifest only. It does not download
GEO data, call peaks, quantify reads, or reproduce published statistics.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Series:
    accession: str
    assay: str
    stage: str
    conditions: tuple
    replicates: tuple
    scope: str
    pairing: str

SERIES = (
    Series("GSE110436", "ATAC-seq", "E8.75 embryo", ("WT", "Isl1_KO", "Brg1_conditional_KO"),
           (3, 3, 3), "pharyngeal mesoderm + hearts; mm9", "cross-study"),
    Series("GSE126406", "RNA-seq", "E8.75 embryo", ("WT", "Isl1_KO"),
           (4, 4), "embryonic tissue", "cross-study"),
    Series("GSE126398", "ISL1 ChIP-seq", "E8.25-E9.0 embryo", ("IP", "Input"),
           (1, 1), "anterior embryo", "contextual occupancy"),
    Series("GSE126400", "ISL1 ChIP-seq", "Day5 ESC-derived CPC", ("IP", "Input"),
           (2, 1), "in-vitro CPC", "separate model"),
    Series("GSE81815", "ATAC-seq", "Day5 ESC-derived CPC", ("control_track",),
           (2,), "control-labelled processed track", "metadata hold"),
    Series("GSE126401", "RNA-seq", "Day5 ESC-derived CPC", ("Control", "Isl1_KD"),
           (2, 2), "in-vitro CPC", "separate sample set"),
)

def audit():
    assert len(SERIES) == 6
    embryo_atac = next(s for s in SERIES if s.accession == "GSE110436")
    embryo_rna = next(s for s in SERIES if s.accession == "GSE126406")
    assert embryo_atac.stage == embryo_rna.stage
    assert embryo_atac.pairing == embryo_rna.pairing == "cross-study"
    assert next(s for s in SERIES if s.accession == "GSE81815").pairing == "metadata hold"
    return {
        "series_count": len(SERIES),
        "E8_75_ATAC_RNA": "SAME_STAGE_DIFFERENT_SAMPLE_SETS",
        "CPC_ATAC_KD": "HOLD_METADATA_REVIEW",
        "temporal_precedence": "NOT_IDENTIFIABLE_FROM_CURRENT_CROSS_SECTIONAL_DATA",
        "raw_data_reanalysis": "NOT_PERFORMED",
        "audit": "PASS_STATIC_MANIFEST_ONLY",
    }

if __name__ == "__main__":
    print(audit())
