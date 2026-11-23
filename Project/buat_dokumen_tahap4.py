# -*- coding: utf-8 -*-
"""Membuat dokumen Tahap 4 - Integrasi, Pengujian, dan Penyempurnahan."""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Gaya dasar
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)

def judul(teks, level=1):
    h = doc.add_heading(teks, level=level)
    return h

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
        cell = t.rows[0].cells[i]
        cell.text = h
        for par_ in cell.paragraphs:
            for run in par_.runs:
                run.bold = True
    for row in baris:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    doc.add_paragraph()
    return t

# ============================================================
# JUDUL
# ============================================================
j = doc.add_heading('Tahap 4 - Integrasi, Pengujian, dan Penyempurnaan', level=0)
p = doc.add_paragraph()
r = p.add_run('Prototipe Sistem Akademik Kampus (KampusKu) - Mobile Programming')
r.italic = True
par('Anggota: Ryan Athallah Subekti (240605110150); Muhammad Ainul Yakhin (240605110346); '
    'Imam Abdul Hakim (240605110125) - Kelompok B2')

# ============================================================
# 1. RINGKASAN TAHAP
# ============================================================
judul('1. Ringkasan Pekerjaan Tahap 4', 1)
par('Tahap 4 memintegrasi seluruh fitur yang dibangun pada Tahap 3 (login, beranda, jadwal, '
    'KRS, nilai, profil, presensi), menguji aplikasi terhadap fungsi, navigasi, masukan pengguna, '
    'pengelolaan data, tampilan, dan kondisi kesalahan, lalu memperbaiki setiap masalah yang '
    'ditemukan. Pengujian dilakukan pada dua lapis: pengujian otomatis (unit test dan widget test '
    'Flutter, dijalankan berulang sebagai bagian siklus perbaikan) dan pengujian manual '
    'terhadap calon pengguna yang hasilnya diisi pada formulir di bagian 6.')

# ============================================================
# 2. LINGKUP DAN HASIL PENGUJIAN OTOMATIS
# ============================================================
judul('2. Skenario dan Kasus Pengujian Otomatis', 1)
par('Seluruh kasus di bawah dijalankan oleh perintah flutter test dan flutter analyze pada '
    'Flutter 3.47.2 / Dart 3.13.2. Status pada tabel adalah hasil eksekusi nyata.')

judul('2.1 Ikhtisar hasil', 2)
tabel(
    ['Pemeriksaan', 'Perintah', 'Hasil akhir'],
    [
        ['Statik (lint + error)', 'flutter analyze', 'No issues found (0 error, 0 warning, 0 info)'],
        ['Unit test aturan KRS & waktu', 'flutter test test/krs_service_test.dart', 'Lulus seluruhnya'],
        ['Widget test alur inti', 'flutter test test/widget_test.dart', 'Lulus seluruhnya'],
        ['Widget test integrasi Tahap 4', 'flutter test test/tahap4_pengujian_test.dart', 'Lulus seluruhnya'],
        ['Total kasus pengujian', 'flutter test', '43 dari 43 kasus lulus (100%)'],
    ],
)

