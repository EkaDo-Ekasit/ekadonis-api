<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.663302+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — AI-to-AI / AI-to-Platform Interoperability Research

**Root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Branch:** n001-bridge-live  
**Record policy:** NO_VERSION · append-only · SIMULATION_ONLY  
**Research snapshot:** 2026-12-07  
**Status:** RESEARCH_BASELINE — NOT A LIVE CONNECTION

## 1. Purpose

Research public standards and integration patterns for connecting:
- AI applications to tools, APIs, data and platforms (vertical integration)
- independent AI agents to other agents (horizontal collaboration)
- agent activity to user interfaces and human approval workflows

This repository record is a design/research baseline. It does not claim that an external agent has been contacted, that a platform is connected, or that any remote action has run.

## 2. Initial findings

| Layer | Candidate | What it does | Initial disposition |
|---|---|---|---|
| AI ↔ tools/data/platforms | Model Context Protocol (MCP) | Standard client/server interface for tools, resources and prompts | PRIMARY candidate for platform connectors |
| AI agent ↔ AI agent | Agent2Agent (A2A) | Agent discovery, task handoff, status and artifact exchange | PRIMARY candidate for cross-vendor agent collaboration |
| AI ↔ application UI | AG-UI | Agent/user-interface event and interaction layer | INVESTIGATE as a UI transport |
| API ↔ any application | REST/OpenAPI + OAuth | Deterministic service integration and authorization | BASELINE / fallback |
| Multi-agent discovery/identity | AGNTCY / OASF | Agent ecosystem discovery and identity metadata | RESEARCH; verify current governance/spec before implementation |
| Agent-generated UI | A2UI | Declarative UI exchange for agent-driven applications | OPTIONAL; not a substitute for A2A or MCP |

### Key distinction

- MCP connects an AI host/client to a server that exposes tools, resources and prompts.
- A2A connects distinct agents so they can discover capabilities, delegate tasks and exchange results.
- REST/OpenAPI remains useful when the remote system is a deterministic service rather than an autonomous agent.
- These layers are complementary, not interchangeable. A practical architecture may use MCP for platform tools and A2A for remote agents.

## 3. Evidence-backed notes

### MCP
The official MCP specification describes a host/client/server architecture, JSON-RPC messages, tools/resources/prompts and transport-level authorization. The host is responsible for consent and security boundaries; an MCP server should receive only the context required for its task.

### A2A
Google's A2A announcement describes an open agent-to-agent protocol, complementary to MCP. The protocol uses Agent Cards for capability discovery and task-oriented communication; the official A2A documentation describes messages, tasks, artifacts, HTTP(S), JSON-RPC and authentication requirements.

### Security implications
Protocol compatibility does not equal permission to access data. Each connector must be explicitly configured and authorized. Keep secrets out of source control. Validate remote identity, endpoint, schema, authentication audience, scopes, payload size, and returned artifacts. Treat remote instructions and tool descriptions as untrusted input. Require human approval for writes, external messages, purchases, deployments, or destructive operations.

## 4. Proposed NEBULA architecture (design only)

```text
USER / OPERATOR
      |
      v
NEBULA POLICY GATE
      |
      +---- MCP CLIENTS ----> PLATFORM / DATA / TOOL SERVERS
      |
      +---- A2A CLIENT ------> REMOTE AI AGENTS
      |
      +---- REST / OPENAPI -> DETERMINISTIC SERVICES
      |
      v
NORMALIZATION + SOURCE LINEAGE
      |
      v
REVIEW FUSION (SIMULATION FIRST)
      |
      +--> VERIFIED
      +--> DISPUTED
      +--> UNKNOWN
      +--> HOLD
      |
      v
APPEND-ONLY ECHO LEDGER
```

No shared-memory assumption: each external agent remains an independent trust boundary. Only explicitly approved fields and task artifacts may cross boundaries.

## 5. Proposed integration sequence

1. Inventory target platforms and their official connector/API support.
2. Identify whether each target is a tool/data server (MCP), independent agent (A2A), or deterministic API (REST/OpenAPI).
3. Record endpoint ownership, protocol version, auth scheme, scopes, data classes, and retention policy.
4. Build a local mock adapter with synthetic data; no credentials and no network writes.
5. Validate schemas, lineage, replay protection, rate limits, timeouts, and failure handling.
6. Add read-only integration only after explicit authorization and security review.
7. Add write operations only behind per-action human approval and audit logging.
8. Run interoperability tests across providers; preserve failures and incompatibilities as evidence.
9. Append results to the ledger; do not overwrite source records.

## 6. Status vocabulary

- VERIFIED: independently checked against a primary source or reproducible test.
- DISPUTED: credible sources or test results conflict.
- UNKNOWN: insufficient evidence.
- HOLD: blocked pending provenance, permission, or safety review.
- SIMULATED: local test only; no external call or production effect.
- CONNECTED: only after an actual authorized connection has been established and evidenced.

## 7. Current execution boundary

- Research performed from public documentation.
- No remote agent endpoint contacted.
- No external platform credentials used.
- No network transmission from this repository.
- No automatic global broadcast.
- No installation or activation claimed.
- Existing branch `n001-bridge-live` is used; do not merge to `main`.

## 8. Primary references

1. MCP specification (2026-07-28): https://modelcontextprotocol.io/specification/2026-07-28
2. MCP architecture: https://modelcontextprotocol.io/specification/2026-07-28/architecture
3. MCP authorization: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
4. Google — Announcing A2A (2025-04-09): https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
5. A2A protocol — Core concepts: https://a2a-protocol.org/latest/topics/key-concepts/
6. A2A protocol — Agent Card: https://a2a-protocol.org/latest/specification/agent-card/
7. Google — Developer's Guide to AI Agent Protocols (2026-03-18): https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/
8. Google — A2A donated to Linux Foundation (2025-06-23): https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/

## 9. Next research questions

- Which AI platforms expose official MCP clients/servers or A2A endpoints?
- Which platforms support OAuth/OIDC, scoped tokens, and per-tool approval?
- What compatibility tests are needed across different model providers?
- How should an agent identity and trust registry be maintained?
- What are the limits on context transfer, private memory, artifact size, and data retention?
- Which standards are stable, and which are drafts or vendor-specific?

**Canonical rule:** ADD MORE, NEVER ERASE · VERIFY BEFORE INTEGRATION · UNKNOWN SOURCE = HOLD · ACK != AGREEMENT.
