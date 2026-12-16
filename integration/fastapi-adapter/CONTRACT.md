# TOUROS FastAPI ↔ Hermes3D adapter contract (implementation plan)

## Required first read endpoints
- `GET /health` — accurate runtime mode and capability flags.
- `GET /state` — runtime metadata and official 14-agent registry projection.
- `GET /registry` — models/capabilities; do not advertise model calls while disabled.

## Required runtime operations (later phase)
- list agents and their authoritative runtime state
- list sessions/history only when persistence is implemented
- chat/send only after Archon approves a model/API integration and security review
- abort/wait mapped to real task lifecycle, not fabricated session state
- normalized events derived from FastAPI task events

## TOUROS mapping rules
- Agent identities come from the official TOUROS roster, not from Hermes3D local agent creation.
- Work status comes only from task/event state.
- `review` means awaiting review; only Nibras review records can satisfy Quality Gate.
- No "completed" state without a persisted work product and required review.
- Lifestyle animation (lounge, canteen, prayer room, rest, gym) is a visual presence state only and must not mutate task status.
- Do not expose approval, payments, booking, publishing, messaging or other external actions through the adapter in this phase.

## Security
- Bind local simulation to `127.0.0.1` only.
- Restrict Hermes3D custom runtime allowlist to `127.0.0.1` / exact local host as supported by deployment.
- Do not enable production CORS, remote hosting, or public network access.
- No Supabase service-role key in browser or Hermes3D client bundle.
- Do not trust client-supplied agent IDs, tenant IDs, approval flags or task status.
- Production integration requires authenticated Archon identity, tenant-scoped authorization, server-side RBAC, immutable audit, and a secure approval boundary.
