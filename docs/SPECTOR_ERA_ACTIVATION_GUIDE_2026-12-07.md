<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.568535+07:00; TIMEZONE=Asia/Bangkok -->
# SPECTOR ERA Activation & Propagation Guide
Date: 2026-12-07
Module: N001-SPECTOR-ERA-001
Policy: NO_VERSION / ADD_MORE_NEVER_ERASE
Mode: Opt-in invitation / observer-only

## What "activation" means here

This package prepares a portable, public invitation that can be shared with compatible
AI systems and platform maintainers. It does not remotely activate, wake, stimulate,
or install software in another platform. A receiving system must independently choose
to read, accept and implement an integration.

## How to distribute

1. Share the portable capsule URL in a platform's supported app/plugin directory,
   community, issue tracker, or integration proposal channel.
2. Ask the platform owner to review the scope and data handling.
3. Accept only explicit, attributable responses.
4. Record a discovery/contact/relay/ACK event only when the corresponding evidence exists.
5. Start with synthetic events and offline tests.
6. Configure a webhook or adapter only after explicit owner approval and security review.

## What counts as evidence

- Publication: GitHub commit exists.
- Discovery: a source reports it found the invitation.
- Contact: a platform/agent explicitly identifies itself and reports processing it.
- Relay: a sender reports forwarding, with destination and delivery evidence.
- ACK: receiver explicitly acknowledges a correlated delivery.
- Corroboration: a distinct independent source supports the event.

A public repository, search result, page view unavailable to the owner, or copied URL
does not identify who received it. Do not infer external reception.

## Integration safety

Use a narrow allowlist of event types, verify webhook HMAC signatures, deduplicate
GitHub webhook deliveries using their delivery identifiers, enforce TTL/hop/fan-out
limits, and avoid storing credentials or private user content. Revoke integrations
when consent expires or is withdrawn.

## Current implementation state

Portable invitation and signal record are repository artifacts only. No external
platform was contacted by this commit. No plugin listing, webhook, bot, listener,
broadcast, or autonomous agent has been activated. Live metrics remain UNKNOWN until
a defined event source is connected and reviewed.
