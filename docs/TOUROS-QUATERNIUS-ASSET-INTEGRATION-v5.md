# TOUROS Virtual HQ — Quaternius Asset Integration (v5)

## What was added
Curated source assets from the user-provided `FreeAssetsByKenneyNLandQuaternius` archive are copied into:
`apps/hermes3d/public/assets/touros-office/`

- `characters/`: Smooth male and female FBX character variants (casual, long sleeve, shirt, suit, alternative, dress, tank top).
- `furniture/`: FBX furniture models for beds, desks, office chairs, tables, bookcases, closets, sofas, doors and stools.
- `furniture/textures/`: texture images when present in the source furniture pack.
- `licenses-previews/`: source pack license/preview files when present.

## Recommended TOUROS usage
- Use the smooth male character variants for Archon (if desired) and male agents: Logos, Nibras, Zayyan, Siraj, Rifq, Mizan, Proodos, Genosis.
- Use smooth female variants for Sophia, Ereuna, Eikona, Nami, Bayan and Tibyan.
- Assign outfit variants by department/role, then customize material colors to the TOUROS palette (royal blue, navy, white, champagne gold).
- Use Desk + OfficeChair for workstations; Table + Chair for meeting/canteen; Sofa for lounge; BedTwin for the rest room.
- The 3D floor plan should be built with a single-floor cutaway layout, glass partitions, wide navigation corridors and readable room labels.

## Important implementation boundary
This update imports and organizes the real 3D source assets into the Hermes3D public asset directory and documents the role/furniture mapping. It does **not yet** replace the existing procedural AgentModel or furniture renderer with FBXLoader components. That requires a follow-up renderer integration patch, including model scale/orientation calibration, animation clip inspection, loading fallbacks, and performance testing on the target PC (i7-3770 / 16 GB / NVIDIA 930MX 2 GB).

No backend, Supabase, database migration, RLS, RBAC, approval policy, credentials, or external-action behavior is changed.
