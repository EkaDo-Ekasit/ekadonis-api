"""Read-only evidence record validator for ISL1 RUN019.
No web access, data downloads, biological inference, or repository writes.
"""
from dataclasses import dataclass

REQUIRED = (
    "in vitro",
    "JMJD3",
    "H3K27me3",
    "NKX2.5",
    "BAF60C",
    "not proven",
    "GSE126398",
)

@dataclass(frozen=True)
class Validation:
    passed: bool
    missing_terms: tuple[str, ...]

def validate_record(text: str) -> Validation:
    lower = text.lower()
    missing = tuple(term for term in REQUIRED if term.lower() not in lower)
    return Validation(not missing, missing)

def evidence_guardrails() -> tuple[str, ...]:
    return (
        "Do not generalize a selected nucleosome EMSA to all genomic loci.",
        "Do not infer causation from ChIP-seq and ATAC-seq overlap alone.",
        "Keep mouse, ESC-derived CPC, embryo, and human iPSC evidence distinct.",
        "Do not claim BAF60C is the obligatory physical bridge for Isl1-BRG1.",
        "Do not claim universal or permanent epigenetic memory.",
        "Do not infer clinical efficacy from developmental model studies.",
    )

if __name__ == "__main__":
    print("ISL1 RUN019 evidence validator loaded; pass reviewed text to validate_record().")
    print("Read-only helper; no external access or execution of biological workflows.")
