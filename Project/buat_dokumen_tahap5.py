# -*- coding: utf-8 -*-
"""Membuat dokumen Tahap 5 - Finalisasi, Dokumentasi, dan Presentasi."""

from docx import Document
from docx.shared import Pt

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)

def par(teks, bold=False, italic=False):
    p = doc.add_paragraph()
    r = p.add_run(teks)
    r.bold = bold
    r.italic = italic
    return p

def tabel(header, baris):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = 'Light Grid Accent 1'
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = h
        for p in c.paragraphs:
            for r in p.runs:
                r.bold = True
    for row in baris:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    doc.add_paragraph()
    return t

# ============================================================
# BAGIAN A - LAPORAN PROYEK AKHIR
# ============================================================
doc.add_heading('Tahap 5 - Finalisasi, Dokumentasi, dan Presentasi Proyek', level=0)
p = doc.add_paragraph()
r = p.add_run('Laporan Proyek Akhir & Bahan Presentasi - Prototipe Sistem Akademik Kampus (KampusKu)')
r.italic = True
par('Anggota: Ryan Athallah Subekti (240605110150); Muhammad Ainul Yakhin (240605110346); '
    'Imam Abdul Hakim (240605110125) - Kelompok B2, Mobile Programming')

doc.add_heading('BAGIAN A. LAPORAN PROYEK AKHIR', level=1)

# 1. Latar belakang
doc.add_heading('1. Latar Belakang dan Permasalahan', level=2)
par('Mahasiswa membutuhkan informasi akademik - jadwal, KRS, nilai, dan presensi - yang '
    'cepat diakses kapan saja. Aplikasi sekelas sering bergantung penuh pada koneksi server '
    'sehingga mahasiswa tidak dapat melihat jadwal atau mengisi KRS ketika jaringan kampus '
    'lemah atau sedang gangguan. Proyek ini mengangkat permasalahan tersebut menjadi judul: '
    '"Prototipe Sistem Akademik Kampus Flutter dengan Arsitektur Offline-First dan Evaluasi '
    'Konsistensi Sinkronisasi".')
par('Permasalahan spesifik yang dijawab: (1) bagaimana aplikasi akademik tetap berfungsi '
    'penuh tanpa koneksi; (2) bagaimana data yang dibuat saat offline tetap konsisten ketika '
    'koneksi pulih; (3) seberapa andal alur inti aplikasi pada kondisi kegagalan jaringan.')

# 2. Tujuan
doc.add_heading('2. Tujuan Pengembangan', level=2)
par('Membangun prototipe aplikasi sistem akademik cross-platform berbasis Flutter yang '
    'mengutamakan ketersediaan data secara lokal (offline-first), memuat seluruh fungsi '
    'akademik inti mahasiswa, dan menyertakan pengujian terdokumentasi sebagai evaluasi '
    'keandalan sinkronisasi antara data lokal dan backend.')

# 3. Sasaran pengguna & kebutuhan
doc.add_heading('3. Identifikasi Pengguna dan Kebutuhan', level=2)
tabel(
    ['Aspek', 'Hasil identifikasi'],
    [
        ['Sasaran pengguna', 'Mahasiswa aktif semester berjalan (utama); dosen/wali kelas '
         'sebagai pengguna tidak langsung (nilai & presensi).'],
        ['Kebutuhan fungsional', 'Login; melihat ringkasan akademik; melihat jadwal + filter '
         'hari; mengisi KRS dengan batas 24 SKS dan cek bentrok; melihat nilai & IPK; melihat '
         'riwayat presensi; profil & logout.'],
        ['Kebutuhan nonfungsional', 'Tetap berfungsi tanpa jaringan (fallback lokal, timeout '
         '4 detik); respons < 1 detik pada operasi lokal; tampilan konsisten (Material 3); '
         'masukan tervalidasi; data KRS bertahan antar sesi.'],
        ['Fitur utama', 'Enam layar inti + mode prototipe autentikasi lokal + pesan galat '
         'yang spesifik (kuota / bentrok / duplikat).'],
        ['Solusi yang ditawarkan', 'Aplikasi Flutter satu basis kode (Android, iOS, web, '
         'desktop) dengan lapisan layanan ganda: HTTP ke backend, fallback otomatis ke data '
         'lokal - dasar perilaku offline-first.'],
    ],
)

