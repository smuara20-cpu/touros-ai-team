# TOUROS Virtual HQ Runtime Bridge v1

## Isi
- `runtime_sim/app.py` — menambahkan CORS terbatas untuk development lokal agar halaman `file://` dapat membaca API runtime.
- `apps/virtual-hq/index.html` — Virtual HQ yang membaca `/health`, `/tasks`, dan `/events` dari runtime lokal setiap 2 detik. Avatar bergerak sesuai status agent dan feed menampilkan event terbaru.

## Batasan keamanan
- SIMULASI LOKAL SAJA. CORS `*` tanpa credentials hanya boleh dipakai pada host loopback `127.0.0.1`. Jangan expose port 8091 ke LAN/VPS/internet.
- Bridge bersifat read-only. Tidak menyetujui proposal, tidak mengirim pesan, tidak mempublikasikan konten, tidak menulis database, dan tidak menjalankan transaksi.
- Hasil agent tetap draft lokal berbasis aturan, bukan hasil model AI atau riset eksternal.
- Approval API runtime yang ada belum membuktikan identitas Archon secara kriptografis; jangan gunakan sebagai approval produksi.

## Instalasi aman
1. Tutup tab Virtual HQ. Hentikan server runtime dengan `Ctrl+C` pada terminal yang menjalankan Uvicorn.
2. Backup file lokal: `Copy-Item .\runtime_sim\app.py .\runtime_sim\app.py.pre_vhq_bridge.bak` dan `Copy-Item .\apps\virtual-hq\index.html .\apps\virtual-hq\index.html.pre_vhq_bridge.bak`.
3. Salin `runtime_sim/app.py` dari paket ini ke `D:\Flutter\touros-ai-team\runtime_sim\app.py`.
4. Salin `apps/virtual-hq/index.html` ke `D:\Flutter\touros-ai-team\apps\virtual-hq\index.html`.
5. Jalankan kembali: `Set-Location D:\Flutter\touros-ai-team; .\.venv\Scripts\python.exe -m uvicorn runtime_sim.app:app --host 127.0.0.1 --port 8091`.
6. Buka `apps\virtual-hq\index.html` di browser. Label atas harus menunjukkan `Runtime: tersambung · SIMULASI`.
7. Jika tidak tersambung, pastikan server berjalan pada port 8091 dan buka DevTools Console untuk melihat error CORS/network. Jangan ubah host menjadi `0.0.0.0`.

## Uji gerakan
Buat proposal dan approve di PowerShell seperti workflow lokal yang sudah diuji. Setelah task masuk, Virtual HQ akan membaca status dan menggerakkan avatar: `in_progress` ke area kerja, `review` ke meja review, `blocked` ke area perhatian.
