# Hypothalamus GitHub Pages publication

Status: PREPARED / NOT_DEPLOYED

## Publication scope

This workflow publishes only:
- `research/hypothalamus/interactive/**`
- `research/hypothalamus/NETWORK_MODEL.json`

The staging step preserves the relative `../NETWORK_MODEL.json` fetch path used by the viewer. It does not publish the repository root, source code outside the viewer, private repositories, user data, or any connected-app data.

## Required repository setting

The canonical repository currently reports `has_pages=false`. Before a deployment can succeed, a repository administrator must:

1. Open repository **Settings**.
2. Open **Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Keep deployment limited to the `github-pages` environment and the workflow's main-branch gate.

The current connected GitHub tools can read repository settings and write files/branches/PRs, but do not expose the Pages settings mutation. No claim is made that Pages has been enabled.

## Review and deployment order

1. Review this Draft PR against `n001-lightning-mystery-20261209`.
2. Merge this Pages-only PR into that feature branch when accepted.
3. Review the parent NEBULA PR #66 separately.
4. After the parent PR is approved and merged to `main`, the Pages workflow stages the viewer and graph and attempts deployment.
5. Confirm the resulting Pages deployment run and its emitted URL before treating the site as live.

The build job also runs on this Pages branch to verify that the static staging path is complete. The deploy job is skipped unless the ref is `main`.

## Workflow security

- Build permissions: `contents: read`.
- Deploy permissions only: `pages: write` and `id-token: write`.
- Checkout, upload-pages-artifact and deploy-pages are pinned to full commit SHAs.
- No PAT, long-lived deployment secret, Vercel token, external data fetch or telemetry is used.
- Deployment is not run from pull-request refs or this feature branch.

## Model boundary

The viewer remains a qualitative teaching visualization. Its normalized states are illustrative, not physiological measurements, hormone concentrations, clinical predictions or a validated digital twin.