# 4. Rancangan
doc.add_heading('4. Rancangan Sistem (ringkasan Tahap 2)', level=2)
par('Alur aplikasi: Login -> Dashboard 5 tab (Beranda, Jadwal, KRS, Nilai, Profil); Beranda '
    'memuat pintasan ke KRS, Jadwal, Nilai, Profil, dan Riwayat Presensi. Navigasi memakai '
    'BottomNavigationBar + IndexedStack agar tiap tab mempertahankan state.')
par('Struktur data: MataKuliahModel (kode, nama, SKS, hari, jam, ruangan, dosen), UserModel, '
    'NilaiModel, PresensiModel. Penyimpanan KRS via shared_preferences. Aturan bisnis '
    'terpusat pada KrsService; utilitas waktu murni pada utils/waktu.dart.')

# 5. Implementasi
doc.add_heading('5. Implementasi Flutter', level=2)
par('Implementasi memakai Dart/Flutter dengan pemisahan lapisan: screens/ (antarmuka), '
    'services/ (api_service, krs_service), data/ (sumber data lokal), models/ (model data), '
    'utils/ (konstanta & utilitas waktu), widgets/ (komponen ulang). Navigasi antarhalaman '
    'memakai Navigator MaterialPageRoute dan BottomNavigationBar; masukan pengguna divalidasi '
    'pada form login dan pada aturan KRS; pengelolaan data memakai shared_preferences dengan '
    'fallback data lokal pada ApiService. Kode sumber berada pada repositori Git proyek '
    'kelompok (tautan pada berkas README / repositori kelompok).')

# 6. Pengujian
doc.add_heading('6. Hasil Pengujian (ringkasan Tahap 4)', level=2)
tabel(
    ['Metrik', 'Hasil'],
    [
        ['flutter analyze', 'No issues found (0 error/warning/info)'],
        ['flutter test', '43 dari 43 kasus lulus (100%)'],
        ['Cakupan kasus', '18 unit (waktu + aturan KRS), 8 widget alur inti, '
         '7 widget integrasi lintas fitur'],
        ['Bug ditemukan & didokumentasikan', '5 (B01-B05): layar presensi tak terjangkau, '
         'status Sakit tanpa warna/ikon, 13 lint, 2 menu placeholder, ketergantungan backend'],
        ['Bug diperbaiki', '3 (B01, B02, B03); B04-B05 didokumentasikan sebagai batas klaim'],
        ['Pengujian pengguna', 'Formulir P01-P08 tersedia pada dokumen Tahap 4 bagian 6 '
         '(diisi saat sesi uji pengguna berlangsung)'],
    ],
)
par('Kondisi kesalahan yang diuji: kredensial salah, form kosong, melebihi 24 SKS, bentrok '
    'jadwal, duplikat, hari tanpa kelas, backend tidak terjangkau (timeout 4 detik), dan '
    'logout dibatalkan/dikonfirmasi.')

