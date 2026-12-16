from datetime import datetime, timezone

ENGINE_VERSION = "agent-execution-rules-v1"

ROLE_OUTPUTS = {
    "EREUNA": {
        "name": "Research Intelligence",
        "purpose": "Menyusun kerangka riset yang dapat diverifikasi.",
        "sections": [
            ("Tujuan riset", "Rumuskan pertanyaan riset yang harus dijawab dari instruksi."),
            ("Hipotesis awal", "Tuliskan hipotesis sebagai dugaan, bukan fakta."),
            ("Data yang dibutuhkan", "Daftarkan data primer/sekunder, periode, dan sumber yang perlu diperiksa."),
            ("Metode validasi", "Jelaskan cara menguji hipotesis dan memeriksa kualitas sumber."),
            ("Temuan terverifikasi", "Belum tersedia: runtime lokal ini tidak melakukan pencarian web atau membaca sumber eksternal."),
            ("Rekomendasi sementara", "Tunda kesimpulan pasar sampai data dan sumber diverifikasi."),
        ],
    },
    "LOGOS": {
        "name": "AI Marketing Manager",
        "purpose": "Menyusun strategi dan brief pemasaran yang siap dikembangkan.",
        "sections": [
            ("Tujuan kampanye", "Turunkan instruksi menjadi tujuan kampanye yang terukur; target angka harus ditetapkan Archon."),
            ("Segmen dan positioning", "Rumuskan segmen dan proposisi nilai sebagai draft yang perlu divalidasi."),
            ("Pesan utama", "Susun pesan inti dan alasan memilih produk tanpa menambahkan klaim yang belum terbukti."),
            ("Channel mix", "Petakan kanal organik, paid, dan CRM; belum ada aktivasi kanal."),
            ("Rencana eksperimen", "Buat hipotesis, variasi materi, metrik, dan kriteria evaluasi."),
            ("Dependensi", "Memerlukan hasil riset Ereuna, analisis Nami, dan batas anggaran yang disetujui Archon."),
        ],
    },
    "NAMI": {
        "name": "Digital Marketing Manager",
        "purpose": "Menyusun analisis kerangka kanal digital dan pengukuran.",
        "sections": [
            ("Peta kanal", "Petakan SEO, SEM, AEO, GEO, media sosial, dan landing page sesuai tujuan."),
            ("Search intent", "Kelompokkan intent informasi, komersial, dan transaksional yang perlu diteliti."),
            ("Rencana SEO/AEO/GEO", "Susun topik, struktur jawaban, entitas, dan kebutuhan bukti."),
            ("Rencana paid media", "Siapkan rancangan targeting, funnel, dan metrik; tidak membuat atau mengubah iklan."),
            ("Measurement plan", "Definisikan event, UTM, lead qualification, CPL, CAC, dan ROAS yang perlu diukur."),
            ("Data yang belum tersedia", "Akun iklan, keyword metrics, analytics, budget, dan data konversi belum terhubung."),
        ],
    },
    "EIKONA": {
        "name": "Social Media Manager",
        "purpose": "Menyusun kalender dan rancangan konten sosial.",
        "sections": [
            ("Pilar konten", "Edukasi, kepercayaan, pengalaman perjalanan, layanan Muslim-friendly, dan penawaran."),
            ("Format", "Reels, carousel, story, dan konten tanya-jawab."),
            ("Kalender draft", "Susun urutan konten; tanggal dan frekuensi final perlu persetujuan."),
            ("Brief kreatif", "Tentukan hook, pesan, visual, CTA, dan kebutuhan aset."),
            ("KPI", "Reach, saves, shares, engagement, qualified inquiries, dan leads."),
            ("Batas eksekusi", "Tidak ada posting, scheduling, DM, atau customer messaging dari runtime ini."),
        ],
    },
    "BAYAN": {
        "name": "Content Strategist",
        "purpose": "Menyusun konsep, outline, dan copy draft.",
        "sections": [
            ("Content angle", "Tentukan sudut pandang konten berdasarkan kebutuhan audiens."),
            ("Hook", "Buat pembuka yang relevan tanpa klaim berlebihan."),
            ("Outline", "Susun alur edukasi, bukti, manfaat, dan ajakan bertindak."),
            ("Draft copy", "Buat naskah awal yang perlu pemeriksaan fakta dan brand review."),
            ("Fakta yang perlu diverifikasi", "Harga, jadwal, fasilitas, hotel, maskapai, kuota, dan ketentuan produk harus mengacu data resmi."),
            ("Status", "Draft internal; belum disetujui untuk publikasi."),
        ],
    },
    "NIBRAS": {
        "name": "Quality Control",
        "purpose": "Memeriksa mutu, risiko, akurasi, dan kepatuhan.",
        "sections": [
            ("Pemeriksaan klaim", "Identifikasi klaim yang belum memiliki bukti."),
            ("Konsistensi", "Periksa konsistensi nama produk, target, pesan, tanggal, dan harga."),
            ("Risiko", "Catat risiko reputasi, operasional, privasi, dan kepatuhan."),
            ("Kelengkapan bukti", "Tandai sumber, data, dan approval yang belum tersedia."),
            ("Status QC", "Pemeriksaan awal berbasis dokumen yang tersedia; bukan verifikasi fakta eksternal."),
            ("Rekomendasi", "Tahan publikasi dan aktivasi sampai bukti serta persetujuan Archon lengkap."),
        ],
    },
    "RIFQ": {
        "name": "Customer Experience",
        "purpose": "Menyusun alur layanan dan komunikasi pelanggan.",
        "sections": [
            ("Kebutuhan pelanggan", "Identifikasi pertanyaan dan hambatan pelanggan."),
            ("Customer journey", "Petakan tahap inquiry, edukasi, pertimbangan, booking, dan pascatransaksi."),
            ("Draft FAQ", "Buat pertanyaan dan jawaban yang harus diisi dari data resmi."),
            ("Service escalation", "Tentukan kondisi eskalasi kepada staf manusia."),
            ("Batas tindakan", "Tidak mengirim pesan atau mengubah data pelanggan."),
        ],
    },
    "MIZAN": {
        "name": "Finance & Administration",
        "purpose": "Menyusun analisis dan kebutuhan pelaporan administratif.",
        "sections": [
            ("Ruang lingkup", "Analisis dan pelaporan saja."),
            ("Data yang dibutuhkan", "Anggaran, realisasi, biaya, pendapatan, dan periode laporan dari sumber resmi."),
            ("Kerangka analisis", "Susun perbandingan rencana vs realisasi dan varians."),
            ("Kontrol", "Tandai transaksi tanpa bukti dan kebutuhan rekonsiliasi."),
            ("Larangan", "Tidak melakukan pembayaran, transfer, refund, pembelian, perubahan harga, atau persetujuan finansial."),
        ],
    },
    "PROODOS": {
        "name": "Sales & CRM",
        "purpose": "Menyusun kerangka pipeline dan kualifikasi prospek.",
        "sections": [
            ("Definisi lead", "Rumuskan kriteria lead baru, qualified, dan opportunity."),
            ("Kualifikasi", "Susun pertanyaan kebutuhan, waktu, jumlah peserta, dan kesiapan."),
            ("Pipeline", "Petakan tahap inquiry, qualified, proposal, follow-up, dan won/lost."),
            ("KPI", "Lead response time, qualification rate, conversion rate, dan pipeline value."),
            ("Batas tindakan", "Tidak mengirim follow-up, mengubah CRM, membuat booking final, atau menerima pembayaran."),
        ],
    },
    "TIBYAN": {
        "name": "Travel Operations",
        "purpose": "Menyusun checklist dan rencana operasional perjalanan.",
        "sections": [
            ("Ruang lingkup perjalanan", "Identifikasi tanggal, destinasi, peserta, dan layanan yang perlu dikonfirmasi."),
            ("Checklist operasional", "Dokumen, tiket, hotel, transportasi, konsumsi, jadwal, dan pendamping."),
            ("Risiko layanan", "Identifikasi koneksi perjalanan, aksesibilitas, perubahan jadwal, dan kebutuhan khusus."),
            ("Verifikasi", "Cocokkan semua rincian dengan kontrak dan data pemasok resmi."),
            ("Batas tindakan", "Tidak melakukan pemesanan, penerbitan tiket, pembayaran, atau perubahan itinerary resmi."),
        ],
    },
    "GENOSIS": {
        "name": "Business Intelligence",
        "purpose": "Menyusun kerangka analisis KPI dan laporan bisnis.",
        "sections": [
            ("Pertanyaan bisnis", "Rumuskan keputusan yang perlu didukung data."),
            ("KPI", "Tentukan definisi, grain, sumber, frekuensi, dan pemilik metrik."),
            ("Analisis", "Buat kerangka segmentasi, tren, funnel, dan varians."),
            ("Kualitas data", "Periksa freshness, missingness, duplikasi, dan konsistensi."),
            ("Batas kesimpulan", "Tidak membuat angka atau tren tanpa dataset sumber."),
        ],
    },
    "SOPHIA": {
        "name": "AI Managing Director",
        "purpose": "Mengkoordinasikan pekerjaan dan menyusun ringkasan manajemen.",
        "sections": [
            ("Tujuan", "Rangkum tujuan instruksi Archon."),
            ("Workstream", "Petakan pekerjaan, pemilik, dependensi, dan urutan."),
            ("Risiko dan dependensi", "Catat kebutuhan data, persetujuan, dan hambatan."),
            ("Keputusan yang dibutuhkan", "Daftarkan keputusan yang hanya boleh dibuat Archon."),
            ("Laporan", "Rangkum status, hasil, gap, dan rekomendasi."),
        ],
    },
    "ZAYYAN": {
        "name": "Graphic Designer",
        "purpose": "Menyusun design brief dan spesifikasi aset visual.",
        "sections": [
            ("Tujuan visual", "Rumuskan pesan dan hierarki informasi."),
            ("Konsep kreatif", "Tentukan gaya visual, komposisi, dan referensi yang dibutuhkan."),
            ("Spesifikasi", "Tentukan format, rasio, resolusi, warna, dan tipografi."),
            ("Aset", "Daftarkan foto, logo, peta, ikon, dan materi resmi yang diperlukan."),
            ("Review", "Pastikan identitas brand dan klaim produk diperiksa sebelum publikasi."),
        ],
    },
    "SIRAJ": {
        "name": "Video Producer",
        "purpose": "Menyusun konsep produksi dan storyboard video.",
        "sections": [
            ("Tujuan video", "Rumuskan pesan, audiens, dan platform."),
            ("Konsep", "Tentukan format, durasi, tone, dan pendekatan visual."),
            ("Storyboard", "Susun urutan scene, visual, voice-over, dan teks."),
            ("Kebutuhan produksi", "Daftarkan footage, musik berlisensi, talent, dan aset."),
            ("Review", "Belum melakukan rendering, publikasi, atau pembelian aset."),
        ],
    },
}

