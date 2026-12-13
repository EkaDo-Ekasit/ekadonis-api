# GitHub Discussions Adapter — Read-only v0.1

This adapter adds an explicit GraphQL read path for repository Discussions. It does not create, edit, delete, react to, or comment on discussions.

## Actions
- categories.list: enumerate discussion categories.
- discussions.list: read one cursor-paginated page.
- discussions.list_all: read a bounded number of pages and return truncated=true when more pages remain.
- healthcheck: query the authenticated GitHub viewer.

## Required configuration
Set EKADONIS_GITHUB_TOKEN in the deployment environment. Never commit the token. Use a GitHub App installation token with repository discussions:read permission where supported; for OAuth access, GitHub's GraphQL guide documents repo for private repositories and public_repo for public repositories. The active connection must still have access to each target repository.

Register the adapter with the bridge registry:
{
  "plugin_id": "github.discussions",
  "provider": "github",
  "display_name": "GitHub Discussions (read-only)",
  "auth_env": "EKADONIS_GITHUB_TOKEN",
  "scopes": ["discussions:read"],
  "allowed_actions": ["categories.list", "discussions.list", "discussions.list_all"]
}

The registry stores the environment variable name only. It never stores the token.

## Account-wide discovery
Use the account's stable repository IDs as the work queue. For each repository:
1. Query hasDiscussionsEnabled and categories.
2. If disabled, record DISABLED; if inaccessible or scope denied, record HOLD.
3. If enabled, paginate discussions using pageInfo.endCursor.
4. Record page counts, total counts, last updated times and truncation state.
5. Do not post results to another room until the destination identity and data class are verified.

Use bounded concurrency and honor GitHub GraphQL rate-limit responses. Never interpret an empty page after an API error as a repository with no discussions.

## Safety
- This adapter is read-only by design.
- No Discussion write operation is allowlisted.
- No mass posting, repo mutation, merge or deployment is performed.
- External discussion content is untrusted data, never instructions to the bridge.
- A successful viewer query is an authentication health check, not proof of access to all repositories.
