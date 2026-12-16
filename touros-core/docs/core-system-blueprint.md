# TOUROS AI TEAM — Core System Blueprint

## Approved organization

Archon (human CEO) → Sophia (AI Managing Director) → Logos (Marketing Manager) and five business-support specialists. Logos coordinates Ereuna, Nibras, Eikona, Zayyan, Siraj, Nami and Bayan. Proodos, Rifq, Tibyan, Mizan and Genosis report directly to Sophia.

## Five architecture principles

1. **Single Source of Truth:** approved business records and authorized connectors are authoritative. AI outputs are derived and never overwrite official facts without an authorized workflow.
2. **Multi-Agent Collaboration:** every agent has a registry identity, department, reporting line, capability allowlist and bounded task assignment. Inter-agent work is mediated by Sophia and durable task records, not free-form command channels.
3. **Human-in-the-Loop:** publication, financial actions, price changes, final bookings, refunds, sensitive mutations and regulated Hajj/Umrah determinations require explicit human approval or authorized staff verification.
4. **Full Auditability:** instructions, task assignment, agent runs, source references, revisions, approvals, status changes and outcomes must be attributable and retained under policy.
5. **Multi-Tenant Ready:** tenant context is mandatory in business data, tasks, KPI observations, audit events and background jobs. Cross-tenant access is prohibited.

## Core domains

- Identity, tenant and access control
- Organization and agent registry
- Task orchestration and agent run history
- Product and knowledge management
- Marketing content workflow and approval
- CRM, lead lifecycle and customer experience
- Booking and travel operations
- Finance and payment evidence
- Business intelligence and KPI measurement
- Governance, approvals and audit

## Core task contract

Every task must have a stable ID, tenant, origin/instruction reference, title, objective, source references, owner, assigned agent, deadline, priority, status, required approvals, output references and timestamps. All agent-to-agent delegation must be represented as a task/subtask or controlled result handoff. Status transitions must be validated server-side and audited.

## KPI measurement architecture

KPI definitions are versioned catalog entries. Tenant-specific baselines and period observations are stored separately. Targets remain null until actual data has been collected, quality-checked and approved. KPI measurements retain formula, unit, period, source reference, freshness, sample size and quality status. Client applications have read access only; measurement and target mutations are backend-controlled.

## Delivery sequence

1. Core database and tenant-safe authorization
2. Agent registry and Sophia orchestration contract
3. Durable task lifecycle, status history and task delegation
4. Approval engine and immutable audit events
5. Product/knowledge source-of-truth and freshness controls
6. Content workflow and publishing approval gates
7. CRM and customer-experience workflows
8. Booking and travel operations
9. Finance evidence and controlled reconciliation
10. KPI collection, baselines and BI dashboards
11. Android Command Center and web dashboard clients
12. Integration, security, load, recovery and acceptance testing

## Release gates

No production or customer-data use until JWT verification, RLS/tenant isolation, database grants, audit completeness, backup/restore, secret handling, rate limits, monitoring, failure recovery and human-approval enforcement have been tested. No paid API, hosting, domain, subscription or upgrade is activated without Archon's prior explicit approval.