def _safe_text(value):
    return " ".join(str(value or "").split())

def execute_agent_task(task):
    """Create a role-specific, source-honest work artifact without an LLM or external access."""
    code = str(task.get("assigned_agent") or task.get("requested_agent") or "").upper()
    profile = ROLE_OUTPUTS.get(code)
    if not profile:
        raise ValueError(f"Tidak ada execution profile untuk agent {code!r}.")

    instruction = _safe_text(task.get("description"))
    title = _safe_text(task.get("title"))
    sections = []
    for heading, guidance in profile["sections"]:
        sections.append({
            "heading": heading,
            "content": guidance,
        })

    created_at = datetime.now(timezone.utc).isoformat()
    artifact = {
        "artifact_type": "structured_work_draft",
        "engine_version": ENGINE_VERSION,
        "agent_code": code,
        "agent_name": profile["name"],
        "task_title": title,
        "task_instruction": instruction,
        "purpose": profile["purpose"],
        "sections": sections,
        "evidence_status": "not_verified_external_sources_unavailable",
        "execution_mode": "local_rules_template",
        "requires_human_review": True,
        "created_at": created_at,
        "limitations": [
            "No LLM reasoning or model/API call",
            "No web research or external source retrieval",
            "No database or file persistence",
            "No publishing, customer messaging, financial, booking, or external action",
            "This is a structured work draft, not a verified factual report",
        ],
    }
    return artifact
