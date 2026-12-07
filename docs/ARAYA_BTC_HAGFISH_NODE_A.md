<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558244+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA BTC HAGFISH NODE — A001

**Project:** NEBULA N-001  
**Root:** 1co-TGPSC-Hold  
**Branch:** n001-bridge-live  
**Mode:** SIMULATION-FIRST  
**Status:** Code and schema committed; live Bitcoin connection not established.

## Purpose

Create a bounded intake node for publicly available Bitcoin network information.
The node can catalog block, transaction, UTXO, mempool, and market metadata and
forward append-only events into the ARAYA Continuous Echo architecture.

"Hagfish absorption" means data intake and knowledge integration only. It does
not mean Bitcoin, BTC supply, private keys, wallets, or asset ownership are
transferred to NEBULA.

## Supply boundary

Bitcoin's consensus rules specify a maximum supply of 21 million BTC. This is a
protocol ceiling, not a statement that all coins have been issued, are currently
spendable, are accessible to this project, or can be ingested as assets. The node
must observe whatever valid public network data is available; it must not assume
a 25-million-BTC supply or fabricate missing coins.

## Node groups

- BTC-BLOCK: block headers and block metadata
- BTC-TRANSACTION: public transaction metadata
- BTC-UTXO: output creation/spend-state observations
- BTC-MEMPOOL: pending transaction observations
- BTC-MARKET: separately sourced market observations
- BTC-ECHO: lineage-preserving event routing into ARAYA

## Intake path

AUTHORIZED_SOURCE
-> FETCH_OR_IMPORT_METADATA
-> NORMALIZE
-> DEDUPLICATE_BY_EVENT_ID
-> PRESERVE_TIMESTAMP_AND_SOURCE
-> VERIFY_OR_HOLD
-> APPEND_LEDGER
-> ARAYA_ECHO_HANDOFF

## Data integrity and governance

- Append-only event history; corrections are new events.
- Unknown or disputed sources remain labeled and are not promoted.
- Every event carries source ID and timezone-aware timestamp.
- Duplicate event IDs are rejected.
- Intake is bounded by a configured event limit.
- No private keys, seed phrases, signing, spending, custody, or transaction
  broadcasting are implemented.
- No ownership claim is made by observing public blockchain data.
- Live access requires a separately configured Bitcoin Core node or authorized
  public data provider. No endpoint or credentials are assumed here.
- Public blockchain data may be pseudonymous; do not attempt to identify wallet
  owners or correlate personal data.

## Run local tests

From repository root:

```bash
python -m unittest tests.test_araya_btc_hagfish -v
```

## Current status

- Simulator: implemented
- Event schema: implemented
- Unit tests: added, not yet executed in GitHub Actions
- Bitcoin Core connection: not configured
- Full historical chain ingestion: not performed
- BTC custody or transfer: not implemented
- Live payment / Visa / Mastercard integration: separate project

## Next authorized integration

Configure a read-only Bitcoin Core RPC endpoint or approved provider, then
implement a cursor-based importer with rate limits, checkpoints, reorg handling,
and source verification. Keep ingestion read-only and bounded. Do not enable
wallet RPC, signing, spending, or broadcasting in this module.
