from pathlib import Path
import shutil

root = Path("touros-core/runtime_sim")

# Backup kondisi sebelum perbaikan sintaks
for name in ("app.py", "orchestrator.py"):
    path = root / name
    backup = path.with_suffix(path.suffix + ".pre-syntax-fix.bak")
    if not backup.exists():
        shutil.copy2(path, backup)

# Perbaiki newline literal pada app.py
app = root / "app.py"
text = app.read_text(encoding="utf-8")
old = '"production_approval_auth": False,\\n        "local_archon_auth_configured":'
new = '"production_approval_auth": False,\n        "local_archon_auth_configured":'

if old in text:
    text = text.replace(old, new, 1)
    app.write_text(text, encoding="utf-8")
    print("FIXED: app.py")
else:
    print("CHECK: pola app.py tidak ditemukan; tidak diubah.")

# Perbaiki signature fungsi pada orchestrator.py
orch = root / "orchestrator.py"
text = orch.read_text(encoding="utf-8")
old = 'async def approve_proposal(\\n    proposal_id: str, decision: str, approval_note: str = "", approved_by: str = ""\\n):'
new = '''async def approve_proposal(
    proposal_id: str, decision: str, approval_note: str = "", approved_by: str = ""
):'''

if old in text:
    text = text.replace(old, new, 1)
    orch.write_text(text, encoding="utf-8")
    print("FIXED: orchestrator.py")
else:
    print("CHECK: pola orchestrator.py tidak ditemukan; tidak diubah.")