# 7. Error/failure analysis
doc.add_heading('7. Analisis Kegagalan dan Keterbatasan', level=2)
tabel(
    ['Kegagalan', 'Dampak', 'Penanganan'],
    [
        ['Backend tidak terjangkau / timeout 4 detik', 'Data tidak dapat disegarkan dari server',
         'Fallback otomatis ke data lokal; seluruh layar tetap terisi (by design, mode prototipe)'],
        ['Login dengan kredensial salah', 'Login ditolak', 'SnackBar galat; tidak ada '
         'penyamaran berhasil; pesan menyebut kredensial mode prototipe'],
        ['Pengisian KRS melanggar aturan', 'Penambahan ditolak', 'Banner pesan spesifik: sisa '
         'kuota (mis. "0 SKS") atau nama mata kuliah penyebab bentrok; divalidasi ulang saat simpan'],
        ['Pintasan presensi tidak ditemukan pengguna', 'Fitur tersembunyi (bug B01)',
         'Diperbaiki: seksi "Kehadiran" di beranda dengan persentase kehadiran'],
        ['Build APK gagal pada Windows', 'Kotlin incremental cache error pada plugin '
         'shared_preferences_android', 'Diperbaiki: kotlin.incremental=false pada '
         'android/gradle.properties; build ulang berhasil'],
    ],
)
par('Keterbatasan (batas klaim): (1) pengujian berjalan dalam mode prototipe tanpa backend '
    'hidup, sehingga konsistensi sinkronisasi lintas perangkat belum dievaluasi terhadap '
    'server sungguhan; (2) data akademik adalah data prototipe semester 5, bukan data '
    'kampus; (3) menu Pengaturan dan Bantuan masih placeholder; (4) jumlah responden pengujian '
    'pengguna terbatas dan bersifat non-statistik; (5) uji coba perangkat terbatas pada '
    'platform yang tersedia di lingkungan pengembangan.')

# 8. Kesesuaian judul
doc.add_heading('8. Kesesuaian dengan Judul', level=2)
par('Prototipe dijalankan tanpa server namun seluruh fungsi tetap tersedia - inilah '
    'realisasi sisi offline-first. Evaluasi konsistensi sinkronisasi diwujudkan sebagai '
    'serangkaian kasus pengujian terdokumentasi (43 kasus, termasuk kondisi kegagalan '
    'jaringan dan validasi ulang saat penyimpanan) beserta analisis kegagalannya, '
    'sesuai kriteria selesai minimum: alur inti tanpa data palsu sebagai hasil riset, '
    'skenario uji terdokumentasi, hasil mencakup baseline, analisis kegagalan, dan '
    'keterbatasan.')

# 9. Kesimpulan
doc.add_heading('9. Kesimpulan dan Saran', level=2)
par('Prototipe KampusKu selesai memuat fungsi akademik inti mahasiswa dengan arsitektur '
    'layanan ganda (server-first, fallback lokal) yang menjaga ketersediaan saat jaringan '
    'hilang. Seluruh pemeriksaan statik bersih dan 43/43 kasus pengujian lulus; lima '
    'masalah didokumentasikan dan tiga di antaranya diperbaiki pada Tahap 4.')
par('Saran: (1) menghubungkan aplikasi ke backend sungguhan untuk mengevaluasi konsistensi '
    'sinkronisasi multi-perangkat sesuai Protokol Evaluasi (skenario offline concurrent edit, '
    'mid-sync failure, antrian operasi); (2) menambahkan strategi resolusi konflik eksplisit '
    '(mis. last-write-wins + antrian operasi); (3) mengisi menu Pengaturan/Bantuan; (4) '
    'uji kegunaan lintas perangkat Android fisik.')

# ============================================================
# BAGIAN B - BAHAN PRESENTASI
# ============================================================
doc.add_page_break()
doc.add_heading('BAGIAN B. BAHAN PRESENTASI', level=1)
par('Urutan slide berikut menampilkan hubungan masalah -> kebutuhan -> rancangan -> '
    'implementasi -> pengujian -> hasil, sesuai tuntutan presentasi Tahap 5. Setiap baris '
    'adalah satu slide berisi poin bicara.', italic=True)

