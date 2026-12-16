# TOUROS AI Virtual HQ — Visual Prototype v2

Interactive 3D office prototype for the approved TOUROS AI Virtual HQ direction.

## Added in v2
- Musholla with 14 prayer-mat positions.
- Local prayer-time panel for Subuh, Dzuhur, Ashar, Maghrib, and Isya.
- Prayer schedule lookup using browser geolocation or a manually entered Indonesian city.
- Aladhan calculation method 20 (Kementerian Agama RI). The schedule uses the location/time zone returned by the service and refreshes periodically.
- Avatar routine selector: simulated congregation, simulated individual movement, or off.
- When a prayer time enters, avatars move to the musholla according to the selected visual mode and return to their workstations after the demonstration interval.
- Meeting room with conference table, chairs, and display.
- Relaxed work lounge with sofas and coffee table.
- Dining area with communal table, chairs, and serving counter.
- Rest room with two bunk-bed frames (two levels per frame).
- Console gaming room with TV, console stations, and sofa.
- Room shortcut buttons that move the camera to each facility.

## Prayer routine transparency
Avatar movement is only a visual office-routine simulation. AI agents are software and do not perform real worship. The prototype does not claim that an AI has religious agency. Configure and verify the actual qibla orientation for the physical office/site before any production use of a prayer-room visualization.

## Included from v1
- Hybrid command-center layout with sidebar, KPI cards, agent directory, selected-agent panel, and activity feed.
- Three.js isometric office scene with glass partitions and 14 stylized block/Lego-like AI avatars.
- Click an avatar or directory entry to inspect the agent.
- Orbit, pan/rotate, zoom, reset camera, and responsive layout.
- Sophia instruction modal is deliberately a demo draft only.

## Important boundary
This is a visual frontend prototype only. It does NOT connect to Supabase, the FastAPI backend, task engine, RBAC, Approval Engine, WhatsApp, or worker runtime. Dashboard numbers and activity feed are illustrative. No instruction is sent to an AI, no task is created, and no business action or payment can be performed from this prototype.

Prayer times require internet access to query the schedule service. Allow browser location access for coordinate-based local timings, or enter a city in Indonesia manually. If location access is denied and no city is entered, prayer times remain unset rather than inventing a location. Browser local time zone is used as a fallback; the returned schedule time zone is used when available.

## Run locally
The 3D engine and prayer-time service require internet access. Serve the folder over localhost (do not open the HTML directly as a `file://` URL).

```powershell
Set-Location "D:\Flutter\touros-ai-team\apps\virtual-hq"
python -m http.server 8080
```

Then open `http://localhost:8080`.

Alternative with Node:

```powershell
npx serve . -l 8080
```

## Roster
The displayed roster contains the 14 approved AI identities: Sophia, Ereuna, Nibras, Logos, Eikona, Zayyan, Siraj, Nami, Rifq, Mizan, Proodos, Bayan, Tibyan, and Genosis. Archon is the human founder and is not counted as an AI agent.

## Next integration stages
1. Connect Supabase Auth and the existing TOUROS API.
2. Connect agent roster, assignment, and permission data from the database (no duplicate source of truth).
3. Add backend-driven office events for avatar status and movement.
4. Add the task queue, Sophia orchestration, scoped knowledge/skills, and runtime workers.
5. Add Archon-only approval workflow and WhatsApp control after security tests.
