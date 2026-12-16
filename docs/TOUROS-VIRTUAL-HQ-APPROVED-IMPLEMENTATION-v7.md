# TOUROS Virtual HQ v7 — approved implementation package

## Included in this increment
1. Older-GPU graphics defaults: Low preset is the first-run default; 512px shadow map, DPR cap 1.0, post-processing/AO/bloom/SMAA disabled. Existing saved quality choice is respected. Users can still choose Balanced/Ultra.
2. TOUROS roster source: `src/features/touros/tourosRoster.ts` declares the 14 approved AI identities, roles, genders, visual variants, department labels and colors. Archon is separately declared as a human principal and is not counted as an AI.
3. Integration plan and API contract are documented below.

## Not yet switched in the live scene
The Hermes3D active scene still uses its existing demo-agent data and procedural AgentModel. The new roster and Quaternius FBX adapters are staged as integration inputs; this increment does not yet mount all 14 FBX rigs into the active scene. This is intentionally staged because model scale, rig clips, pathfinding, hit targets and GPU cost must be calibrated before replacing the existing actor.
Likewise, the TOUROS FastAPI simulation is not yet connected to Hermes3D's runtime gateway. Do not enter a gateway token or install external marketplace skills as a workaround.

## FastAPI bridge contract (next integration increment)
Read-only initial endpoints:
- `GET /health`
- `GET /agents`
- `GET /tasks`
- `GET /events`
- `GET /orchestrator/proposals`

The adapter must map agent identity/status and task events into a client-side view model only. It must not call approval, execute task, send messages, book, pay, publish, or mutate permissions.
Any Archon approval action must be routed to the existing TOUROS approval service only after secure Archon authentication is implemented and verified. The current local simulation's `ARCHON_ASSERTED_BY_LOCAL_OPERATOR` marker is not production authentication and must never be treated as proof of identity.

## Workstation / room plan
- Executive: Sophia's office and a CEO decision/briefing room for Archon (human).
- Research & Quality: Ereuna and Nibras.
- Marketing studio: Logos, Eikona, Zayyan, Siraj, Nami, Bayan.
- Customer & Sales: Rifq, Mizan, Proodos.
- Operations & Intelligence: Tibyan and Genosis.
- Shared facilities: meeting room, lounge, canteen, musholla, rest room, gaming room.
Use a single floor with wide walk paths and no dense decorative clutter. Keep a 2D fallback.

## Governance
This package makes no database or Supabase changes. No migrations, RLS, RBAC, permissions, approval policy, external actions, payments, bookings, publishing or customer messaging are changed. Archon remains the only business decision-maker. Sophia and all agents are non-authoritative for final approval.
