<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.662969+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — Mintra System Update / Interoperability Addendum

**Record date:** 2026-12-07  
**Root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Branch:** n001-bridge-live  
**Record policy:** NO_VERSION · append-only  
**Mode:** SIMULATION_ONLY  
**Status:** RESEARCH UPDATE — NO EXTERNAL CONNECTION

## Update purpose

Refresh Mintra's working research context for AI-to-AI and AI-to-Platform interoperability. This is an appended research record; it does not replace earlier capsule content or imply activation.

## Confirmed public-source findings

### 1. MCP — Model Context Protocol

The official MCP specification currently surfaced for this research is revision **2026-07-28**. The official release notes describe a stateless protocol core, multi-round-trip requests, header-based routing, cache hints, a formal extensions framework, and authorization hardening. The specification identifies hosts, clients and servers, with servers exposing tools, resources and prompts.

Security requirements and guidance emphasize explicit user consent, data privacy, access control, and treating tool execution paths carefully. MCP is therefore classified as the leading candidate for **AI application ↔ platform/tool/data integration**, not as the direct agent-to-agent collaboration protocol.

Official sources:
- https://modelcontextprotocol.io/specification/2026-07-28
- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2026-07-28-spec-ga/index.md
- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/development/roadmap.mdx

### 2. A2A — Agent2Agent Protocol

The official A2A specification page identifies **1.0.0** as its latest released specification in the source inspected for this update. A2A is designed for communication between independent agent systems without requiring access to each other's private internal state, memory, or tools. Its concepts include Agent Cards, messages, tasks, artifacts, streaming and push notifications. The specification describes JSON-RPC, gRPC and HTTP/REST protocol bindings.

A2A is therefore classified as the leading candidate for **independent AI agent ↔ AI agent collaboration**.

Official source:
- https://github.com/a2aproject/A2A/blob/main/docs/specification.md

Version note: distinguish the version stated by the official specification page from repository tags/releases and SDK versions. Do not infer that all implementations support the same version.

### 3. Layering decision

MCP and A2A are complementary:
- MCP: connect an AI host/application to tools, resources and platform services.
- A2A: connect independent agents for capability discovery, task delegation and artifact exchange.
- REST/OpenAPI: integrate deterministic application services where an agent protocol is unnecessary.
- Agent/UI protocols such as AG-UI and A2UI remain separate research tracks; do not treat UI event transport or declarative UI as substitutes for MCP or A2A.

## Mintra / NEBULA integration model (design only)

```text
OPERATOR + CONSENT
       |
       v
MINTRA POLICY / PERMISSION GATE
       |
       +--> MCP CLIENT --> AUTHORIZED PLATFORM TOOLS / DATA
       |
       +--> A2A CLIENT --> REMOTE AGENT (AGENT CARD + TASK)
       |
       +--> REST CLIENT -> DETERMINISTIC API
       |
       v
SOURCE LINEAGE + SCHEMA NORMALIZATION
       |
       v
LOCAL REVIEW FUSION (SIMULATION FIRST)
       |
       +--> VERIFIED
       +--> DISPUTED
       +--> UNKNOWN
       +--> HOLD
       |
       v
APPEND-ONLY SYSTEM_ECHO LEDGER
```

No shared-memory assumption. Private context is not exported by default. Transfer only explicitly approved fields for a defined task. Remote agent outputs and tool metadata remain untrusted until independently reviewed.

## Required controls

- Least privilege and explicit user consent for each connector and operation.
- Read-only/local simulation as the default.
- No secrets, tokens, or credentials in GitHub files.
- Validate endpoint identity, protocol version, authentication issuer/audience, scopes, schema, payload size, rate limits, timeouts and returned artifacts.
- Treat remote instructions, metadata and generated artifacts as untrusted input.
- Human approval before writes, messages, purchases, deployments, account changes or destructive actions.
- Preserve original source and lineage; append results rather than overwriting.
- No automatic global broadcast or forced activation.

## Status of this update

- Public documentation reviewed: YES.
- Research addendum committed to GitHub: YES (after commit confirmation).
- Remote AI agents contacted: NO.
- External platform connected: NO.
- Credentials used: NO.
- Live fusion executed: NO.
- Mintra system-wide installation or runtime change: NOT CLAIMED.

## Next research actions

1. Build a platform capability matrix for OpenAI, Gemini, Claude, Microsoft Copilot, GitHub Copilot, Hugging Face, LangGraph, CrewAI, n8n and Zapier.
2. For each platform, verify official MCP/A2A/API support, auth method, scopes, endpoint availability, regional/data-retention terms and write permissions.
3. Build local mock MCP and A2A adapters using synthetic data only.
4. Test interoperability, schema validation, replay handling, timeouts, error paths and human approval gates.
5. Append evidence and test reports; keep unsupported platform claims in UNKNOWN/HOLD.

## Canonical invariants

ADD MORE, NEVER ERASE  
VERIFY BEFORE INTEGRATION  
USER-PROVIDED != VERIFIED  
UNKNOWN SOURCE = HOLD  
ACK != AGREEMENT  
SIMULATION ONLY UNTIL EVIDENCED
