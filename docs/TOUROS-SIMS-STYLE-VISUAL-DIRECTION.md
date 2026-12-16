# TOUROS Sims-style Office Visual Direction

## Reference video observations
The supplied video shows a playable office-simulation game viewed from an elevated isometric camera:
- Warm enclosed office interior, wood flooring, windows, lamps and readable room zones.
- Individually readable characters move between workstations and shared areas.
- Characters sit at desks, walk around furniture, gather in groups and use lounge / kitchen spaces.
- Elevated camera and a compact game HUD with status indicators and contextual controls.

## Hermes3D implementation choice
Use Hermes3D `RetroOffice3D` (Three.js / React Three Fiber) as the primary renderer. Do not use `PixelOffice2D` as the main TOUROS experience. The existing 3D scene already contains navigation, furniture, agent actors, lighting, office interactions and activity systems; preserve and adapt these.

This update changes the initial renderer preference to `3d`. A previously saved user choice is still respected. The user can switch to 2D from settings if the local GPU cannot maintain a usable frame rate.

## TOUROS visual adaptation targets
1. Elevated isometric three-quarter camera; orbit and zoom; frame the single-floor office by default; focus on a selected agent or room.
2. One large floor, cutaway perimeter walls, visible interiors, glass partitions, doors and wide walkways. Avoid two-storey geometry and opaque walls blocking the camera.
3. Warm oak flooring, neutral walls, dark metal/glass frames, warm desk lamps, soft shadows, daylight windows and plants.
4. Fourteen dedicated workstations, monitors, ergonomic chairs and department grouping.
5. Executive room, research, marketing, creative studio, BI, meeting room, lounge, canteen, musholla, rest room and gym.
6. Character motion: use 3D actors and navigation. Runtime task events drive work states; walk cycles should animate legs/arms and body bob, not teleport/slide. Idle, seated, typing, meeting, eating, resting and gym animations should be distinguishable.
7. HUD: selected-agent card, current task, queue/review/completed counts, work-product shortcut, event feed and contextual action bar.
8. No work animation without an active task event. Leisure actions are presence states and never mutate task lifecycle.
9. Performance: low/medium graphics presets, shadow toggle, reduced post-processing, capped pixel ratio and optional 2D fallback.

## Implementation boundary
This is a renderer-default and visual-direction update, not a claim that the full Sims-style adaptation is complete. Room layout, TOUROS-specific human character art, walk-cycle validation, runtime event mapping and dashboard polish remain implementation tasks. Do not label them complete until tested.

## v3 camera update
Kontrol kamera: FOV 30, polar 0.45–1.25 rad, zoom 6–75, screen-space panning off, Q/E rotasi 90°. Komponen: `SimsCameraKeys` di `systems/cameraLighting.tsx`. Belum diuji visual di browser/GPU nyata; type-check (`tsc --noEmit`) lolos.
