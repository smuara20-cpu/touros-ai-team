from pathlib import Path

p = Path("touros-core/runtime_sim/orchestrator.py")
text = p.read_text(encoding="utf-8")

old = 'if approved_by != "ARCHON":\\n        raise ValueError("Identitas Archon belum terverifikasi.")\\n    if decision != "APPROVE":'

new = '''if approved_by != "ARCHON":
        raise ValueError("Identitas Archon belum terverifikasi.")
    if decision != "APPROVE":'''

count = text.count(old)

if count == 1:
    p.write_text(text.replace(old, new, 1), encoding="utf-8")
    print("FIXED: blok validasi Archon")
elif count == 0:
    print("STOP: pola tidak ditemukan. File tidak diubah.")
else:
    print(f"STOP: ditemukan {count} pola. File tidak diubah.")
