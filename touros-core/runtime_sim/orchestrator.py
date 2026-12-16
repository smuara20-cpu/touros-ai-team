import uuid
from datetime import datetime, timezone
from .schemas import TaskCreate
from .engine import create_task

PROPOSALS = {}

def _now():
    return datetime.now(timezone.utc).isoformat()

def _contains(text, *terms):
    t = text.lower()
    return any(term in t for term in terms)

def _task(agent, category, title, description):
    return {
        "requested_agent": agent,
        "category": category,
        "title": title,
        "description": description,
    }

def build_plan(instruction: str):
    """Deterministic planning rules. No model calls and no external actions."""
    text = instruction.strip()
    plan = []

    if _contains(text, "iklan", "meta ads", "google ads", "kampanye", "campaign", "pemasaran", "marketing", "konten", "instagram"):
        plan.extend([
            _task("EREUNA", "research", "Riset peluang dan audiens", f"Riset peluang, segmen audiens, dan konteks untuk instruksi Archon: {text}"),
            _task("LOGOS", "planning", "Strategi pemasaran", f"Susun strategi dan brief pemasaran berdasarkan instruksi Archon: {text}"),
            _task("NAMI", "analysis", "Analisis kanal digital", f"Analisis kanal digital dan rekomendasi SEO/SEM/AEO/GEO: {text}"),
            _task("EIKONA", "draft", "Rencana konten sosial", f"Siapkan rancangan konten sosial untuk ditinjau: {text}"),
            _task("BAYAN", "draft", "Konsep dan naskah konten", f"Siapkan konsep/naskah konten untuk ditinjau: {text}"),
            _task("NIBRAS", "quality_review", "Pemeriksaan kualitas dan kepatuhan", f"Periksa akurasi, konsistensi, risiko, dan kepatuhan seluruh rancangan: {text}"),
        ])
    elif _contains(text, "umroh", "umrah", "haji", "jamaah", "jamaah", "tour", "wisata", "itinerary", "perjalanan"):
        plan.extend([
            _task("EREUNA", "research", "Riset kebutuhan dan destinasi", f"Riset kebutuhan pasar/destinasi terkait: {text}"),
            _task("TIBYAN", "planning", "Rencana operasional perjalanan", f"Susun rencana operasional dan identifikasi kebutuhan layanan: {text}"),
            _task("RIFQ", "analysis", "Analisis pengalaman jamaah", f"Analisis kebutuhan informasi dan pengalaman jamaah: {text}"),
            _task("PROODOS", "analysis", "Analisis peluang penjualan", f"Analisis peluang lead dan tindak lanjut penjualan, tanpa mengubah booking: {text}"),
            _task("NIBRAS", "quality_review", "Pemeriksaan kualitas perjalanan", f"Periksa konsistensi informasi, risiko, dan standar layanan: {text}"),
        ])
    elif _contains(text, "penjualan", "sales", "lead", "crm", "prospek", "prospecting"):
        plan.extend([
            _task("PROODOS", "planning", "Rencana sales dan CRM", f"Susun rencana kualifikasi lead dan tindak lanjut: {text}"),
            _task("RIFQ", "draft", "Rancangan komunikasi pelanggan", f"Siapkan draft komunikasi pelanggan untuk review: {text}"),
            _task("GENOSIS", "analysis", "Analisis kinerja funnel", f"Analisis funnel dan metrik yang dibutuhkan: {text}"),
            _task("NIBRAS", "quality_review", "Pemeriksaan kualitas rekomendasi", f"Periksa kualitas dan risiko rekomendasi: {text}"),
        ])
    elif _contains(text, "keuangan", "finance", "anggaran", "budget", "biaya", "revenue", "pendapatan"):
        plan.extend([
            _task("MIZAN", "report", "Analisis dan laporan keuangan", f"Buat analisis/laporan saja; dilarang melakukan pembayaran, transfer, atau perubahan finansial: {text}"),
            _task("GENOSIS", "analysis", "Analisis dampak bisnis", f"Analisis dampak bisnis dan indikator yang relevan: {text}"),
            _task("NIBRAS", "quality_review", "Pemeriksaan laporan", f"Periksa asumsi, akurasi, dan konsistensi laporan: {text}"),
        ])
    else:
        plan.extend([
            _task("EREUNA", "research", "Riset awal", f"Lakukan rancangan riset awal untuk instruksi Archon: {text}"),
            _task("GENOSIS", "analysis", "Analisis bisnis", f"Susun kerangka analisis bisnis untuk instruksi: {text}"),
            _task("NIBRAS", "quality_review", "Pemeriksaan kualitas rencana", f"Identifikasi risiko, asumsi, dan kebutuhan verifikasi: {text}"),
        ])

    return plan

def create_proposal(instruction: str):
    instruction = instruction.strip()
    if len(instruction) < 5:
        raise ValueError("Instruksi Archon minimal 5 karakter.")
    proposal_id = str(uuid.uuid4())
    proposal = {
        "proposal_id": proposal_id,
        "source": "ARCHON_DIRECT_INSTRUCTION",
        "orchestrator": "SOPHIA",
        "instruction": instruction,
        "status": "pending_archon_approval",
        "approval_required": True,
        "approved_by": None,
        "approved_at": None,
        "tasks": build_plan(instruction),
        "created_at": _now(),
        "simulation_only": True,
        "execution_scope": "internal_simulation_tasks_only",
        "guardrails": [
            "No model/API calls",
            "No database writes",
            "No external actions",
            "No payments, refunds, purchases, subscriptions, price changes, or final bookings",
            "No publishing or customer messaging",
            "No permission or security changes",
        ],
    }
    PROPOSALS[proposal_id] = proposal
    return proposal

async def approve_proposal(
    proposal_id: str, decision: str, approval_note: str = "", approved_by: str = ""
):
    proposal = PROPOSALS.get(proposal_id)
    if not proposal:
        raise ValueError("Proposal tidak ditemukan.")
    if proposal["status"] != "pending_archon_approval":
        raise ValueError("Proposal sudah diputuskan; approval ulang tidak tersedia.")
    if approved_by != "ARCHON":
        raise ValueError("Identitas Archon belum terverifikasi.")
    if decision != "APPROVE":
        raise ValueError('Keputusan harus "APPROVE". Untuk menolak, gunakan endpoint reject.')
    created = []
    for item in proposal["tasks"]:
        payload = TaskCreate(
            title=item["title"],
            description=item["description"],
            requested_agent=item["requested_agent"],
            category=item["category"],
            requires_human_review=True,
        )
        created.append(await create_task(payload))
    proposal["status"] = "approved_simulation_dispatched"
    proposal["approved_by"] = approved_by
    proposal["approval_note"] = approval_note
    proposal["approved_at"] = _now()
    proposal["dispatched_task_ids"] = [t["task_id"] for t in created]
    return {"proposal": proposal, "dispatched_tasks": created}

def reject_proposal(proposal_id: str, reason: str = ""):
    proposal = PROPOSALS.get(proposal_id)
    if not proposal:
        raise ValueError("Proposal tidak ditemukan.")
    if proposal["status"] != "pending_archon_approval":
        raise ValueError("Proposal sudah diputuskan.")
    proposal["status"] = "rejected_by_archon_simulation"
    proposal["rejection_reason"] = reason
    proposal["rejected_at"] = _now()
    return proposal
