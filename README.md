# TOUROS-HERMES3D — Integration Workspace (Sims-style v4)

This is a new, isolated integration workspace assembled from the two uploaded source archives.

## What is included
- `apps/hermes3d/`: Hermes3D source, public 3D assets, package manifests and upstream MIT LICENSE.
- `touros-core/`: supplied TOUROS project snapshot, including FastAPI simulation, agent profiles, SQL migrations and audit material.
- `integration/fastapi-adapter/`: integration contract and implementation checklist; the live adapter is intentionally not enabled yet.
- `docs/`: source inventory, security boundaries and next-step plan.

## Important status
This is a source consolidation/bootstrap package, NOT a completed live integration.
Hermes3D's existing custom provider probes `/health`, `/state`, `/registry`, and uses additional chat/session routes. The supplied TOUROS runtime snapshot currently exposes `/health`, `/agents`, `/events`, `/tasks`, and `/orchestrator/proposals`; it is explicitly a local simulation. It does not yet implement the full Hermes custom-provider contract. The two applications are therefore kept separate until the adapter is implemented and tested.

No Supabase migrations are executed. No database, RLS, RBAC, permissions, approval policy, external actions, or customer-facing integrations are changed.

## Install
Extract this ZIP into `D:\Flutter`. Then run PowerShell from this folder:
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\VERIFY-WORKSPACE.ps1
```
The script only checks source folders and required files. It does not install packages, run migrations, overwrite an existing project, or start services.

## Start later (manual)
Hermes3D:
```powershell
Set-Location .\apps\hermes3d
npm install
npm run dev
```
TOUROS local simulation (in another terminal; requires the project's Python dependencies):
```powershell
Set-Location .\touros-core
python -m uvicorn runtime_sim.app:app --host 127.0.0.1 --port 8091
```
These commands are not run automatically.

## Secrets
Actual `.env` files are deliberately excluded. Use `.env.example` as a template and configure secrets locally. Never send API keys, Supabase service-role keys, passwords or JWT secrets in chat.

## License
Hermes3D source is included under its upstream MIT License. Keep `apps/hermes3d/LICENSE` and the copyright notice in redistributed copies. TOUROS source remains subject to its own ownership and applicable terms.


## Sims-style visual update v2
- Hermes3D immersive 3D renderer is preferred on first run.
- Previously saved renderer preferences are respected.
- 2D remains available as a manual fallback for low-power graphics.
- See `docs/TOUROS-SIMS-STYLE-VISUAL-DIRECTION.md` for video observations and implementation targets.
- This update does not claim that all 14 final avatars, animations or TOUROS runtime events are already integrated.


## Sims-style visual update v3 (kamera)
- Kamera diperlebar jadi near-isometrik (FOV 30), sudut dibatasi seperti The Sims (elevasi ±21°–64°), pan di bidang lantai.
- Tombol **Q / E** memutar kamera 90° (empat sudut klasik Sims) dengan animasi halus; scroll untuk zoom, drag kiri untuk orbit, drag kanan untuk pan.
- Dinding cutaway dibuat putih bersih dengan cap gelap, exposure sedikit dinaikkan.
- Default renderer tetap 3D; test `officeRenderMode` diperbarui sesuai keputusan ini.
- Belum termasuk: karakter chibi baru, ulang layout 14 workstation, dan validasi walk-cycle (lihat `docs/TOUROS-SIMS-STYLE-VISUAL-DIRECTION.md`).
- Catatan: `tests/unit/colorSemanticsGuard.test.ts` gagal di `GatewayConnectScreen.tsx` (kelas warna amber mentah) — sudah ada sejak zip v2, tidak disentuh.

## Sims-style v4 (karakter)
- Anggota tubuh karakter (paha, betis, lengan, tangan, leher, manset) diganti dari kotak ke silinder/bola halus agar tidak lagi terkesan voxel. Kepala, wajah, rambut, dan animasi jalan/duduk/gym yang sudah ada tidak diubah.
- State animasi yang sudah ada di kode: walking, sitting, standing, away, working_out (gym), dancing. State tidur dan makan di kantin BELUM ada.
- Belum dikerjakan: layout kantor putih sudut kaca seperti gambar referensi 2, torso dan kepala bergaya Sims/Harvest Moon, ruang gym standar, pemetaan event runtime FastAPI, sidebar/halaman agent dashboard. Lihat `integration/fastapi-adapter/CONTRACT.md` untuk aturan pemetaan.
- Perubahan v4 belum dilihat di browser; hanya `tsc --noEmit` yang diverifikasi.
