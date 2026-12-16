# TOUROS VIRTUAL HQ — SIMS-STYLE ENTERPRISE EDITION
## Update patch v1 — additive overlay

This archive is an additive source overlay. It does not replace the existing Hermes3D renderer, roster, FastAPI runtime, database, migrations, or project configuration.

## Added in this patch
- Runtime read client for existing FastAPI `/health`, `/agents`, `/tasks`, and `/events` endpoints.
- 2.5-second polling for near-real-time display. The current API is REST polling, not WebSocket/SSE.
- Agent Activity Bubble list.
- Agent Interaction Panel.
- Notification Center with event-type filters.
- Command Center status header and offline/simulation indicators.
- Read-only boundary: this UI does not submit tasks, approve proposals, or trigger external actions.

## Apply
Extract this ZIP into the existing repository root:
`D:\Flutter\touros-ai-team`

Allow folder merging. Do not delete or replace existing files. All files in this patch are new under:
`apps/hermes3d/src/features/touros-virtual-hq/`
and:
`docs/`

## Mount into an existing page
Import the stylesheet once in the chosen client page:
```tsx
import "@/features/touros-virtual-hq/tourosVirtualHQ.css";
```
Then mount the overlay inside the existing dashboard/office layout:
```tsx
import { TourosVirtualHQOverlay } from "@/features/touros-virtual-hq/components/TourosVirtualHQOverlay";

<TourosVirtualHQOverlay runtimeUrl="http://127.0.0.1:8000" />
```
Do not mount a second Three.js Canvas. The overlay is a dashboard layer intended to sit alongside the existing office renderer.

## Current source facts and remaining integration
The source archive already contains a 14-agent roster, Quaternius character/furniture loaders, Hermes3D scene code, graphics quality presets, and a FastAPI simulation runtime. This patch does not yet replace the live procedural avatar renderer with Quaternius models or remodel the full office scene. Those are separate scene-integration tasks requiring visual and runtime tests.

## Sims-style 3D / hardware profile
Recommended initial profile for the PC without dedicated GPU: Low, DPR 1.0, no postprocessing, reduced shadows, 2D fallback available. For NVIDIA 930MX 2GB laptop: begin at Low and benchmark before trying Balanced. Do not assume a guaranteed FPS.
- Use LOD and shared animation updates.
- Limit active high-detail avatars and shadows.
- Keep textures at 512–1024 where possible.
- Keep a 2D dashboard fallback when WebGL fails or performance is low.

## Governance and safety
- Archon is the sole human final approver.
- This patch is read-only and does not implement production-grade Archon identity verification.
- Runtime currently identifies itself as simulation and reports no model calls, DB writes, or external actions.
- No database migration is included or authorized.
- Do not expose the unauthenticated local runtime or wildcard CORS to the public internet.
- QC/approval notifications are display-only until a secure backend approval engine is implemented and audited.
