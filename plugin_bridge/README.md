# EKADONIS UNIVERSAL PLUGIN BRIDGE

Starter implementation for `ekadonis-api`.

## Design

- Plugin Registry: persistent provider metadata, declared scopes and action allowlists.
- Connector Adapter: explicit provider-specific adapter boundary.
- Permission Gate: disabled, missing credentials, missing adapter, failed health checks and unapproved actions fail closed.
- Event Bridge: append-only SQLite event ledger with SHA-256 hash chaining and database triggers blocking UPDATE/DELETE.
- OMNI-LOOP: IMPULSE → BUFFER → WISDOM → ACTION → LEARNING.
- Time Cell: events use `NS-TC-000001`; `SIM_ONLY` means this is a digital software record, not physical time control or a blockchain.

## Important integration boundary

ChatGPT plugins/apps available in the ChatGPT account are not automatically callable from this backend. This bridge does not scrape ChatGPT sessions, import OAuth grants, or treat a catalog listing as a live connection. Each provider needs its own adapter, credentials configured in the server environment, and a real health check. Until then its status remains `ADAPTER_MISSING`, `NEEDS_CREDENTIALS`, or `UNAVAILABLE`.

No provider credentials are stored in SQLite. `auth_env` stores only the environment-variable name.

## Run

Python 3.10+; standard library only.

```bash
export EKADONIS_BRIDGE_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export EKADONIS_BRIDGE_HOST=127.0.0.1
export EKADONIS_BRIDGE_PORT=8787
python -m plugin_bridge.server
```

Keep the bridge bound to localhost unless deployed behind HTTPS and a trusted reverse proxy. Never commit the token.

## API

- `GET /healthz`
- `GET /plugins`
- `GET /plugins?refresh=1` — run adapter health checks
- `GET /events?limit=100`
- `POST /plugins/register` — bearer token required
- `POST /omni/run` — bearer token required

Example registration:

```json
{
  "plugin_id": "my.provider",
  "provider": "my-provider",
  "display_name": "My Provider",
  "auth_env": "MY_PROVIDER_TOKEN",
  "scopes": ["records.read"],
  "allowed_actions": ["records.list"]
}
```

Registration alone does not connect a provider. Bind a provider-specific `ConnectorAdapter` in trusted application startup code. Do not accept adapter code from API requests.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Current status

This branch adds the bridge foundation only. It does not change the existing `index.js` or `package.json`; the repository currently contains Python source in a file named `index.js` while `package.json` starts it with Node. Resolve that pre-existing runtime mismatch in a separate reviewed change before deployment.


## GitHub Discussions adapter (read-only)

The optional `plugin_bridge.github_discussions` module uses GitHub GraphQL to enumerate repository discussion categories and cursor-paginated discussions. It is bound in the server but is not active until a token is configured and the plugin is explicitly registered. It exposes only:
- `categories.list`
- `discussions.list`
- `discussions.list_all`

No discussion creation, editing, deletion, reactions, or comments are exposed. Configure `EKADONIS_GITHUB_TOKEN` through deployment secrets; never commit the value. A successful token health check does not prove access to all repositories. Each repository must be queried individually and errors must remain HOLD rather than being interpreted as an empty result.

See `workspace/GITHUB_DISCUSSIONS.md` for the contract and permission requirements.
