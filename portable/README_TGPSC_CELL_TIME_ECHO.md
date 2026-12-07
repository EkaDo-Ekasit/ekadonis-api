<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.647596+07:00; TIMEZONE=Asia/Bangkok -->
# TGPSC CELL TIME ECHO

Portable, offline-first, mobile-first UTF-8 text capsule and local Echo receiver.

## Canonical contract

- VERSION=NO_VERSION (no product version number; Git commits remain immutable history)
- MODE=LOSSLESS_UTF8
- COMPRESS=GZIP
- ENCODE=BASE64URL
- CHECKSUM=SHA256
- COPY_MODE=1_COPY_IF_FITS
- OVERFLOW=SAFE_CHUNKS
- REBUILD=EXACT_TEXT
- TIME_CELL=EVENT_DRIVEN
- ECHO=INTERNAL
- TRIGGER=COMPLETE_VALID_INPUT
- TIMEZONE=Asia/Bangkok
- TIME_EVENT=APPEND_ONLY
- MISSING_CHUNK=HOLD
- DUPLICATE_CHUNK=HOLD
- CORRUPTED_DATA=HOLD
- SOURCE_PRESERVE=TRUE
- ADD_MORE_NEVER_ERASE=TRUE
- AUTO_TRUNCATE=FALSE
- AUTO_REWRITE=FALSE
- AUTO_APPROVAL=FALSE
- EXTERNAL_EXECUTION=FALSE
- SIMULATION_NOT_REAL_OPERATION=TRUE

## Use on Android

1. Open `tgpsc-cell-time-echo.html` in a modern browser.
2. Paste source text. A local Echo event is appended after input settles.
3. Choose **สร้างชุดพกพา**. Copy one capsule if it fits, otherwise copy all
   chunk lines together. Save as TXT if preferred.
4. On another device, open the same HTML file and paste all capsule lines into
   the receiver field. Choose **ตรวจสอบ + ประกอบข้อความเดิม**.
5. Accept only a VERIFIED result. Missing, duplicate, mixed, malformed or
   checksum-invalid chunks are HOLD.

## Runtime boundaries

- The HTML runs only while opened in a browser tab. It is not a background
  service, always-on agent, or cross-app receiver.
- Echo events are held in tab memory until exported. No silent local/cloud
  persistence and no network transmission are performed.
- Web Crypto and browser GZIP streams are required. If unavailable, the app
  fails closed and does not claim a successful encode/decode.
- This tool transports text. It does not execute imported content, authorize
  external writes, or connect NotebookLM, AI Studio, GitHub, Bluetooth, Wi-Fi,
  ESP32, or other devices by itself.
- Preserve original source separately. The capsule is an additional transport
  representation, not a replacement for the source.

## Protocol

Each line is:

`TGPSC1|<capsule_id>|<index>/<total>|<sha256_of_original_utf8>|<base64url_gzip_chunk>`

All chunks must share capsule ID, total and digest. Reassemble in index order,
decode Base64URL, GZIP-decompress, then verify SHA-256 over reconstructed
original UTF-8 bytes before releasing text.

## Tests

Run:

`python -m unittest tests/test_tgpsc_cell_time_echo.py -v`

Canonical spec: `schemas/tgpsc-cell-time-echo.schema.json`.
Python reference codec: `tools/tgpsc_cell_time_echo.py`.
