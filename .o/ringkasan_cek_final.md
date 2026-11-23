# Ringkasan pemeriksaan akhir proyek KampusKu

## Status dokumen

### Tahap 1
- File: `Project/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus.docx`
- `cek_tahap1_docx.py` exit 0
- Semua luaran lulus (judul, latar belakang, tujuan, identifikasi pengguna, FR, NFR, fitur utama, deskripsi solusi)
- 12 FR unik, 10 NFR unik, 8 fitur utama, tabel 1–7 berurutan, footer field PAGE, format Times New Roman 12pt/1.15/margin 3-3-2.5-2.5 cm
- Halaman: Letter (21,59 × 27,94 cm) — **masih Letter** (Tahap 1 tidak memerlukan A4 dalam cakupan saat ini; perbaikan serupa tidak dijalankan karena tidak ada gambar 16 cm)

### Tahap 2
- File: `Project/Tahap 2 - Perancangan Sistem dan Antarmuka - Prototype Sistem Akademik Kampus.docx`
- `cek_tahap2_docx.py` exit 0
- 18 inline shape, 18 media, 7 luaran wajib, keterangan Tabel 1–15 / Gambar 1–8 / Wireframe 1–5 / Purwarupa 1–5 berurutan & dirujuk silang, UC-01…UC-13, FR-01…FR-12, 6 entitas, 5 halaman
- **Ukuran halaman**: A4 (21,001 × 29,700 cm) — **sudah diperbaiki dari Letter**
- **Lebar gambar**: maks 15,000 cm, semua ≤ 15,0 cm — **sudah diperbaiki (dulu ada 2 gambar 16 cm)**

## Tindakan yang dijalankan
1. Pemeriksaan mandiri: ukuran halaman T2 masih Letter, 2 gambar (use_case.png & erd.png) 16 cm > batas area teks 15 cm.
2. Patch langsung pada `word/document.xml` di dalam zip DOCX T2:
   - `pgSz` 12240×15840 twip → 11906×16838 twip (A4).
   - Semua `<a:ext cx>` dengan nilai >15 cm → dibatasi 15,0 cm (15,0×360000 = 5400000).
   - 2 tag anomali `cx="5400000.0"` diperbaiki jadi `cx="5400000"`.
3. Verifikasi ulang: 18 shape kembali (tidak ada yang hilang), semua ≤ 15,0 cm, halaman A4, dokumen well-formed.
4. Jalankan `cek_tahap2_docx.py` → exit 0 (tetap lulus, tidak ada gambar yang rusak).
5. Jalankan `cek_tahap1_docx.py` → exit 0 (tidak disentuh).
6. Hapus skrip `perbaiki_a4_dan_lebar_gambar.py` (sudah tidak dipakai: generator sudah berisi lebar 15,0; patch dilakukan langsung pada dokumen final).
7. Tulis `cek_final_projek.py` + `ringkasan_cek_final.md` sebagai catatan final.

## Limitations (cacat yang tidak bisa diverifikasi)
- Tidak ada Microsoft Word / LibreOffice di mesin ini → **tidak bisa verifikasi tampilan visual nyata**: pemenggalan halaman, apakah gambar benar-benar tidak menabrak margin kanan, penempatan heading, atau lay-out kolom setelah perubahan ukuran halaman. Ini dilaporkan sebagai limitation, bukan passes.
- `perbaiki_a4_dan_lebar_gambar.py` tidak dijalankan sesuai rencana awal karena generator sudah mengandung `15.0`; patch dilakukan langsung pada dokumen final. Hasil patch divalidasi dengan pemeriksaan mandiri dokumen (jumlah shape, nilai cx/cy, ukuran halaman) dan verifier resmi yang masih exit 0.

## Files final
- `Project/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus.docx`
- `Project/Tahap 2 - Perancangan Sistem dan Antarmuka - Prototype Sistem Akademik Kampus.docx`
- `cek_final_projek.py` (skrip verifikasi akhir, opsional)
- `ringkasan_cek_final.md` (catatan ini)
