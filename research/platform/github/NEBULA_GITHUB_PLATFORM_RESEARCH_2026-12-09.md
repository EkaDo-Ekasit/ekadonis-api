# GitHub platform research for NEBULA Discovery

Retrieved: 2026-12-09
Status: SOURCE_VERIFIED (official GitHub documentation)
Use: architecture decisions for the read-only discovery foundation

## Findings

1. **Least-privilege workflow permissions**
   GitHub Actions supports explicit per-workflow or per-job GITHUB_TOKEN
   permissions. When permissions are explicitly specified, unspecified
   permissions are set to none. The discovery workflow therefore declares
   only `contents: read`.
   Source: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

2. **Efficient API discovery**
   GitHub recommends avoiding unnecessary polling, preferring webhooks where
   appropriate, and using conditional requests when polling is necessary.
   The first implementation avoids API polling and uses a manual / PR
   repository checkout.
   Source: https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api

3. **Pagination is mandatory for account-wide enumeration**
   REST responses can be paginated. Consumers must follow pagination links
   rather than treating the first response page as the complete inventory.
   The current GitHub connector's repository inventory is only a snapshot of
   the pages returned to this session; it is not an account-wide continuous
   scanner.
   Source: https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api

4. **Rate-limit-aware clients**
   Authenticated REST requests have rate limits and secondary limits.
   Clients should respect retry-after and reset headers and back off rather
   than repeatedly retrying. No API crawler or polling loop is included in
   this release.
   Source: https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api

5. **Workflow security**
   GitHub's secure-use guidance emphasizes minimizing credentials and
   treating workflow execution and third-party actions as security-sensitive.
   This implementation has no external secrets and disables persisted
   checkout credentials.
   Source: https://docs.github.com/en/actions/reference/security/secure-use

6. **Artifact attestations**
   GitHub artifact attestations can establish provenance for build artifacts,
   but they do not prove an artifact is secure. This report is a short-lived
   diagnostic artifact, not a release binary; attestation is not enabled.
   Source: https://docs.github.com/en/actions/concepts/security/artifact-attestations

## Design consequence

The current implementation is intentionally repository-scoped and read-only.
Account-wide repository access requires an explicitly installed GitHub App or
fine-grained token with selected repository access. Third-party services need
separate provider-specific read-only adapters. Neither is silently inferred
from the connected ChatGPT app or from the presence of credentials in another
environment.

## Verification boundary

These sources verify GitHub platform capabilities and recommended practices.
They do not verify the user's GitHub account configuration, repository
coverage, service OAuth scopes, or successful execution of this workflow.
