# TOUROS AI TEAM — Enterprise Edition v2.3.1

Approved organization, SOP, KPI and repository baseline. This is a development
starter scaffold, not a deployed or production-ready application.

## Approved organization

- **Archon** — human CEO and final decision maker; not an AI agent.
- **Sophia** — AI Managing Director and company-level orchestrator; reports to Archon.
- **Marketing Department**, led by **Logos** (reports to Sophia; listed at roster position 5):
  - Ereuna — Research Intelligence
  - Nibras — Quality Control
  - Eikona — Social Media Manager
  - Zayyan — Graphic Designer
  - Siraj — Video Producer
  - Nami — Digital Marketing Manager
  - Bayan — Content Strategist
- **Business Support**, reporting directly to Sophia:
  - Proodos — Sales & CRM
  - Rifq — Customer Experience
  - Tibyan — Travel Operations
  - Mizan — Finance & Administration
  - Genosis — Business Intelligence

Final approved roster: 15 entries — Archon (human CEO), Sophia (AI Managing Director), and 13 AI specialists. Total AI personnel: 14.

Approved gender metadata: Nibras, Rifq and Mizan are male; Tibyan is female.
Other character presentation metadata is recorded in the agent seed registry.

## Approved operating baseline

The eight SOPs, per-agent KPI framework, task lifecycle, product knowledge
rules, approval gates and governance requirements are documented in `docs/`.
KPI numerical targets remain unset until actual tenant baseline data is measured.

## Architecture principles

1. Single Source of Truth
2. Multi-Agent Collaboration through controlled, traceable tasks
3. Human-in-the-Loop for consequential actions
4. Full Auditability
5. Multi-Tenant Ready with tenant isolation and authorization

## Repository

See `docs/repository-structure.md` for the complete tree. The repository keeps
the FastAPI backend, Supabase migrations, seed registry, OpenAPI contract,
SOP/KPI/security documentation and adds named agent modules.

## Technology and phases

- API: Python 3.12 + FastAPI
- Database/auth: Supabase PostgreSQL + Supabase Auth
- Web Command Center: Phase 2 placeholder under `apps/web/`
- Durable workers: Phase 2 placeholder under `workers/`
- External integrations: Phase 3+ placeholder under `integrations/`
- Android client: a subsequent Flutter/Android Studio implementation; not
  included as a completed native app in this ZIP.

## Local-first development

1. Review and back up the current project before changes.
2. Create a local development environment and configure `.env` from `.env.example`.
3. Apply migrations in order: `001_core.sql`, `002_seed_agents.sql`,
   `003_touros_approved_roster.sql`, then `004_kpi_framework.sql`.
4. Run the API from `apps/api` in a Python virtual environment.
5. Run tests and complete the security/tenant-isolation acceptance checklist.
6. Only then connect the Android client or real customer data.

## Governance and security

- All work is controlled through Sophia and traceable task records.
- Agents do not issue uncontrolled direct commands to one another.
- Content publication requires explicit human approval; silence is never approval.
- AI cannot independently change prices, bank details, confirm unsupported
  payments, issue refunds, transfer funds, finalize bookings or make regulated
  Hajj/Umrah determinations.
- Any paid API, hosting upgrade, domain, subscription, purchase or payment
  requires separate prior explicit approval.
- Never expose Supabase service-role keys or provider secrets in frontend or
  Android source code.

## Honest implementation status

The API and database files are a starter scaffold. The named agent folders,
web, workers and integrations include role metadata or phase placeholders;
they are not yet autonomous running services. Database migrations have not
been applied to a live project, and production security validation/deployment
has not been completed. Complete `docs/phase-1-acceptance.md` before production.
