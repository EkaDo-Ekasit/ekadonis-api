# HIPPOCAMPUS — Connector Protocol Research

Date: 2026-12-09
Status: OFFICIAL DOCUMENTATION REVIEW / DESIGN INPUT ONLY

## Findings from provider documentation

### Signed webhook verification is mandatory
- GitHub documents validating webhook deliveries with a per-webhook secret and the
  `X-Hub-Signature-256` HMAC-SHA256 header. Secrets must remain outside source code.
- Slack signs requests with an app-specific signing secret; receivers should validate
  the request signature before processing events.
- Vercel webhooks provide a signature header and secret for validating deliveries.
- Supabase Database Webhooks can emit INSERT, UPDATE and DELETE events. Supabase
  documentation warns that secrets placed directly in trigger SQL can appear in
  dumps or request queues; use secure secret storage and least privilege.

### Mail and calendar notifications need lifecycle management
- Gmail push notifications use Cloud Pub/Sub. A mailbox watch expires and must be
  renewed at least every seven days; Google recommends daily renewal. Notifications
  can be delayed or dropped, so reconcile with mailbox history rather than trusting
  webhook delivery as a complete event log.
- Google Calendar uses per-resource HTTPS notification channels. Channels expire,
  must be replaced, and notifications are not guaranteed to be delivered; reconcile
  with the Calendar API sync mechanism.
- Microsoft Graph supports change-notification subscriptions for Outlook messages,
  events and contacts. Creating and managing subscriptions requires read permission
  to the corresponding resource; subscription lifecycle and notification validation
  must be handled explicitly.

## Required adapter design
1. Verify origin/signature before parsing or persisting payloads.
2. Treat notifications as wake-up signals, not authoritative full records.
3. Fetch the minimum changed fields through a separately authorized read scope.
4. Enforce source-specific allowlists, privacy class, retention and project scope.
5. Make ingestion idempotent using provider event IDs and source record IDs.
6. Store delivery IDs, cursor/history IDs, expiry and last successful reconciliation.
7. Support retries, deduplication, dead-letter/hold queues and periodic reconciliation.
8. Keep secrets in provider-managed secret storage; never commit them to Git.
9. Log metadata and decision outcomes, not private payload bodies or credentials.
10. Require human approval before consolidation or cross-provider publication.

## Not implemented by this research
No webhook endpoints, OAuth scopes, Pub/Sub topics, Graph subscriptions, Calendar
channels, Slack event subscriptions, Vercel webhooks, Supabase triggers, scheduled
jobs or provider credentials were created. These are documented implementation
options, not active integrations.

## Official sources
- GitHub — validating webhook deliveries:
  https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- Slack — verifying requests:
  https://docs.slack.dev/authentication/verifying-requests-from-slack
- Gmail — configure push notifications:
  https://developers.google.com/workspace/gmail/api/guides/push
- Google Calendar — push notifications:
  https://developers.google.com/workspace/calendar/api/guides/push
- Microsoft Graph — Outlook change notifications:
  https://learn.microsoft.com/en-us/graph/outlook-change-notifications-overview
- Supabase — Database Webhooks:
  https://supabase.com/docs/guides/database/webhooks
- Vercel — Setting Up Webhooks:
  https://vercel.com/docs/webhooks

