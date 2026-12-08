# NEBULA-BTC-HAGFISH-001

**User concept:** “BTC is My E”
**Project:** NEBULA N-001 / ARAYA AUTO ECHO
**Root:** 1co-TGPSC-Hold
**Status:** REFERENCE_ONLY / SIMULATION_ONLY
**Version:** NO_VERSION
**Change policy:** ADD_MORE_NEVER_ERASE

## 1. Interpretation and separation

The user-defined concept is treated as a data/system polarity: authorized public BTC/Bitcoin information may feed a NEBULA event-and-Echo cycle. “E” is retained as the user's project concept, not silently redefined as energy, money, ownership, or a physical quantity.

Keep these domains distinct:

1. **Bitcoin network:** peer-to-peer nodes, consensus-validated blocks, transactions, chain state and public network metadata.
2. **BTC asset:** the native asset represented in Bitcoin transaction outputs and UTXOs.
3. **BTC market:** exchange-specific prices, trades, order books and volume, each with venue, pair, quote currency and observation time.
4. **Lightning:** a separate payment-channel overlay anchored to Bitcoin; public topology metadata is distinct from private channel state and payment activity.
5. **NEBULA E / Echo:** internal normalized events and conceptual cross-links. It is not a Bitcoin node, wallet, exchange, Lightning node, or autonomous financial agent.

Data ingestion is not asset custody, ownership verification, transfer, settlement, or execution.

## 2. Data domains

- Chain: network identifier, height, block hash, parent hash, block time, chainwork, reorg observations.
- Transactions: txid, input/output counts, fee and confirmation state where publicly observable; do not infer real-world identity.
- UTXO: outpoint, value in satoshis, script type and spent/unspent observation; no wallet ownership inference.
- Mempool: transaction identifiers, fee-rate bands, size and observed time; mempool views differ by node and time.
- Node/network: software/version where public, peer counts and network observations; no scanning private endpoints.
- Mining/security: difficulty, estimated hash rate and block interval, each with method and time window.
- Lightning: public node/channel announcements and graph metadata only; no private invoices, balances, channel secrets or payments.
- Market: venue-specific spot ticker, 24h statistics, trades and order-book observations. Derivatives data remains a separately labelled market domain.
- Governance: source, permission, integrity, freshness, scope and hold status.

## 3. Event envelope

Each captured item should preserve:
- event_id; source_id; source_uri; source_type
- network (mainnet/testnet/signet/regtest or UNKNOWN)
- domain and entity_type
- observed_at_utc; received_at_utc; provider_timestamp when supplied
- payload_digest only when computed by an actual implementation
- evidence_state; freshness_state; limitations
- parent_event_ids and supersedes_event_ids when applicable

Use an idempotency key derived by the implementation from source + network + domain + entity + provider event identity. Never invent a hash or timestamp. Keep raw source payloads separate from normalized interpretations.

## 4. Evidence and quality gates

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

- SOURCE: identify the source, authority, public/private scope and documented interface.
- PERMISSION: public read-only by default; private-account or external writes require separate scoped approval.
- KNOWLEDGE: normalize units and entity types without collapsing network, asset and market.
- EXCHANGE: cross-link only typed, traceable observations; preserve disagreement.
- INTEGRITY: validate schema, timestamps, network identity, duplicates, source freshness and chain consistency.
- HOLD: unknown source, unknown network, stale/conflicting data, missing units or unsupported inference.

Evidence labels: SOURCE_VERIFIED, EXCHANGE_OBSERVED, GITHUB_OBSERVED, USER_REPORTED, SYNTHETIC, NOT_QUERIED, NOT_FOUND_IN_SCOPE, HOLD.

## 5. Six-room routing

Routing is metadata, not proof of biological or operational coupling.

- M01 SPACE_STATION_SURVIVAL: resilience, node availability, offline/online continuity and storage-recovery research.
- M02 STARLIGHT_ONE: public market/price observation and visual display; no trade signal.
- M03 NEBULA_BRAIN: normalization, entity resolution, typed graph links and anomaly triage.
- M04 ERA_LOST_ARCHIVE: append-only event lineage, snapshots, source history and HOLD records.
- M05 SCIENCE_LAB: protocol research, reproducible calculations, synthetic fixtures and validators.
- M06 COSMIC_EXPLORATION: public P2P and Lightning topology research.

Human Cell Time Organ Atlas cross-links are constrained to data provenance and timing metadata. BTC must not be represented as ATP, cellular energy, a metabolite, a biological signal, an organelle, or a causal biological factor. Any metaphor remains explicitly an analogy, not equivalence.

## 6. Safety and non-goals

- No private keys, seed phrases, wallet backups, signing keys, API secrets or credentials in GitHub, Slack, email, or this module.
- No wallet connection, balance lookup for a personal account, address-to-person attribution or identity enrichment.
- No PSBT creation, transaction construction/signing/broadcast, Lightning invoice/payment, custody, transfer or settlement.
- No trading, orders, derivatives positions, leverage, lending, borrowing, staking, mining control or financial recommendations.
- No private RPC endpoints, authenticated scraping, port scanning or network probing.
- No autonomous synchronization or room-wide execution. Any future connector must be separately permissioned, read-only by default, rate-limited, source-attributed and revocable.
- SIMULATION_ONLY until a separate, reviewed deployment and permission record exists.

## 7. Current evidence snapshot

- Public technical references reviewed: Bitcoin Developer Guide P2P network and transactions; Bitcoin Core RPC reference; Lightning Network overview; Binance developer documentation.
- Binance public market-data connector returned a BTCUSDT 24-hour observation at 2026-12-09 03:52:51 Asia/Bangkok. The snapshot is venue-specific, not a global BTC price.
- Live Bitcoin Core node, chain height, block/UTXO/mempool data, public Lightning graph and other exchange venues were NOT_QUERIED.
- GitHub default-branch search did not locate a pre-existing BTC-HAGFISH module. Slack public search did not locate substantive BTC/HAGFISH/ARAYA integration discussion. Private Slack channels and DMs were not searched.
- This PR adds documentation, routing metadata, a validator and synthetic tests only. It does not alter runtime services or activate connectors.
