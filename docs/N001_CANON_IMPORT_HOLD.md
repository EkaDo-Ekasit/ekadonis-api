<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.565195+07:00; TIMEZONE=Asia/Bangkok -->
# N001 Canon Import Register — SOURCE HOLD

**Purpose:** prevent an invented master record from being mistaken for the user's exact canonical text.

## Exact payload requested historically

Prior project notes refer to:
- `N001-MASTER-UNIFIED-307` / CYCLE-307
- `N001-UNIFIED-MERGED-313` / N001-CYCLE-313
- `n001_canon_gen17.txt`
- `n001_canon_gen20.txt`
- portable specification `1928/1928`, UTF-8, LF, no final newline, maximum 80 columns, GSM7-compatible content
- audit receipt names `execution_receipt_307.json` and `execution_receipt_313.json`

## Import finding

The exact full text payload for the latest 1928-character canonical record was not available among the retrieved repository files or accessible source excerpts during this pass. Therefore:

- No replacement `n001_canon_gen20.txt` is created or fabricated.
- No 1928/1928 compliance is claimed.
- No source hash or canonical hash is claimed.
- No receipt is generated.
- Existing user-supplied record IDs and lineage references are preserved as references only.
- This register remains `SOURCE HOLD` until the exact source payload is supplied or recovered.

## Required import procedure

1. Obtain the exact original canonical text, not a paraphrase.
2. Preserve the received bytes as an immutable source copy under a new dated filename.
3. Record who supplied it, where it came from, date, encoding, and permission.
4. Run a validator against the stated length, line-ending, column, and character constraints.
5. Compute SHA-256 over the exact bytes and record the algorithm and byte count.
6. Create a new versioned canonical file only after validation; do not overwrite earlier versions.
7. Keep discrepancies and missing fields visible; never pad or silently alter the text to reach a target length.

## Status

`UNKNOWN SOURCE = HOLD`  
`USER-PROVIDED != VERIFIED`  
`ADD MORE, NEVER ERASE`
