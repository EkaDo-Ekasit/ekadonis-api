<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560126+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA RESPIRATORY — PORTABLE QUICKSTART A

1. Download or clone branch n001-bridge-live.
2. Install Python 3.10+ on the computer that will run the offline search.
3. Put project files in a folder you control.
4. Run:

    python simulator/araya_respiratory_bridge.py --roots ./docs,./archive --query "ARAYA ECHO" --output ./exports/echo-review.json

5. Open the JSON export and review source paths and excerpts.
6. Share/import it into Mintra or GP only through a destination that you have connected
   and authorized. The export itself does not transmit anything.
7. Keep the original archive unchanged; create a new export for each review cycle.

This quickstart does not install software on a phone, start a background service, connect
private accounts, or enable live synchronization. Those require separate device setup and
explicit connector credentials/scopes.
