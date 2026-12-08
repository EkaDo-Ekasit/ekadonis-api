# Runtime mismatch — non-destructive migration plan

RECORD_DATE=2026-12-08
REPO=EkaDo-Ekasit/ekadonis-api
BRANCH=n001-bridge-live
MODE=READ_ONLY_INSPECTION_AND_PLANNING
POLICY=ADD_MORE_NEVER_ERASE

## Verified observations

- package.json declares "main": "index.js" and "start": "node index.js".
- The fetched index.js begins with Python imports (sqlite3, json, requests), Python type annotations and Python class syntax.
- Therefore the declared Node start command is incompatible with the current contents of index.js. This is a static source-level mismatch; no claim is made that a live production service was started or failed.
- Existing index.js is preserved unchanged. No runtime migration has been applied.

## Safe remediation sequence

1. Freeze the observed baseline: record package.json and index.js blob SHAs before any edit.
2. Inventory the complete index.js and every caller/importer, package lock, tests, deployment config, database schema and expected API contract.
3. Determine intended runtime from repository history, dependency manifests, deployment settings and owner decision. Do not infer Python solely because the file currently contains Python.
4. If Node is intended: create a new, separately named Node entrypoint (for example src/server.mjs) and migrate behavior incrementally behind tests. Do not overwrite index.js. Keep Python source only if it is genuinely required and move it only through an explicit reviewed migration.
5. If Python is intended: create a separate Python service entrypoint and pinned requirements/pyproject metadata; change start scripts only after confirming deployment target and API contract. Keep the current Node metadata as historical evidence until a reviewed transition is approved.
6. Add contract tests for routes, request/response schemas, database initialization, transaction boundaries, error handling, secrets, authentication and network side effects.
7. Run static checks and unit tests in an isolated CI job. Do not connect production credentials, call external APIs, mutate user data or deploy.
8. Review diff and obtain explicit owner approval before changing start scripts or deployment configuration.
9. Deploy only through a separate staging approval path; production release remains out of scope.

## Decision gate

RUNTIME_TARGET=UNDECIDED
OWNER_APPROVAL=REQUIRED
PRODUCTION_DEPLOYMENT=NOT_AUTHORIZED
SOURCE_OVERWRITE=PROHIBITED
MAIN_BRANCH_WRITE=PROHIBITED

## Acceptance criteria

- Exactly one declared runtime matches the selected entrypoint.
- Dependency and lock files are reproducible.
- Tests cover the documented API contract.
- No secrets are committed; external calls are mocked or explicitly gated.
- Original index.js and its blob lineage remain recoverable.
- CI reports static/test results separately from deployment and hardware activity.

## Time-cell fields

observed_at_date=2026-12-08
retrieved_at_exact=UNKNOWN
decision_at=NOT_RECORDED
committed_at=GITHUB_COMMIT_METADATA
Do not replace unknown exact times with guessed values.
