# Security baseline

1. Authentication: verify Supabase JWT signature, issuer, audience, expiry and subject.
2. Authorization: RBAC by tenant membership and role; enforce in API and database RLS.
3. Tenant isolation: every tenant-owned row has tenant_id; never trust client-supplied tenant_id.
4. Secrets: use cloud secret manager; rotate API keys; never expose service-role or model keys.
5. Agent tools: allowlist tools per agent; validate arguments; apply least privilege.
6. Human approvals: required for price changes, payments, refunds, bank details, final bookings,
   publication where policy requires it, and regulatory/document decisions.
7. Audit: append-only events for task assignment, agent runs, approvals and external actions.
8. Prompt injection: treat retrieved files, messages and web content as untrusted data.
9. Data protection: minimize passport, identity and payment data in model context; redact logs.
10. Reliability: idempotency keys, retries with backoff, dead-letter queue, backups and alerts.
11. API: strict CORS, rate limiting, payload limits, TLS, dependency scanning and secret scanning.
12. Operations: separate dev/staging/production projects and credentials.