tabel(
    ['No. slide', 'Judul slide', 'Isi / poin bicara'],
    [
        ['1', 'Judul & tim', 'Judul proyek, nama + NIM 3 anggota, mata kuliah Mobile '
         'Programming, target jurnal JIP (cadangan JATISI).'],
        ['2', 'Masalah', 'Aplikasi akademik bergantung pada jaringan; mahasiswa butuh '
         'informasi saat jaringan kampus lemah. Tiga pertanyaan penelitian (ringkas).'],
        ['3', 'Tujuan & sasaran pengguna', 'Tujuan proyek; pengguna utama mahasiswa; '
         'kebutuhan fungsional & nonfungsional (ringkas 1 slide).'],
        ['4', 'Solusi yang ditawarkan', 'KampusKu: satu basis kode Flutter; server-first '
         'dengan fallback lokal (offline-first); pesan galat spesifik.'],
        ['5', 'Rancangan', 'Diagram alir Login -> 5 tab; struktur data (MataKuliah, User, '
         'Nilai, Presensi); aturan KRS terpusat di KrsService. Tunjukkan wireframe Tahap 2 '
         'dibanding layar final (side-by-side).'],
        ['6', 'Implementasi Flutter', 'Peta direktori lib/; pemisahan lapisan; state '
         'lokal + IndexedStack; shared_preferences; lapisan ApiService dengan timeout 4 dtk.'],
        ['7', 'Demo langsung', 'Login mode prototipe -> beranda -> filter jadwal -> isi KRS '
         'sampai 24 SKS (tampilkan pesan galat kuota & bentrok) -> nilai -> presensi -> '
         'logout. (Skenario demo 2-3 menit; pasang APK dari build final.)'],
        ['8', 'Pengujian', 'flutter analyze bersih; 43/43 kasus lulus (18 unit, 16 widget, '
         '9 integrasi - sebutkan kelompoknya); tabel hasil pada dokumen Tahap 4.'],
        ['9', 'Analisis kegagalan', '5 bug (B01-B05), 3 diperbaiki - tunjukkan perbaikan '
         'pintasan presensi & warna status; kondisi kesalahan yang ditangani (timeout, '
         'validasi KRS, form login).'],
        ['10', 'Keterbatasan & karya lanjut', 'Mode prototipe tanpa backend hidup; data '
         'prototipe; menu placeholder; saran: backend nyata + evaluasi konsistensi '
         'sinkronisasi multi-perangkat sesuai Protokol Evaluasi.'],
        ['11', 'Penutup', 'Rekap: masalah -> solusi -> bukti pengujian; tautan repositori; '
         'Q&A.'],
    ],
)

doc.add_heading('Naskah video demonstrasi (3-5 menit)', level=2)
tabel(
    ['Durasi', 'Adegan', 'Narasi singkat'],
    [
        ['0:00-0:20', 'Boot splash & layar login', 'Perkenalkan judul dan tim; sebutkan '
         'mode prototipe tanpa server.'],
        ['0:20-0:50', 'Login + beranda', 'Masukkan kredensial demo; tunjukkan ringkasan SKS '
         'dan menu; jelaskan sumber data lokal saat server tidak ada.'],
        ['0:50-1:30', 'Jadwal & filter hari', 'Tunjukkan chip filter dan kondisi kosong '
         '(Sabtu).'],
        ['1:30-2:30', 'Isi KRS', 'Centang matkul sampai batas 24 SKS; picu pesan galat kuota; '
         'picu bentrok jadwal; simpan; buka beranda - ringkasan ikut berubah.'],
        ['2:30-3:10', 'Nilai & presensi', 'Buka nilai, tunjukkan IPK dan rincian per matkul; '
         'buka riwayat presensi dari pintasan Kehadiran.'],
        ['3:10-3:40', 'Logout & penutup', 'Konfirmasi logout kembali ke login; tutup dengan '
         'rekap hasil pengujian 43/43 dan keterbatasan.'],
    ],
)

out = 'Project/Tahap 5 - Finalisasi, Dokumentasi, dan Presentasi - Prototipe Sistem Akademik Kampus.docx'
doc.save(out)
print('OK', out)
