# Phase 1 acceptance checklist

## Registry
- [ ] Archon is documented as human CEO and is not an AI agent record.
- [ ] Sophia is the AI Managing Director/orchestrator and reports to Archon.
- [ ] Exactly 13 specialists are active: Logos, Ereuna, Nibras, Eikona, Zayyan, Siraj, Nami, Bayan, Proodos, Rifq, Tibyan, Mizan and Genosis.
- [ ] Logos leads Marketing and seven marketing specialists report to Logos.
- [ ] Proodos, Rifq, Tibyan, Mizan and Genosis report to Sophia.
- [ ] Gender, name meaning and responsibilities metadata match `database/seeds/agents.json`.
- [ ] Legacy VENTOUR codes are retired after migration 003.

## Database
- [ ] Apply migrations 001, 002 and 003 to a disposable Supabase project.
- [ ] Exactly 14 AI identities are active after migration 003.
- [ ] Tenant membership isolation passes tests using separate tenants/users.
- [ ] Task rows cannot be read across tenants.
- [ ] Approval and audit records cannot be written directly by browser clients.
- [ ] Content cannot transition to published without explicit CEO approval.

## API and security
- [ ] Supabase JWT validation is configured and tested against the intended project.
- [ ] API derives tenant_id from verified membership, never client input.
- [ ] Task creation validates agent registry and tenant membership.
- [ ] Rate limits, request-size limits and restricted CORS are enabled at gateway/hosting.
- [ ] Secrets are stored outside source control and never embedded in Android builds.

## Android readiness
- [ ] Confirm API base URL and authentication flow before Android integration.
- [ ] Add Android client only after API/auth contract and security review pass.
- [ ] Test login, registry display, task creation and tenant isolation on a staging environment.

## Operations
- [ ] Container health check passes.
- [ ] Backups and restore test completed.
- [ ] Logs, metrics and alerting configured.
- [ ] Staging smoke test passes before production rollout.


## Core system and KPI additions (v2.1 starter update)

- [ ] Apply migration 004 after migrations 001–003 in a disposable test database.
- [ ] Verify KPI definitions are readable only as intended and tenant baseline/observation rows are isolated by RLS.
- [ ] Verify direct client writes to KPI baselines/observations are denied.
- [ ] Verify KPI targets remain NULL until a human-approved target-setting workflow exists.
- [ ] Validate KPI formulas and source lineage with representative real business records before publishing dashboards.
- [ ] Implement versioned metric definitions, target approval history and server-side write APIs before operational KPI use.
- [ ] Complete task status history, controlled agent delegation, approval enforcement and audit tests.
- [ ] Confirm Android and web clients use the same authenticated API and tenant context.