judul('2.2 Kasus pengujian unit - aturan KRS dan utilitas waktu', 2)
tabel(
    ['ID', 'Kasus', 'Langkah / stimulan', 'Hasil yang diharapkan', 'Status'],
    [
        ['U01', 'menitDariJam mengubah HH:MM', '08:00, 08:30, 23:59', '480, 510, 1439 menit', 'Lulus'],
        ['U02', 'menitDariJam menolak format sah', '8; 08:60; 24:00; ab:cd; (kosong)', 'FormatException', 'Lulus'],
        ['U03', 'Rentang tumpang tindih dianggap bentrok', '08:00-10:00 vs 09:00-11:00 (dan kebalikannya)', 'bentrok = true', 'Lulus'],
        ['U04', 'Kelas bersentuhan tidak bentrok', '08:00-10:00 vs 10:00-12:00', 'bentrok = false', 'Lulus'],
        ['U05', 'Rentang selesai sebelum mulai ditolak', '10:00-08:00', 'FormatException', 'Lulus'],
        ['U06', 'Bentrok antar mata kuliah', 'Hari sama + jam tumpang tindih', 'bentrok = true', 'Lulus'],
        ['U07', 'Hari berbeda, jam sama', 'Senin 08:00 vs Selasa 08:00', 'bentrok = false', 'Lulus'],
        ['U08', 'Validasi: KRS kosong boleh ditambah', 'dipilih = []', 'status = oke', 'Lulus'],
        ['U09', 'Validasi: melebihi batas 24 SKS', '8 matkul x 3 SKS lalu tambah lagi', 'status = melebihiBatasSks', 'Lulus'],
        ['U10', 'Validasi: tepat 24 SKS masih boleh', '7 matkul (21 SKS) + 1 matkul (3 SKS)', 'status = oke, total 24', 'Lulus'],
        ['U11', 'Validasi: bentrok jadwal', 'tambah X2 saat X1 terpilih', 'status = bentrokJadwal + penyebab', 'Lulus'],
        ['U12', 'Validasi: duplikat ditolak', 'tambah X1 saat X1 terpilih', 'status = sudahDipilih', 'Lulus'],
        ['U13', 'Validasi: kode tidak dikenal', 'kode TIDAK ADA', 'status = tidakDikenal', 'Lulus'],
        ['U14', 'Urutan prioritas: batas SKS sebelum bentrok', 'Kuota penuh + matkul bentrok', 'status = melebihiBatasSks', 'Lulus'],
        ['U15', 'Pesan galat informatif', 'Pesan kuota & pesan bentrok', 'Menyebut "24 SKS", "0 SKS", nama matkul', 'Lulus'],
        ['U16', 'totalSks menjumlahkan benar', '[], [X1], [X1,X2]', '0, 3, 6', 'Lulus'],
        ['U17', 'cariBentrok menemukan penyebab', 'cariBentrok(X2, [X1])', 'mengembalikan X1; null bila aman; abaikan diri sendiri', 'Lulus'],
        ['U18', 'Katalog nyata valid', 'katalogSemester5', 'Total > 24 SKS; kode unik; jam valid & selesai > mulai', 'Lulus'],
    ],
)

judul('2.3 Kasus pengujian widget - alur login dan KRS', 2)
tabel(
    ['ID', 'Kasus', 'Langkah / stimulan', 'Hasil yang diharapkan', 'Status'],
    [
        ['W01', 'Login kredensial demo berhasil', 'Isi NIM + sandi demo, ketuk MASUK', 'Beranda menampilkan sapaan & nama', 'Lulus'],
        ['W02', 'Login sandi salah ditolak', 'NIM benar, sandi salah', 'Tetap di layar login, tidak ada sapaan', 'Lulus'],
        ['W03', 'Validasi NIM kosong', 'Ketuk MASUK tanpa mengisi NIM', 'Muncul "NIM tidak boleh kosong"', 'Lulus'],
        ['W04', 'KRS menampilkan katalog mulai kosong', 'Buka tab KRS', 'Total 0, "Sisa kuota 24 SKS lagi", katalog tampil', 'Lulus'],
        ['W05', 'Memilih matkul menaikkan total SKS', 'Centang Pemrograman Mobile, lalu Basis Data Lanjut', 'Sisa kuota 21 -> 18 SKS', 'Lulus'],
        ['W06', 'Membatalkan centang mengembalikan kuota', 'Centang lalu batal centang matkul', 'Sisa kuota kembali 24 SKS', 'Lulus'],
        ['W07', 'Kelas bersentuhan tetap boleh dipilih', 'Pilih 08:00-10:00 lalu 10:15-12:15', 'Tidak ada pesan bentrok, sisa 18 SKS', 'Lulus'],
        ['W08', 'Simpan KRS menampilkan konfirmasi', 'Ketuk Simpan KRS', 'SnackBar "KRS tersimpan"', 'Lulus'],
    ],
)

judul('2.4 Kasus pengujian widget - integrasi lintas fitur (baru pada Tahap 4)', 2)
tabel(
    ['ID', 'Kasus', 'Langkah / stimulan', 'Hasil yang diharapkan', 'Status'],
    [
        ['I01', 'Navigasi kelima tab bottom bar', 'Beranda -> Jadwal -> KRS -> Nilai -> Profil -> Beranda', 'Setiap tab menampilkan layar dan judulnya', 'Lulus'],
        ['I02', 'Filter jadwal per hari', 'Pilih chip Selasa', 'Hanya kelas Selasa tampil; kelas Senin hilang', 'Lulus'],
        ['I03', 'Filter hari kosong', 'Pilih chip Sabtu (tanpa kelas)', 'Kondisi kosong "Tidak ada jadwal"', 'Lulus'],
        ['I04', 'Layar nilai lengkap', 'Buka tab Nilai, buka satu matkul', 'IPK, Total SKS: 33, Detail Nilai, komponen Tugas/UTS/UAS/Nilai Akhir', 'Lulus'],
        ['I05', 'Konfirmasi logout - batal', 'Profil -> KELUAR -> Batal', 'Dialog hilang, tetap di Profil', 'Lulus'],
        ['I06', 'Konfirmasi logout - ya', 'Profil -> KELUAR -> Keluar', 'Kembali ke layar login mode prototipe', 'Lulus'],
        ['I07', 'Pintasan presensi dari beranda (integrasi baru)', 'Beranda -> Riwayat Presensi', 'Layar Riwayat Presensi terbuka berisi riwayat 2 pekan', 'Lulus'],
    ],
)

