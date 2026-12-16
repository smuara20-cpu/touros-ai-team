# API contract — TOUROS AI TEAM Phase 1

Base path: `/api/v1`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Liveness |
| GET | `/orchestrator` | Sophia profile |
| GET | `/agents` | 13 specialist registry |
| GET | `/agents/{agent_code}` | Specialist profile |
| POST | `/tasks` | Create tenant-scoped task (auth required) |
| GET | `/tasks` | List tenant-scoped tasks (auth required) |

Task creation: title (3–200 chars), description (1–10,000 chars), registered `assigned_agent_code`, priority (low/normal/high/urgent), and `requires_human_approval` (default true).

All tenant-scoped endpoints derive tenant membership from verified identity and server-side membership records, never from a client-supplied tenant_id.
