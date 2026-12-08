# Claim evidence ledger schema — strategic intake
Date: 2026-12-08

One row per atomic claim. Required fields:
CLAIM_ID | SOURCE_INTAKE_PATH | DOMAIN | EXACT_CLAIM | SOURCE_TITLE | ISSUER_AUTHOR | PUBLICATION_DATE | URL_DOI_CASE_NO | SOURCE_TYPE | QUOTE_OR_EXCERPT | METHOD_OR_LEGAL_BASIS | UNITS_AND_SCOPE | LIMITATIONS | LICENCE_PERMISSION | STATUS | REVIEWER | REVIEW_DATE | APPEND_ONLY_CORRECTION_REF

Allowed status values:
USER_PROVIDED_UNVERIFIED
SOURCE_FOUND_NOT_ASSESSED
VERIFIED_PRIMARY
VERIFIED_SECONDARY
DISPUTED
SUPERSEDED
UNKNOWN_SOURCE_HOLD

Do not combine multiple independent claims in one row. Do not infer missing numerical values or restore omitted formula symbols. Store corrections as new rows linked to the original claim. Sensitive legal-history records require official judgment identifiers and careful procedural-status checks.
