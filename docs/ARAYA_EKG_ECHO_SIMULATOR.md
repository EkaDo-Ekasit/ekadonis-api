<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559490+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA EKG Echo Simulator

Run from the repository root:

```bash
python simulator/araya_ekg_echo_simulator.py
python simulator/araya_ekg_echo_simulator.py --nodes N1,N2,N3 --rooms GITHUB-ECHO,NOTEBOOKLM-STUDIO,AI-STUDIO --cycles 3 --output /tmp/araya-ekg-demo.jsonl
python -m unittest tests.test_araya_ekg_echo_simulator -v
```

The default run simulates two nodes across two rooms for two P-Q-R-S-T cycles.
Every node-room pair has its own cycle IDs and monotonically increasing sequence.
Output is synthetic JSONL telemetry. No network request, external account, device,
biological signal, or command execution occurs. Every event sets
`execution_authorized=false`.

To add a real node or room, do not simply add its name to a demo command. First
register its identity, configure a dedicated adapter, establish destination-specific
permission and authentication, and test end-to-end delivery. Unknown identities remain
HOLD. GitHub remains the versioned archive, not an always-on broker.
