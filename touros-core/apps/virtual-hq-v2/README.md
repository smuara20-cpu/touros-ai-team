# TOUROS Virtual HQ v2 — Phase 1 Visual Prototype

This is an isolated Phase 1 frontend prototype. It does not overwrite the existing
`apps/virtual-hq` application and does not change FastAPI, Supabase, RBAC, policies,
migrations, approvals, or production services.

## Features in this phase
- Isometric 3D office scene with articulated full-body agents.
- Procedural walk cycle (legs and arms swing), idle, typing, review, blocked,
  gym, lounge, dining and sleep/rest poses.
- 14 official TOUROS AI identities.
- Sidebar modules for command center, work management, business departments,
  and governance.
- Runtime polling of `/health`, `/agents`, `/tasks`, and `/events`.
- Live task counts, agent status, selected agent detail, and event feed.
- Sophia proposal creation through the existing local simulation endpoint.
- Leisure routines are explicitly non-work simulation and only available to agents
  whose current runtime status is `ready`.
- No sample activity events are inserted. Empty runtime data stays empty.

## Important limitations
- This is a visual/runtime-read-only prototype except for creating a Sophia proposal.
- Existing runtime is in-memory simulation. It is not durable persistence.
- Agent work products are only shown if returned by the current task API.
- `review` status is not equivalent to Nibras approval.
- Task dependency, true agent-to-agent handoff, persistent documents, real LLM calls,
  and a production-authenticated Archon approval system are not implemented here.
- Three.js and OrbitControls are loaded from unpkg CDN, so the browser needs internet
  access. This phase does not bundle third-party Three.js code.
- The procedural character rig is a lightweight prototype, not a mocap-quality
  animation rig. Walking, typing and routine poses are represented with articulated
  body-part motion.

## Run
1. Extract the package at the root of `D:\Flutter\touros-ai-team`.
2. Keep the local FastAPI runtime running on `127.0.0.1:8091`.
3. Open `apps\virtual-hq-v2\index.html` in a modern browser.
4. Check the top-right runtime badge. It should show `Runtime: tersambung · simulation`.
5. Use the sidebar to inspect the dashboard, tasks, agents, work products, QC and governance modules.

## Safety
- Keep runtime bound to `127.0.0.1`; do not expose port 8091 to LAN/VPS/internet.
- Do not use simulation approval endpoints as production authorization.
- No database writes, payments, customer messaging, publishing, bookings, permission
  changes, or external business actions are performed by this frontend.
- Archon remains the sole human business decision authority.

## Source adaptation and license
The uploaded `agent-office-main.zip` is licensed under MIT (copyright
AgentSystemLabs, 2026). This prototype was independently authored for TOUROS and
uses the source archive as an architectural and animation reference; it does not
copy or bundle its source files. If MIT-licensed source code is incorporated in a
future phase, its copyright and license notice must be retained.