# ============================================================
# 3. DAFTAR KESALAHAN
# ============================================================
judul('3. Daftar Kesalahan yang Ditemukan', 1)
par('Masalah berikut ditemukan selama pengujian Tahap 4 melalui pemeriksaan statik, '
    'penelusuran navigasi, dan pembacaan hasil uji.')
tabel(
    ['ID', 'Kesalahan', 'Kategori', 'Ditemukan pada', 'Tingkat'],
    [
        ['B01', 'Layar PresensiScreen tidak pernah dapat dibuka dari UI mana pun '
                '(tidak diimpor layar lain, tidak ada tombol/menu). Fitur riwayat presensi '
                'tersembunyi.', 'Integrasi / fungsi', 'Penelusuran navigasi Tahap 4', 'Tinggi'],
        ['B02', 'Status presensi "Sakit" pada data lokal tidak memiliki warna dan ikon '
                'khusus, sehingga tampil abu-abu dengan ikon tanda tanya (ikon bawaan '
                'default).', 'Tampilan', 'Kasus I07 / pembacaan data presensiLokal', 'Rendah'],
        ['B03', '13 temuan analyzer (info-level): konstanta konstruksi tanpa const di 5 '
                'berkas dan 1 komentar dokumen perpustakaan menggantung (waktu.dart).',
         'Kualitas kode', 'flutter analyze', 'Rendah'],
        ['B04', 'Menu "Pengaturan" dan "Bantuan" pada Profil memiliki handler kosong '
                '(onTap: () {}) - tidak melakukan apa pun ketika diketuk.',
         'Fungsi', 'Penelusuran menu profil', 'Rendah (didokumentasikan sebagai batas klaim)'],
        ['B05', 'backend pada AppConstants.baseUrl (192.168.1.100:8000) tidak tersedia '
                'pada lingkungan pengujian; seluruh layar memakai data lokal fallback '
                'dengan timeout 4 detik.', 'Kondisi kesalahan / lingkungan',
         'Pengujian tanpa server', 'Diketahui - perilaku by design (mode prototipe)'],
    ],
)

# ============================================================
# 4. DOKUMENTASI PERBAIKAN
# ============================================================
judul('4. Dokumentasi Perbaikan', 1)
tabel(
    ['ID', 'Perbaikan yang dilakukan', 'Berkas yang diubah', 'Verifikasi'],
    [
        ['B01', 'Menambahkan pintasan "Riwayat Presensi" pada bagian beranda: kartu '
                'menampilkan persentase kehadiran (hitungKehadiran) dan membuka '
                'PresensiScreen ketika diketuk. Beranda kini memuat data_lokal.dart '
                'dan presensi_screen.dart.',
         'lib/screens/dashboard_screen.dart',
         'Widget test I07; seluruh test ulang lulus'],
        ['B02', "Menambahkan case 'sakit' pada _getStatusColor (ungu) dan _getStatusIcon "
                '(Icons.medical_services) sehingga status Sakit tampil konsisten dengan '
                'status lain.', 'lib/screens/presensi_screen.dart',
         'Widget test I07; flutter analyze bersih'],
        ['B03', 'Perbaikan otomatis dart fix --apply: 9 perbaikan pada 5 berkas '
                '(prefer_const_constructors, prefer_const_literals, '
                'dangling_library_doc_comments).', 'dashboard, krs, login, profil, waktu',
         'flutter analyze: No issues found'],
        ['B04', 'Tidak diubah: menu Pengaturan/Bantuan didokumentasikan sebagai batas '
                'karena di luar cakupan fungsi utama prototipe (lihat bagian 7).',
         '-', 'Didokumentasikan'],
        ['B05', 'Tidak diubah: fallback data lokal dengan timeout 4 detik adalah perilaku '
                'yang direncanakan untuk prototipe tanpa backend (lihat bagian 7).', '-',
         'Pengujian kondisi tanpa server: aplikasi tetap berjalan penuh'],
    ],
)

