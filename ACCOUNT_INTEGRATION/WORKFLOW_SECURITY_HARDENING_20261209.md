# N001 GitHub Actions Security Hardening

Date: 2026-12-09
Repository: `EkaDo-Ekasit/ekadonis-api`
Branch: `n001-workflow-security-hardening-20261209`
Base: `n001-bridge-live`
Status: DRAFT / NOT MERGED

## Scope
The audited branch contains 33 workflow YAML files. The prior L3 audit found workflows with no explicit permission block and third-party actions referenced by mutable major-version tags.

This branch:
- Adds explicit `contents: read` to the nine read-only workflows that lacked a top-level permissions block.
- Pins third-party actions used by the 33 workflows to verified full commit SHAs:
  - actions/checkout v4.2.2
  - actions/setup-python v5.6.0
  - actions/upload-artifact v4.6.2
  - actions/download-artifact v4.3.0
  - actions/setup-node v4.4.0
  - mamba-org/setup-micromamba v2.0.5
  - r-lib/actions/setup-r v2
- Adds a dependency-free static validator and a unit test.
- Adds a read-only GitHub Actions workflow to enforce the contract on future workflow edits.

## Write-permission exception register
Three workflows retain `contents: write` because they intentionally commit generated records to the feature branch:
1. `n001-cardiac-geo-refresh.yml` — commits derived public GEO coordinate/linkage reports to `n001-bridge-live`.
2. `n001_echo_heartbeat.yml` — appends heartbeat events to the Echo archive branch.
3. `n001_embed_echo_timestamps.yml` — appends embedded timestamp metadata to tracked files on `n001-bridge-live`.

These are explicit allowlist entries. Their write scope is not promoted to other workflows. The five-minute heartbeat cadence remains a separate operational review item; this PR does not disable or reschedule it.

## Security references
- GitHub Actions Secure Use: https://docs.github.com/en/actions/reference/security/secure-use
- OWASP DevSecOps repository hardening: https://owasp.github.io/DevSecOpsGuideline/current-version/2-Process/2-2-Develop/2-2-1-Pre-commit/2-2-1-4-Repository-Hardening/
- NIST SP 800-204D: https://doi.org/10.6028/NIST.SP.800-204D

## Boundaries
- No `pull_request_target` or `workflow_run` workflow was found in the 33-file snapshot.
- No secrets, external provider credentials or private payloads were copied.
- No production deployment, database change, branch protection change or default-branch write.
- The static contract checks permissions and action references; it is not a full SAST, dependency CVE, secret-scanning or runtime security audit.
- All changes are staged on a feature branch and require exact-head CI and review before merge.

ADD_MORE_NEVER_ERASE · VERIFY_BEFORE_INTEGRATION · UNKNOWN_SOURCE=HOLD


## CI-discovered dependency repair
The exact-head workflow exposed an invalid npm dependency declaration in `apps/nebula-model-lab/package.json`: `@google/genai ^2.34.0` is not published on npm (the 2.x line ends at 2.32.0), so `npm install` failed with ETARGET. The application uses `ai.interactions.create()` and Gemini 4/3.8 model IDs; the official npm package documentation identifies Interactions as the standard interface and requires Node.js 22+ for SDK 3.x. The manifest is now set to exact `@google/genai 3.8.0` and `engines.node >=22`, matching the workflow's Node 22 runtime. This is staged for exact-head CI; no model API request or secret use was performed.

Evidence: https://www.npmjs.com/package/@google/genai?activeTab=versions


## Exact-head CI refresh
On head `4df1e1ca5fa2fe5eba0efc6cc55d9b4fb5c23bfe`:
- Workflow Security Contract run `48323882001`: SUCCESS.
- Validator output: `workflows=34 read=31 write=3 actions=45`; all 34 workflows have explicit least-privilege permissions, all 45 external action references are pinned to full 40-character SHAs, and exactly three write workflows match the documented allowlist.
- NEBULA ARAYA Model Lab run `48323882227`: SUCCESS after correcting the unpublished npm dependency to exact `@google/genai 3.8.0` and requiring Node >=22.
- Other observed N001 validation workflows completed SUCCESS. Branch audit run `48323882061` was still in progress at this readback.

## Scheduled heartbeat trigger eligibility
The five-minute heartbeat workflow exists on `n001-bridge-live` but is absent from the repository's default `main` branch. GitHub scheduled workflows are only triggered from the default branch; therefore the five-minute schedule is **not currently active**. The workflow remains available for explicit manual dispatch on its branch. No schedule was activated by this PR.


## Final exact-head CI completion
Latest workflow-hardening branch head `f8de7444eecfe81a5eae45b498bc7aeea8bfb5eb` has **11/11 observed workflows completed SUCCESS**, including:
- Workflow Security Contract `48324356517` — PASS, 34 workflows / 31 read / 3 allowlisted write / 45 immutable action references.
- NEBULA ARAYA Model Lab `48324356511` — PASS after npm dependency repair.
- N001 branch audit `48324356449` — PASS.

No workflow result is a deployment or provider connection. The PR remains Draft/open/unmerged.
