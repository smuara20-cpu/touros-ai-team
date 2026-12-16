# TOUROS Hermes3D — Quaternius Renderer Adapter (v6)

This patch adds reusable React Three Fiber components that load the staged FBX assets:
- `src/features/retro-office/objects/QuaterniusCharacter.tsx`
- `src/features/retro-office/objects/QuaterniusFurniture.tsx`

## Character adapter
`QuaterniusCharacter` loads one of the eight included character variants using Drei's FBX loader, clones the rig with SkeletonUtils, enables shadows, normalizes the model to a requested height, and plays the first embedded animation clip when available. If the source FBX has no animation clips, it remains a static 3D model. `getQuaterniusCharacterVariant(agentName)` maps the approved 14 AI roster (excluding Archon) to a male/female clothing variant.

Example:
```tsx
import {
  QuaterniusCharacter,
  getQuaterniusCharacterVariant,
} from "@/features/retro-office/objects/QuaterniusCharacter";

<QuaterniusCharacter
  variant={getQuaterniusCharacterVariant(agentName)}
  height={1.72}
  playAnimations={agent.state === "walking"}
/>
```

## Furniture adapter
`QuaterniusFurniture` loads a selected FBX furniture asset and supports scale and subtle material tint.

Example:
```tsx
import { QuaterniusFurniture } from "@/features/retro-office/objects/QuaterniusFurniture";

<QuaterniusFurniture asset="Desk" scale={0.01} tint="#143890" />
```

**Scale is asset-dependent.** Inspect the model in the scene and calibrate scale/rotation/position per asset before placing a full office. Do not assume the example scale fits all FBX files.

## Integration boundary
The adapters are reusable and compiled as source components, but this patch does not automatically replace the live `AgentModel` or existing furniture renderer. That deliberate separation avoids breaking the current navigation, hit targets, status/nameplates, animation refs, and furniture editor before visual calibration. Next integration step is to mount the new character component inside the existing AgentModel with a feature flag and retain the procedural model as fallback; then migrate selected furniture categories one by one.

No API, Supabase, database, RLS, RBAC, approval engine, credentials, or external action logic is changed.