# ============================================================
# 5. PENYEMPURNAAN TAMPILAN & UX
# ============================================================
judul('5. Penyempurnaan Antarmuka dan Pengalaman Pengguna', 1)
par('a. Beranda mendapat seksi "Kehadiran" baru sehingga riwayat presensi berjarak satu '
    'ketukan dari layar utama, bukan fitur tersembunyi.')
par('b. Konsistensi warna status presensi: Hadir (hijau), Terlambat (oranye), Alpha (merah), '
    'Izin (biru), Sakit (ungu) - setiap status kini punya pasangan warna dan ikon yang selaras.')
par('c. Seluruh layar melewati pemeriksaan statik tanpa temuan, sehingga tidak ada peringatan '
    'performa konstruksi widget yang tersisa.')

# ============================================================
# 6. PENGUJIAN PENGGUNA
# ============================================================
judul('6. Hasil Pengujian Pengguna (Calon Pengguna)', 1)
par('Pengujian ini dijalankan pada calon pengguna dengan memasang APK kandidat pada perangkat '
    'Android. Isi kolom "Hasil" pada saat pengujian berlangsung; kolom kosong berarti belum '
    'dijalankan. Minimal 3 responden per kasus.', italic=True)
tabel(
    ['ID', 'Skenario pengguna', 'Yang dinilai', 'Hasil (responden 1/2/3)', 'Catatan'],
    [
        ['P01', 'Masuk dengan kredensial mode prototipe', 'Keberhasilan login, kejelasan petunjuk kredensial', '', ''],
        ['P02', 'Melihat ringkasan akademik di beranda', 'Keterbacaan kartu SKS & sapaan', '', ''],
        ['P03', 'Membuka jadwal dan menyaring per hari', 'Kemudahan memahami chip filter', '', ''],
        ['P04', 'Mengisi KRS sampai batas 24 SKS', 'Kejelasan pesan galat kuota & bentrok', '', ''],
        ['P05', 'Melihat nilai dan IPK', 'Kejelasan komponen nilai per matkul', '', ''],
        ['P06', 'Melihat riwayat presensi dari beranda', 'Kemudahan menemukan menu presensi', '', ''],
        ['P07', 'Keluar dari aplikasi (logout)', 'Kejelasan dialog konfirmasi', '', ''],
        ['P08', 'Keseluruhan (SUS singkat 1-5)', 'Kemudahan penggunaan global', '', ''],
    ],
)

# ============================================================
# 7. BATAS KLAIM
# ============================================================
judul('7. Batas Klaim dan Kondisi Pengujian', 1)
par('Perangkat dan versi: diuji pada emulator/perangkat Android dengan Flutter 3.47.2 '
    '(Dart 3.13.2); pengujian otomatis berjalan pada default test surface 800x600.')
par('Jumlah responden pengujian pengguna: diisi setelah sesi berlangsung (rencana minimal 3 '
    'orang, anggota kelompok dan/atau mahasiswa sekelas, sukarela).')
par('Cakupan fungsi: enam layar inti (login, beranda, jadwal, KRS, nilai, profil) plus '
    'presensi. Menu Pengaturan dan Bantuan pada Profil masih berupa placeholder.')
par('Sumber data: seluruh pengujian berjalan dalam mode prototipe tanpa backend; data diambil '
    'dari data_lokal.dart / katalog_akademik.dart setelah koneksi ke AppConstants.baseUrl '
    'gagal (timeout 4 detik). klaim ketahanan terhadap kegagalan jaringan server sungguhan '
    'belum diuji terhadap backend hidup.')
par('Versi aplikasi yang diuji: 1.0.0+1 (APK kandidat akhir, bagian 8).')

# ============================================================
# 8. APK KANDIDAT
# ============================================================
judul('8. APK Kandidat Akhir', 1)
par('APK kandidat dibangun dengan perintah flutter build apk --release. Nama berkas dan '
    'lokasi: build/app/outputs/flutter-apk/app-release.apk (dari root proyek kampus_ku). '
    'Berkas APK final Tahap 5 dibangun ulang dari sumber yang sama setelah dokumentasi '
    'Tahap 5 diselesaikan.')

out = 'Project/Tahap 4 - Integrasi, Pengujian, dan Penyempurnahan - Prototipe Sistem Akademik Kampus.docx'
doc.save(out)
print('OK', out)
