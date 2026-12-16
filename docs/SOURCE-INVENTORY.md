# Source inventory and audit notes

## Hermes3D archive
- Project: `Hermes3D-main`
- package name/version: `hermes3d` / `1.0.0`
- package.json license field: MIT
- Upstream license file retained at `apps/hermes3d/LICENSE`
- Stack declared in package.json: Next.js 16.1.7, React 19.2.3, Three.js 0.185.1, React Three Fiber 9.7.0, Drei 10.7.8.
- 3D asset library includes GLB furniture models, HDR environment, and office background.
- Custom runtime provider exists. Its code probes `/health`, `/state`, `/registry`; its runtime provider also implements sessions/chat methods and calls an OpenAI-compatible chat endpoint in the runtime. The browser-side proxy `/api/runtime/custom` is present.

## TOUROS archive
- Contains FastAPI API app, `runtime_sim`, 14 agent YAML profiles, tests, dashboard/virtual-HQ source, SQL migration files and security audit reports.
- SQL files present in supplied archive:
  - `database/migrations/001_core.sql`
  - `database/migrations/002_seed_agents.sql`
  - `database/migrations/003_touros_approved_roster.sql`
  - `database/migrations/004_kpi_framework.sql`
  - `touros_rbac_enforcement_009/database/migrations/009_backend_rbac_enforcement.sql`
- Snapshot does not include migration files 005–008 as standalone SQL files in the scanned archive. Do not infer that they are absent from the live Supabase database; only absent from this uploaded ZIP.
- `runtime_sim/app.py` describes itself as a simulation and explicitly reports `model_calls=false`, `database_writes=false`, `external_actions=false`, `production_approval_auth=false`.
- Current simulation routes include `/health`, `/agents`, `/events`, `/tasks`, and `/orchestrator/proposals` routes.
- The local simulation stores tasks/events in process memory.

## Integration gap
Hermes3D custom provider expects more than the supplied TOUROS simulation currently provides. The custom provider's agent list is derived from `/state` and `/registry`, and chat/session calls need additional contract routes. Therefore no provider is configured as connected in this bootstrap package.
