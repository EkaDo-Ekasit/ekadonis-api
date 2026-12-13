# Runtime Contract Repair — ekadonis-api

Date: 2026-12-09
Mode: RESEARCH_ONLY / additive repair branch
Branch: `n001-runtime-contract-repair-20261209`
Base: `main`
Status: DRAFT / NOT MERGED / NOT DEPLOYED

## Verified lineage
- Historical commit `9e303db80eb525f537c1c898666a1c53cf084183` created the original Node/Express `index.js` on 2025-06-18.
- Historical `package.json` declared `node index.js` and Express.
- Commit `32afd12e86abd2885793f0051ce876e47b827525` replaced `index.js` with Python `ChainOSBlock` source on 2025-06-25, leaving the Node package contract unchanged.
- The mismatch is therefore a source/runtime regression, not an unknown runtime choice.

## Additive repair
1. Restore the Node/Express API entrypoint using the verified historical implementation.
2. Add `GET /health` as a local health receipt; preserve the original `GET /hello` response.
3. Export the Express app and only listen when executed as the main module, allowing isolated local tests.
4. Preserve the complete 2025 Python ChainOSBlock source byte-for-byte at `legacy/chainos_block_legacy_20250625.py`. The legacy file is archived only; it is not imported or executed by the Node service.
5. Add Node >=18 engine declaration, `npm test`, two local HTTP contract tests, and a read-only CI workflow with checkout pinned to a full commit SHA.

## Safety boundary
- The legacy Python script contains SQLite writes, simulated transactions, and external HTTP calls in its main routine. It is deliberately not run by the new Node API or by these tests.
- No credentials, secrets, database records, provider tokens, or private mailbox content are copied.
- No GitHub Actions write permission, deployment, Vercel release, database mutation, external API call, or production execution is included.
- The historical Python source remains preserved; future porting into a separately named Python package requires its own dependency, side-effect and test review.

## Validation
- Local CI tests are defined but have not yet run in this chat. The GitHub Actions result on this exact PR head is the required validation gate.
- This PR repairs the Node entrypoint contract; it does not claim the legacy Python subsystem is production-ready.

## Provenance
- Original Node source commit: `9e303db80eb525f537c1c898666a1c53cf084183`.
- Python replacement commit: `32afd12e86abd2885793f0051ce876e47b827525`.
- Original Node source blob SHA: `faef71fa71026f15def30143d7546afd814fdd5b`.
- Python source preserved from current main blob SHA: `9235ef78799f61d6311d1a885d6e33c0dd7340c5`.

ADD_MORE_NEVER_ERASE · VERIFY_BEFORE_INTEGRATION · UNKNOWN_SOURCE=HOLD · NO_DEFAULT_BRANCH_WRITE
