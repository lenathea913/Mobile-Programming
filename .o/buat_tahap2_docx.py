# -*- coding: utf-8 -*-
"""Buat dokumen Tahap 2 Proyek Akhir (Perancangan Sistem dan Antarmuka).

Judul proyek: Implementasi Pendekatan Cross-Platform Menggunakan Flutter
untuk Prototipe Sistem Akademik Kampus.

Luaran Tahap 2 yang dicakup:
1. Diagram alur aplikasi
2. Kasus penggunaan (use case) atau skenario pengguna
3. Struktur navigasi aplikasi
4. Rancangan basis data atau model data
5. Sketsa awal (wireframe)
6. Purwarupa antarmuka
7. Rancangan halaman utama dan halaman pendukung
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = ("Project/Tahap 2 - Perancangan Sistem dan Antarmuka - "
       "Prototype Sistem Akademik Kampus.docx")
GAMBAR = os.path.join("Project", "gambar_tahap2")

BIRU = RGBColor(0x1F, 0x3B, 0x73)
doc = Document()

# ------------------------------------------------------------ format dasar
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15

for name, size in (("Heading 1", 14), ("Heading 2", 12.5), ("Heading 3", 12)):
    st = doc.styles[name]
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = BIRU
    st.paragraph_format.space_before = Pt(12)
    st.paragraph_format.space_after = Pt(6)

for sec in doc.sections:
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(3)
    sec.right_margin = Cm(3)


def shade(cell, hex_color="DCE6F1"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def h(text, level=1):
    doc.add_heading(text, level=level)


def par(text, align="justify", italic=False, bold=False, size=12,
        space_after=6):
    p = doc.add_paragraph()
    p.alignment = {
        "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "left": WD_ALIGN_PARAGRAPH.LEFT,
    }[align]
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.italic = italic
    r.bold = bold
    p.paragraph_format.space_after = Pt(space_after)
    return p


def bullet(text, size=12):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(2)
    return p


def nomor(text, n, size=12):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("%d. %s" % (n, text))
    r.font.size = Pt(size)
    return p


def tabel(headers, rows, widths=None, size=10):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0]
    for i, teks in enumerate(headers):
        c = hdr.cells[i]
        c.text = ""
        p = c.paragraphs[0]
        r = p.add_run(teks)
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
        shade(c)
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)

    for row in rows:
        cells = t.add_row().cells
        for i, teks in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            r = p.add_run(str(teks))
            r.font.size = Pt(size)
            r.font.name = "Times New Roman"
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# Lebar maksimum gambar agar tidak melewati area teks A4 dengan
# margin kiri dan kanan 3 cm.
BATAS_LEBAR_GAMBAR = 15.0


def gambar(nama, lebar_cm, keterangan=None):
    """Sisipkan gambar dari folder gambar_tahap2, disertai keterangan."""
    path = os.path.join(GAMBAR, nama)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    lebar_cm = min(lebar_cm, BATAS_LEBAR_GAMBAR)
    p.add_run().add_picture(path, width=Cm(lebar_cm))
    if keterangan:
        par(keterangan, align="center", italic=True, size=10, space_after=10)


def pasangan_gambar(daftar, lebar_cm):
    """Dua gambar berdampingan memakai tabel tanpa garis."""
    for i in range(0, len(daftar), 2):
        t = doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for k in range(2):
            cell = t.rows[0].cells[k]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if i + k < len(daftar):
                nama, ket = daftar[i + k]
                p.add_run().add_picture(os.path.join(GAMBAR, nama),
                                        width=Cm(lebar_cm))
                q = cell.add_paragraph()
                q.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = q.add_run(ket)
                r.font.size = Pt(9.5)
                r.italic = True
                r.font.name = "Times New Roman"
        # hilangkan garis tabel
        tblPr = t._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement("w:%s" % edge)
            el.set(qn("w:val"), "none")
            el.set(qn("w:sz"), "0")
            borders.append(el)
        tblPr.append(borders)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)


# ------------------------------------------------------------------ kop
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("PROYEK AKHIR  |  MOBILE PROGRAMMING")
r.bold = True
r.font.size = Pt(13)
r.font.color.rgb = BIRU

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("TAHAP 2: PERANCANGAN SISTEM DAN ANTARMUKA")
r.bold = True
r.font.size = Pt(16)
r.font.color.rgb = BIRU
sub.paragraph_format.space_after = Pt(12)

tabel(
    ["Keterangan", "Isi"],
    [
        ["Nama Mahasiswa", "Ryan Athallah Subekti"],
        ["NIM", "240605110150"],
        ["Kelas", "E"],
        ["Program Studi", "Teknik Informatika"],
        ["Mata Kuliah", "Mobile Programming"],
        ["Judul Proyek", "Implementasi Pendekatan Cross-Platform "
                         "Menggunakan Flutter untuk Prototipe Sistem "
                         "Akademik Kampus"],
        ["Nama Prototipe", "KampusKu"],
        ["Tanggal", "27 September 2026"],
    ],
    widths=[4.5, 10.5],
    size=11,
)

par(
    "Dokumen ini merupakan luaran Tahap 2 dari tahapan Proyek Akhir, yaitu "
    "tahap perancangan sistem dan antarmuka. Tahap ini menerjemahkan hasil "
    "analisis kebutuhan pada Tahap 1 menjadi rancangan yang dapat langsung "
    "dikerjakan menggunakan Flutter, meliputi alur penggunaan aplikasi, "
    "struktur navigasi, model data, serta rancangan antarmuka setiap "
    "halaman. Prinsip yang dijalankan pada tahap ini adalah kemudahan "
    "penggunaan, konsistensi tampilan, keterbacaan, dan kesesuaian desain "
    "dengan karakteristik pengguna mahasiswa.",
    italic=True,
    size=11,
)

# ==================================================== 1. DASAR PERANCANGAN
h("1. Dasar dan Metode Perancangan", 1)

h("1.1 Landasan Perancangan", 2)
par(
    "Seluruh rancangan pada Tahap 2 diturunkan dari kebutuhan yang telah "
    "ditetapkan pada Tahap 1, sehingga tidak ada rancangan yang berdiri "
    "sendiri. Setiap kebutuhan fungsional dipetakan ke minimal satu "
    "diagram, kasus penggunaan, atau komponen antarmuka. Pemetaan "
    "seluruhnya disajikan pada Tabel 1. Dengan demikian, tahap "
    "implementasi pada Tahap 3 dapat langsung memakai dokumen ini sebagai "
    "acuan tanpa perlu menafsirkan kembali maksud dari rancangan."
)

tabel(
    ["Kebutuhan Fungsional (Tahap 1)", "Aset Rancangan pada Tahap 2"],
    [
        ["FR-01 Autentikasi pengguna",
         "Gambar 1, kasus penggunaan UC-01, wireframe 1, dan halaman Login "
         "pada bagian 8.2"],
        ["FR-02 Dashboard ringkasan",
         "Kasus penggunaan UC-02, wireframe 2, purwarupa 2, dan halaman "
         "utama pada bagian 8.1"],
        ["FR-03 Daftar mata kuliah aktif",
         "Gambar 3, kasus penggunaan UC-03, wireframe 3, dan halaman "
         "Jadwal pada bagian 8.2"],
        ["FR-04 Pemilihan mata kuliah dan batas 24 SKS",
         "Gambar 3, kasus penggunaan UC-04 dan UC-05, wireframe 4, dan "
         "halaman KRS pada bagian 8.2"],
        ["FR-05 Riwayat nilai dan IPK",
         "Kasus penggunaan UC-07, wireframe 5, dan halaman Nilai pada "
         "bagian 8.2"],
        ["FR-06 Navigasi antarhalaman",
         "Gambar 6, tabel pada bagian 4.2, dan NavigationBar pada "
         "purwarupa seluruh halaman"],
        ["FR-07 Validasi masukan",
         "Gambar 1, skenario 3 pada bagian 3.6, dan halaman Login pada "
         "bagian 8.2"],
        ["FR-08 Umpan balik setelah aksi penting",
         "Gambar 3, wireframe 4, purwarupa 4, dan aturan umpan balik pada "
         "bagian 4.2"],
        ["FR-09 Fitur keluar",
         "Gambar 2, kasus penggunaan UC-12, dan aturan keluar pada "
         "bagian 4.2"],
        ["FR-10 Pengelolaan data aplikasi",
         "Gambar 7, tabel definisi pada bagian 5.2, dan kelas Krs pada "
         "Gambar 8"],
        ["FR-11 Pencarian dan penyaringan data",
         "Wireframe 3 dan halaman Jadwal pada bagian 8.2"],
        ["FR-12 Sinkronisasi dengan server",
         "Kasus penggunaan UC-11 dan tabel relasi pada bagian 5.3"],
    ],
    widths=[6.0, 9.0],
    size=9,
)

h("1.2 Prinsip Perancangan yang Diterapkan", 2)
par(
    "Tahap 2 menerapkan empat prinsip yang disebutkan pada materi tahapan, "
    "yaitu kemudahan penggunaan, konsistensi tampilan, keterbacaan, dan "
    "kesesuaian desain dengan karakteristik pengguna. Penerapan prinsip "
    "tersebut dirinci pada Tabel 2."
)

tabel(
    ["Prinsip", "Penerapan pada Rancangan", "Bukti pada Dokumen Ini"],
    [
        ["Kemudahan penggunaan",
         "Alur utama aplikasi selesai dengan satu halaman login, dua "
         "sentuhan untuk berpindah tab, dan tiga sentuhan untuk menyimpan "
         "KRS.",
         "Gambar 1, Gambar 3, bagian 8.1"],
        ["Konsistensi tampilan",
         "Semua halaman memakai AppBar dengan judul yang sama, NavigationBar "
         "dengan empat tujuan, kartu berwarna putih di atas latarAbu "
         "terang, serta jarak kelipatan delapan.",
         "Wireframe 1 sampai Wireframe 5, Purwarupa 1 sampai "
         "Purwarupa 5, dan bagian 7.1"],
        ["Keterbacaan",
         "Judul dan nilai utama berukuran lebih besar dan tebal, teks "
         "keterangan memakai warna sekunder, serta kontras warna teks "
         "terhadap latar dengan rasio kontras minimal 4,5 banding 1.",
         "Bagian 7.1 dan bagian 8.3"],
        ["Kesesuaian dengan pengguna",
         "Tata letak berupa satu kolom yang mudah digulir dengan ibu jari, "
         "kontrol penting berada di bagian bawah layar yang terjangkau "
         "ibu jari, dan aplikasi tetap dapat dibuka tanpa koneksi.",
         "Wireframe 1 sampai Wireframe 5, dan bagian 8.2"],
    ],
    widths=[3.0, 7.5, 4.5],
)

par(
    "Selain empat prinsip tersebut, rancangan ini juga mengikuti pedoman "
    "Material Design 3 yang dipakai prototipe, terutama batas jumlah "
    "tujuan navigasi paling bawah, yaitu tiga sampai lima tujuan, serta "
    "penggunaan umpan balik sesaat berupa Snackbar untuk aksi yang berhasil.",
    space_after=10,
)

# ========================================================= 2. DIAGRAM ALUR
h("2. Diagram Alur Aplikasi", 1)
par(
    "Diagram alur menggambarkan urutan langkah yang dijalankan aplikasi "
    "dan pengguna. Untuk tahap ini disusun tiga diagram alur: alur login "
    "dan autentikasi, alur umum aplikasi, serta alur terperinci pengambilan "
    "mata kuliah. Alur umum dan alur terperinci KRS diletakkan terpisah "
    "agar alur utama tetap mudah dibaca tanpa kehilangan detail kondisi "
    "gagal."
)

h("2.1 Simbol yang Dipakai", 2)
par("Notasi simbol yang dipakai pada seluruh diagram alur disajikan pada Tabel 3.")
tabel(
    ["Simbol", "Arti", "Contoh pada Rancangan Ini"],
    [
        ["Terminator", "Titik awal dan titik akhir suatu alur",
         "Mulai, Selesai"],
        ["Proses", "Kegiatan yang dilakukan aplikasi atau pengguna",
         "Menampilkan Halaman Utama, Menyimpan data KRS"],
        ["Keputusan", "Percabangan yang memerlukan dua jalur",
         "Kredensial sesuai?, Total SKS tidak melebihi 24?"],
        ["Masukan dan keluaran", "Data masuk dari pengguna atau data yang "
         "ditampilkan", "Pengisian NPM/NIM dan password"],
    ],
    widths=[3.2, 6.3, 5.5],
)

h("2.2 Diagram Alur Login dan Autentikasi", 2)
par(
    "Gambar 1 di bawah ini memperlihatkan alur masuk ke aplikasi. "
    "Pengguna diminta mengisi NPM atau NIM beserta password. Setelah tombol "
    "Masuk ditekan, masukan diperiksa terlebih dahulu apakah masih kosong, "
    "lalu kredensial dicocokkan dengan data contoh. Gagal pada salah satu "
    "pemeriksaan menyebabkan pesan galat ditampilkan dan pengguna "
    "diarahkan kembali ke formulir untuk memperbaiki masukan."
)
gambar("alur_login.png", 14.0,
       "Gambar 1. Diagram Alur Login dan Autentikasi. Kotak biru menyatakan "
       "proses, bentuk melengkung menyatakan keputusan, dan kotak abu-abu menyatakan "
       "awal atau akhir alur.")

h("2.3 Diagram Alur Umum Aplikasi", 2)
par(
    "Gambar 2 menampilkan alur umum setelah pengguna berhasil masuk. "
    "Aplikasi membuka halaman utama pada tab Beranda, lalu pengguna "
    "berpindah antarhalaman menggunakan NavigationBar di bagian bawah. "
    "Ikon keluar pada AppBar menjadi satu-satunya jalan untuk menutup sesi "
    "dan kembali ke halaman login."
)
gambar("alur_umum.png", 14.0,
       "Gambar 2. Diagram Alur Umum Aplikasi KampusKu.")

h("2.4 Diagram Alur Terperinci Pengambilan Mata Kuliah", 2)
par(
    "Gambar 3 merinci alur yang paling berisiko, yaitu pengambilan mata "
    "kuliah pada halaman KRS. Setiap kali pengguna mencentang suatu mata "
    "kuliah, aplikasi menghitung ulang total SKS dan memeriksa dua hal: "
    "apakah total tersebut masih di bawah batas 24 SKS, dan apakah jadwal "
    "mata kuliah yang dipilih bertabrakan dengan mata kuliah lain. Jika "
    "terjadi kondisi gagal, aplikasi menampilkan peringatan dan "
    "mengembalikan pengguna ke pemilihan."
)
gambar("alur_krs.png", 14.0,
       "Gambar 3. Diagram Alur Terperinci Pengambilan Mata Kuliah pada "
       "Halaman KRS.")

# ====================================================== 3. KASUS PENGGUNAAN
h("3. Kasus Penggunaan", 1)

h("3.1 Aktor Aplikasi", 2)
par(
    "Aktor adalah pihak yang berinteraksi dengan aplikasi. Pada prototipe "
    "saat ini hanya aktor mahasiswa yang benar-benar memakai antarmuka, "
    "sedangkan aktor lain masih berupa rencana untuk versi lanjutan. "
    "Pemisahan ini dinyatakan secara terbuka agar rancangan tetap jujur "
    "menggambarkan apa yang sudah dan belum dikerjakan."
)
tabel(
    ["Aktor", "Jenis", "Kebutuhan Utama", "Status pada Prototipe"],
    [
        ["Mahasiswa", "Pengguna utama",
         "Melihat jadwal, mengisi KRS, memantau nilai dan IPK, membaca "
         "pengumuman", "Terimplementasi"],
        ["Staff atau Admin Akademik", "Pengguna pendukung",
         "Mengelola data master dan memvalidasi KRS", "Rencana lanjutan"],
        ["Dosen Pengampu", "Pengguna pendukung",
         "Memasukkan dan mengonfirmasi nilai", "Rencana lanjutan"],
        ["Pembimbing Akademik", "Pengguna pemantau",
         "Memantau IPK dan SKS mahasiswa bimbingannya", "Rencana lanjutan"],
        ["Server Akademik", "Sistem eksternal",
         "Menyediakan data resmi dan menerima data yang tersimpan",
         "Rencana lanjutan"],
    ],
    widths=[3.4, 2.6, 6.0, 3.0],
)

h("3.2 Diagram Kasus Penggunaan", 2)
par(
    "Gambar 4 menampilkan hubungan antara aktor dengan kasus penggunaan "
    "yang tersedia. Warna isian membedakan kasus penggunaan yang sudah "
    "dikerjakan pada prototipe dari kasus penggunaan yang direncanakan, "
    "sedangkan garis putus-putus menandai relasi include dan extend."
)
gambar("use_case.png", 15.0,
       "Gambar 4. Diagram Kasus Penggunaan Aplikasi KampusKu. Warna hijau "
       "menandai kasus penggunaan untuk Staff atau Admin, dan warna jingga "
       "menandai kasus penggunaan milik sistem.")

h("3.3 Daftar Kasus Penggunaan", 2)
par("Daftar aktor beserta kedudukannya disajikan pada Tabel 4.")
par(
    "Rincian setiap kasus penggunaan disajikan pada Tabel 5.")
tabel(
    ["Kode", "Kasus Penggunaan", "Aktor", "Prasyarat",
     "Alur Utama dan Alur Alternatif"],
    [
        ["UC-01", "Masuk ke aplikasi", "Mahasiswa",
         "Aplikasi sudah terpasang",
         "1. Membuka aplikasi. 2. Mengisi NPM/NIM dan password. 3. Tekan "
         "Masuk. A1: kolom kosong menampilkan pesan galat. A2: kredensial "
         "tidak sesuai menampilkan pesan dan kembali ke formulir."],
        ["UC-02", "Melihat ringkasan akademik", "Mahasiswa", "Sudah masuk",
         "1. Membuka tab Beranda. 2. Melihat identitas, IPK, semester, dan "
         "SKS lulus. 3. Membaca pengumuman. A1: data kosong menampilkan "
         "pesan bahwa data belum tersedia."],
        ["UC-03", "Melihat jadwal kuliah", "Mahasiswa", "Sudah masuk",
         "1. Membuka tab Jadwal. 2. Menelusuri daftar mata kuliah aktif. "
         "A1: daftar kosong menampilkan pesan informatif."],
        ["UC-04", "Memilih mata kuliah", "Mahasiswa",
         "Sudah masuk dan masa pengisian KRS dibuka",
         "1. Membuka tab KRS. 2. Mencentang mata kuliah. 3. Melihat total "
         "SKS. A1: total melampaui 24 SKS menolak pilihan."],
        ["UC-05", "Memvalidasi total SKS dan jadwal", "Sistem",
         "Terdapat pilihan mata kuliah",
         "1. Menjumlahkan SKS pilihan. 2. Membandingkan dengan batas 24 "
         "SKS. 3. Memeriksa bentrok hari dan jam. A1: SKS berlebih "
         "menampilkan peringatan. A2: bentrok menandai mata kuliah."],
        ["UC-06", "Menyimpan KRS", "Mahasiswa",
         "Pilihan dinyatakan valid",
         "1. Tekan tombol Simpan KRS. 2. Data disimpan. 3. Snackbar konfirmasi "
         "muncul. A1: penyimpanan gagal menampilkan pesan dan mempertahankan "
         "pilihan."],
        ["UC-07", "Melihat nilai dan IPK", "Mahasiswa", "Sudah masuk",
         "1. Membuka tab Nilai. 2. Melihat ringkasan IPK. 3. Menelusuri "
         "daftar nilai per mata kuliah."],
        ["UC-08", "Membaca pengumuman", "Mahasiswa", "Sudah masuk",
         "1. Melihat daftar pengumuman pada tab Beranda. 2. Membaca isi "
         "pengumuman. A1: belum ada pengumuman menampilkan pesan kosong."],
        ["UC-09", "Mengelola data master", "Staff atau Admin Akademik",
         "Akun admin tersedia",
         "1. Membuka menu pengelolaan. 2. Mengubah data master. "
         "3. Menyimpan perubahan."],
        ["UC-10", "Memasukkan nilai", "Staff atau Admin Akademik",
         "Nilai telah diputuskan",
         "1. Memilih kelas yang diampu. 2. Memasukkan nilai setiap "
         "mahasiswa. 3. Mengonfirmasi penyimpanan."],
        ["UC-11", "Menyinkronkan data", "Server Akademik",
         "Jaringan internet tersedia",
         "1. Mengambil data dari server. 2. Memperbarui penyimpanan lokal. "
         "3. Menampilkan status sinkronisasi. A1: jaringan gagal "
         "memakai data lokal."],
        ["UC-12", "Keluar dari aplikasi", "Mahasiswa", "Sedang masuk",
         "1. Tekan ikon keluar. 2. Mengonfirmasi. 3. Sesi dihapus. "
         "4. Kembali ke halaman login. A1: batal membatalkan pengeluaruan."],
        ["UC-13", "Memantau nilai mahasiswa", "Pembimbing Akademik",
         "Data nilai sudah tersedia",
         "1. Melihat daftar mahasiswa bimbingan. 2. Melihat nilai dan IPK "
         "masing-masing."],
    ],
    widths=[1.4, 3.0, 2.4, 3.0, 5.2],
    size=9,
)

h("3.4 Relasi Antar Kasus Penggunaan", 2)
par("Hubungan antar kasus penggunaan disajikan pada Tabel 6.")
tabel(
    ["Kasus Penggunaan", "Hubungan", "Kasus Penggunaan",
     "Makna Hubungan"],
    [
        ["UC-01", "Syarat", "UC-02 sampai UC-08, UC-12",
         "Seluruh kasus penggunaan hanya dapat dijalankan setelah pengguna "
         "berhasil masuk."],
        ["UC-04", "include", "UC-05",
         "Pemilihan mata kuliah selalu menyertakan pemeriksaan total SKS "
         "dan bentrok jadwal."],
        ["UC-05", "extend", "UC-06",
         "Penyimpanan KRS hanya sah apabila seluruh pemeriksaan "
         "validasi berhasil."],
        ["UC-11", "Syarat", "UC-02 sampai UC-08",
         "Data yang ditampilkan berasal dari server setelah sinkronisasi; "
         "apabila gagal, data lokal tetap dipakai."],
    ],
    widths=[2.6, 1.8, 3.6, 7.0],
)

h("3.5 Diagram Aktivitas", 2)
par(
    "Gambar 5 menampilkan bentuk activity diagram untuk alur pengambilan "
    "mata kuliah. Lajur menunjukkan pihak yang bertanggung jawab atas "
    "masing-masing langkah, sehingga mudah dibaca siapa yang melakukan "
    "tindakan dan kapan sistem bekerja. Alur berlangsung dari atas ke "
    "bawah."
)
gambar("aktivitas.png", 15.0,
       "Gambar 5. Diagram Aktivitas Pengambilan Mata Kuliah berdasarkan "
       "lajur tanggung jawab.")

h("3.6 Skenario Pengguna", 2)
par(
    "Selain kasus penggunaan formal, tiga skenario berikut menggambarkan "
    "pemakaian nyata sebagai bahan pemeriksaan perilaku pengguna pada "
    "Tahap 4."
)

h("3.6.1 Skenario 1: Mahasiswa Memeriksa Keberadaan Kelas", 3)
par(
    "Mahasiswa sedang berada di luar kampus dan ingin mengetahui apakah "
    "kelas pagi masihReplication dihitung pada hari yang sama. Ia membuka "
    "aplikasi KampusKu, memasukkan NPM dan password, lalu menekan tombol "
    "Beranda. Pada kartu ringkasan ia melihat IPK, semester berjalan, dan "
    "total SKS lulus tanpa perlu menggulir halaman. Ia kemudian membuka "
    "tab KRS dan memilih mata kuliah yang tersedia. Ia tidak perlu "
    "membaca ulang jadwal karena hari, jam, dan jumlah SKS sudah tercantum "
    "pada setiap baris pilihan."
)

h("3.6.2 Skenario 2: Mahasiswa Mengisi KRS", 3)
par(
    "Menjelang batas akhir pengisian KRS, mahasiswa membuka tab KRS dan "
    "mencentang mata kuliah satu per satu. Setiap kali ia mencentang, "
    "angka total SKS pada bagian atas daftar langsung berubah. Setelah "
    "memastikan total tidak melampaui batas, ia menekan tombol Simpan KRS "
    "dan menerima konfirmasi singkat berupa Snackbar.Apabila total "
    "melampaui batas 24 SKS, aplikasi menolak pilihan tersebut dan "
    "menampilkan peringatan agar mahasiswa dapat membatalkan mata kuliah "
    "yang lain."
)

h("3.6.3 Skenario 3: Mahasiswa Salah Meng hastily", 3)
par(
    "Mahasiswa salah ketika memasukkan password dan menerima pesan bahwa "
    "kredensial tidak sesuai. Karena formulir masih terisi NPM, ia hanya "
    "perlu memperbaiki kolom password dan menekan tombol Masuk kembali. "
    "Tidak ada data yang hilang karena aplikasi tidak memuat ulang "
    "halaman. Rancangan ini memastikan bahwa setiap kegagalan login "
    "diproductive tranquilidade dan dapat diperbaiki langsung oleh "
    "pengguna."
)

# ==================================================== 4. STRUKTUR NAVIGASI
h("4. Struktur Navigasi Aplikasi", 1)

h("4.1 Peta Navigasi", 2)
par(
    "Gambar 6 menampilkan struktur navigasi aplikasi secara keseluruhan. "
    "Struktur ini datar, bukan bertingkat: dari halaman login pengguna "
    "masuk ke satu halaman utama yang memuat empat tab, dan setiap tab "
    "hanya berisi isi halaman tanpa membuka halaman baru."
)
gambar("navigasi.png", 15.0,
       "Gambar 6. Struktur Navigasi Aplikasi KampusKu beserta rincian "
       "komponen pada setiap halaman.")

h("4.2 Aturan Navigasi", 2)
par("Aturan navigasi yang menjadi acuan disajikan pada Tabel 7.")
tabel(
    ["Aspek", "Aturan Rancangan", "Alasan"],
    [
        ["Pola navigasi",
         "Navigasi datar berbasis tab bagian bawah, bukan navigasi "
         "bertingkat.",
         "Mahasiswa hanya memiliki empat tujuan yang sering wechsel dan "
         "semuanya berderajat sama."],
        ["Jumlah tujuan",
         "Empat tujuan pada NavigationBar, yaitu Beranda, Jadwal, KRS, "
         "dan Nilai.",
         "Tetap pada batas yang disarankan Material Design, yaitu tiga "
         "sampai lima tujuan."],
        ["Masuk ke aplikasi",
         "Menggantikan halaman login dengan halaman utama agar pengguna "
         "tidak dapat kembali ke login melalui tombol kembali.",
         "Mencegah masuk ganda dan memperjelas alur."],
        ["Keluar dari aplikasi",
         "Ikon keluar pada AppBar, tersedia di seluruh tab, menghapus sesi "
         "lalu kembali ke halaman login.",
         "Menjaga keamanan data pada perangkat bersama."],
        ["Perpindahan tab",
         "Berpindah tab mengubah state pada halaman utama tanpa membuat "
         "rute baru.",
         "Navigasi terasa cepat dan tidak menumpuk halaman pada tumpukan "
         "navigasi."],
        ["Umpan balik",
         "Snackbar untuk aksi berhasil, pesan galat di dalam formulir untuk "
         "masukan tidak valid.",
         "Memberi kepastian tanpa mengalihkan perhatian pengguna."],
        ["Halaman detail",
         "Belum direncanakan; rincian mata kuliah dan rincian nilai dapat "
         "dibuka sebagai halaman turunan pada versi lanjutan.",
         "Menjaga halaman tetap ringkas pada tahap prototipe."],
    ],
    widths=[2.8, 6.2, 6.0],
)

h("4.3 Rute dan Komponen Flutter", 2)
par(
    "Pemetaan rancangan navigasi ke kelas dan widget Flutter disajikan "
    "pada Tabel 8. Pemetaan ini menjadi acuan langsung bagi implementasi "
    "pada Tahap 3."
)
tabel(
    ["Bagian", "Kelas atau Widget", "Peran dan Catatan"],
    [
        ["Halaman Login", "LoginScreen dan _LoginScreenState",
         "StatefulWidget yang memegang GlobalKey<FormState> untuk "
         "memvalidasi masukan sebelum berpindah halaman."],
        ["Halaman Utama", "HomeScreen dan _HomeScreenState",
         "Memuat AppBar, isi tab terpilih, dan NavigationBar; menyimpan "
         "indeks tab pada variabel state."],
        ["Tab Beranda", "BerandaTab",
         "StatelessWidget yang menyusun kartu identitas, kartu ringkasan, "
         "dan daftar pengumuman di dalam ListView."],
        ["Tab Jadwal", "JadwalTab",
         "StatelessWidget yang membangun daftar mata kuliah dengan "
         "ListView.builder agar hemat memori."],
        ["Tab KRS", "KrsTab dan _KrsTabState",
         "StatefulWidget yang menyimpan himpunan kode mata kuliah terpilih, "
         "menghitung total SKS, dan menampilkan Snackbar."],
        ["Tab Nilai", "NilaiTab",
         "StatelessWidget yang menampilkan kartu ringkasan IPK dan daftar "
         "nilai."],
        ["Model data", "Kelas MataKuliah",
         "Kelas data sederhana yang memuat kode, nama, SKS, hari, dan jam "
         "kuliah."],
        ["Sumber data", "Daftar const di dalam berkas",
         "Data contoh berupa daftar mata kuliah, riwayat nilai, dan "
         "pengumuman."],
    ],
    widths=[2.6, 4.0, 8.4],
)

# ============================================================== 5. MODEL DATA
h("5. Model Data dan Rancangan Basis Data", 1)
par(
    "Aplikasi ini menampilkan data yang saling berhubungan, sehingga "
    "dibutuhkan rancangan basis data, bukan sekadar daftar teks. Rancangan "
    "disusun dalam dua lapis. Lapis pertama adalah rancangan basis data "
    "yang Bureau berlaku bagi versi produksi, yaitu mahasiswa, mata "
    "kuliah, jadwal, KRS, nilai, dan pengumuman. Lapis kedua adalah model "
    "data pada lapisan aplikasi Flutter yang bersesuaian dengan model "
    "Dart dan penyimpanan data di dalam aplikasi."
)

h("5.1 Diagram Entitas dan Relasi", 2)
par(
    "Gambar 7 menampilkan hubungan antar entitas pada rancangan basis "
    "data. Entitas mahasiswa menjadi pusat data karena seluruh informasi "
    "yang ditampilkan berasal dari satu pengguna yang sedang masuk. "
    "Garis putus-putus menandai relasi yang akan digunakan pada "
    "pengembangan lanjutan setelah data tersimpan di server."
)
gambar("erd.png", 15.0,
       "Gambar 7. Diagram Entitas dan Relasi Rancangan Basis Data "
       "Aplikasi KampusKu.")

h("5.2 Definisi Tabel", 2)
par("Definisi setiap kolom pada Tabel 9.")
tabel(
    ["Tabel", "Kolom", "Tipe Data", "Keterangan"],
    [
        ["mahasiswa", "npm", "varchar(12)", "Kunci utama, nomor induk mahasiswa"],
        ["", "password", "varchar(255)", "Disimpan dalam bentuk terenkripsi"],
        ["", "nama", "varchar(80)", "Nama lengkap mahasiswa"],
        ["", "prodi", "varchar(40)", "Program studi yang diikuti"],
        ["", "semester", "int", "Semester berjalan"],
        ["", "ipk", "decimal(3,2)", "Indeks Prestasi rata-rata"],
        ["mata_kuliah", "kode_mk", "varchar(10)", "Kunci utama, kode mata kuliah"],
        ["", "nama_mk", "varchar(100)", "Nama lengkap mata kuliah"],
        ["", "sks", "tinyint", "Jumlah beban kredit semester"],
        ["", "semester_muncul", "tinyint", "Semester saat mata kuliah dibuka"],
        ["jadwal", "id_jadwal", "int", "Kunci utama, nomor urut jadwal"],
        ["", "kode_mk", "varchar(10)", "Kunci asing menuju mata_kuliah"],
        ["", "hari", "enum", "Senin sampai Sabtu"],
        ["", "jam_mulai", "time", "Jam mulai kuliah"],
        ["", "ruang", "varchar(20)", "Ruang atau kelas"],
        ["krs", "id_krs", "int", "Kunci utama, nomor baris KRS"],
        ["", "npm", "varchar(12)", "Kunci asing menuju mahasiswa"],
        ["", "kode_mk", "varchar(10)", "Kunci asing menuju mata_kuliah"],
        ["", "semester", "int", "Semester pengambilan"],
        ["", "status", "enum", "Draft, dikirim, atau disetujui"],
        ["", "tgl_simpan", "datetime", "Waktu penyimpanan KRS"],
        ["nilai", "id_nilai", "int", "Kunci utama, nomor baris nilai"],
        ["", "npm", "varchar(12)", "Kunci asing menuju mahasiswa"],
        ["", "kode_mk", "varchar(10)", "Kunci asing menuju mata_kuliah"],
        ["", "huruf", "char(2)", "Huruf nilai akhir"],
        ["", "bobot", "decimal(3,2)", "Bobot untuk perhitungan IPK"],
        ["pengumuman", "id_peng", "int", "Kunci utama, nomor pengumuman"],
        ["", "judul", "varchar(120)", "Judul singkat pengumuman"],
        ["", "isi", "text", "Isi pengumuman"],
        ["", "tgl", "date", "Tanggal terbit pengumuman"],
    ],
    widths=[2.2, 2.6, 2.6, 7.6],
    size=9,
)

h("5.3 Relasi dan Aturan Referential Integrity", 2)
par("Daftar relasi antar tabel beserta aturan yang diterapkan disajikan pada Tabel 10.")
tabel(
    ["Relasi", "Jenis", "Aturan yang Diterapkan"],
    [
        ["mahasiswa ke krs", "Satu ke banyak",
         "Satu mahasiswa dapat memiliki banyak baris KRS dalam satu semester."],
        ["mahasiswa ke nilai", "Satu ke banyak",
         "Satu mahasiswa dapat memiliki banyak baris nilai."],
        ["mata_kuliah ke jadwal", "Satu ke banyak",
         "Satu mata kuliah dapat memiliki beberapa hari dan jam kuliah."],
        ["mata_kuliah ke krs", "Satu ke banyak",
         "Satu mata kuliah dapat diambil banyak mahasiswa."],
        ["mata_kuliah ke nilai", "Satu ke banyak",
         "Satu mata kuliah dapat memiliki nilai bagi banyak mahasiswa."],
        ["krs ke nilai", "Satu ke satu opsional",
         "Setiap baris KRS yang disetujui memiliki paling banyak satu baris "
         "nilai."],
    ],
    widths=[3.4, 3.0, 8.6],
)
par(
    "Dua aturan tambahan diterapkan pada level aplikasi, bukan pada "
    "tingkat basis data. Pertama, jumlah SKS pada satu semester tidak "
    "boleh melebihi 24 SKS. Kedua, dua mata kuliah yang dipilih tidak "
    "boleh memiliki hari dan jam yang sama. Kedua aturan ini dihitung "
    "dari data KRS yang sedang disusun, sehingga dapat langsung "
    "diberikan umpan balik kepada pengguna.",
    space_after=10,
)

h("5.4 Model Data pada Lapisan Aplikasi", 2)
par(
    "Gambar 8 memetakan rancangan basis data ke kelas Dart yang dipakai "
    "pada lapisan model. Lapisan model hanya bertanggung jawab untuk "
    "menyimpan dan menghitung data, tanpa bergantung pada widget "
    "antarmuka, sehingga dapat diuji secara terpisah pada Tahap 4."
)
gambar("model_kelas.png", 15.0,
       "Gambar 8. Model Data pada Lapisan Model Aplikasi Dart.")

h("5.5 Catatan tentang Prototipe Saat Ini", 2)
par(
    "Prototipe yang telah dibuat belum memakai basis data. Data masih "
    "disimpan sebagai daftar konstanta di dalam berkas main.dart, yaitu "
    "daftar mata kuliah, riwayat nilai, dan daftar pengumuman. Bentuk ini "
    "memang memadai untuk menunjukkan alur utama, tetapi tidak dapat "
    "menyimpan hasil pilihan KRS pengguna. Karena itu, model KRS pada "
    "Gambar 8 beserta batas SKS 24 dan pemeriksaan bentrok jadwal "
    "merupakan rancangan yang harus diwujudkan pada Tahap 3."
)

# =============================================================== 6. WIREFRAME
h("6. Sketsa Awal (Wireframe)", 1)
par(
    "Sketsa awal dibuat untuk memisahkan pembahasan mengenai bentuk dan "
    "tata letak dari pembahasan mengenai warna dan gaya. Pada tahap ini "
    "belum ada warna yang ditetapkan dan jenis huruf masih berupa "
    "penanda, sehingga hanya posisi, ukuran, dan hierarki informasi yang "
    "menjadi perhatian utama. Bentuk-bentuk pada kurva siku menunjukkan "
    "wilayah elemen, sedangkan garis mendatar menunjukkan letak teks "
    "dan jumlah baris yang diperkirakan."
)

h("6.1 Daftar Komponen pada Setiap Sketsa", 2)
par("Daftar komponen pada setiap sketsa disajikan pada Tabel 11.")
tabel(
    ["Halaman", "Komponen pada Wireframe", "Catatan Rancangan"],
    [
        ["Login",
         "Logo, nama aplikasi, tagline, dua kolom masukan, tombol "
         "masuk, dan area pesan galat.",
         "Semua elemen berada pada satu kolom di tengah layar agar mudah "
         "dijangkau."],
        ["Beranda",
         "Kartu identitas, tiga kartu ringkasan, judul bagian pengumuman, "
         "dan tiga kartu pengumuman.",
         "Bagian paling penting berada di atas tanpa perlu menggulir."],
        ["Jadwal",
         "Kolom pencarian, dan daftar kartu mata kuliah.",
         "Daftar dapat digulir dan setiap kartu memuat kode, nama, hari, "
         "jam, dan SKS."],
        ["KRS",
         "Kartu ringkasan total SKS, daftar centang, tombol Simpan KRS, "
         "dan Snackbar konfirmasi.",
         "Ringkasan diletakkan di atas agar selalu terlihat saat "
         "menggulir."],
        ["Nilai",
         "Kartu ringkasan IPK, daftar kartu nilai, dan lencana huruf "
         "nilai.",
         "Lencana nilai diletakkan di kanan agar mudah dibandingkan."],
    ],
    widths=[1.8, 6.2, 7.0],
)

h("6.2 Sketsa Halaman Login", 2)
gambar("wire_login.png", 6.2,
       "Wireframe 1. Bentuk awal halaman Login dengan dua kolom masukan "
       "dan satu tombol.")

h("6.3 Sketsa Halaman Beranda", 2)
gambar("wire_beranda.png", 6.2,
       "Wireframe 2. Bentuk awal halaman Beranda yang memuat kartu "
       "identitas, kartu ringkasan, dan pengumuman.")

h("6.4 Sketsa Halaman Jadwal", 2)
gambar("wire_jadwal.png", 6.2,
       "Wireframe 3. Bentuk awal halaman Jadwal dengan kolom pencarian "
       "dan daftar mata kuliah.")

h("6.5 Sketsa Halaman KRS", 2)
gambar("wire_krs.png", 6.2,
       "Wireframe 4. Bentuk awal halaman KRS dengan ringkasan total SKS, "
       "daftar centang, dan tombol Simpan KRS.")

h("6.6 Sketsa Halaman Nilai", 2)
gambar("wire_nilai.png", 6.2,
       "Wireframe 5. Bentuk awal halaman Nilai dengan kartu ringkasan IPK "
       "dan daftar nilai per mata kuliah.")

# ============================================================= 7. PURWARUPA
h("7. Purwarupa Antarmuka", 1)
par(
    "Purwarupa antarmuka adalah tahap setelah sketsa awal, ketika "
    "warna, jenis huruf, ikon, dan gaya komponen telah ditetapkan. "
    "Purwarupa pada dokumen ini dibuat sesuai dengan Material Design 3 "
    "yang dipakai prototipe, sehingga hasil rancangan pada tahap ini "
    "sudah dapat dibandingkan langsung dengan tampilan aplikasi "
    "nantinya. Kelima purwarupa disusun berurutan sebagai Purwarupa 1 "
    "halaman Login, Purwarupa 2 halaman Beranda, Purwarupa 3 "
    "halaman Jadwal, Purwarupa 4 halaman KRS, dan Purwarupa 5 "
    "halaman Nilai."
)

h("7.1 Sistem Desain", 2)
par("Sistem desain yang ditetapkan disajikan pada Tabel 12.")
tabel(
    ["Aspek", "Nilai yang Digunakan", "Alasan"],
    [
        ["Warna utama", "Biru dengan kode #1565C0",
         "Memberikan kesan akademik dan tepercaya, serta sesuai warna "
         "benih yang dipakai prototipe."],
        ["Warna latar", "Abu terang dengan kode #F4F6FA",
         "Membuat kartu putih terlihat terpisah tanpa garis tebal."],
        ["Warna kartu", "Putih dengan tepi #E2E6EC",
         "Memisahkan kelompok informasi tanpa memberi kesan garis tebal."],
        ["Warna status", "Hijau, kuning, dan merah",
         "Membedakan nilai berhasil, nilai cukup, dan nilai perlu "
         "perhatian."],
        ["Tipografi",
         "Judul kartu 16 poin tebal, nilai statistik 20 poin tebal, teks "
         "isi 12 sampai 14 poin",
         "Menetapkan hierarki informasi sehingga pengguna tahu apa yang "
         "penting."],
        ["Spasi", "Kelipatan delapan, jarak antar kartu 12",
         "Menjaga jarak antar elemen agar tidak terasa sempit maupun "
         "terlalu renggang."],
        ["Bentuk", "Sudut membulat sebesar 12 sampai 16",
         "Memberi kesan modern dan sesuai Material Design."],
        ["Ikon", "Ikon Material disertai label teks",
         "Menjaga keterbacaan bagi pengguna yang belum mengenal ikon."],
        ["Kontras", "Rasio kontras teks minimal 4,5 banding 1",
         "Memastikan teks tetap terbaca pada layar ponsel dan bagi "
         "pengguna dengan gangguan penglihatan warna."],
    ],
    widths=[2.2, 5.4, 7.4],
    size=9,
)

h("7.2 Purwarupa Halaman Login", 2)
gambar("mock_login.png", 6.2,
       "Purwarupa 1. Halaman Login dengan warna utama biru, kolom "
       "masukan, dan tombol Masuk.")

h("7.3 Purwarupa Halaman Beranda", 2)
gambar("mock_beranda.png", 6.2,
       "Purwarupa 2. Halaman Beranda dengan kartu identitas, tiga kartu "
       "ringkasan, dan daftar pengumuman.")

h("7.4 Purwarupa Halaman Jadwal", 2)
gambar("mock_jadwal.png", 6.2,
       "Purwarupa 3. Halaman Jadwal dengan kolom pencarian dan kartu "
       "mata kuliah.")

h("7.5 Purwarupa Halaman KRS", 2)
gambar("mock_krs.png", 6.2,
       "Purwarupa 4. Halaman KRS dengan ringkasan total SKS, daftar "
       "centang, tombol Simpan KRS, dan Snackbar konfirmasi.")

h("7.6 Purwarupa Halaman Nilai", 2)
gambar("mock_nilai.png", 6.2,
       "Purwarupa 5. Halaman Nilai dengan kartu ringkasan IPK dan lencana "
       "huruf nilai berwarna.")

# ================================================ 8. RANCANGAN HALAMAN
h("8. Rancangan Halaman Utama dan Halaman Pendukung", 1)
par(
    "Dari lima halaman yang dirancang, satu halaman ditetapkan sebagai "
    "halaman utama dan empat halaman lainnya sebagai halaman pendukung. "
    "Penentuan ini penting karena halaman utama menjadi titik awal "
    "setiap kali pengguna membuka aplikasi, sehingga isinya harus "
    "menjawab pertanyaan paling sering ditanyakan pengguna, yaitu apa "
    "kondisi akademik mahasiswa saat ini."
)

h("8.1 Halaman Utama: Beranda", 2)
par("Rancangan halaman utama disajikan pada Tabel 13.")
tabel(
    ["Aspek", "Uraian"],
    [
        ["Peran", "Halaman utama aplikasi dan tujuan pertama setelah "
         "pengguna berhasil masuk."],
        ["Tujuan", "Menyajikan ringkasan kondisi akademik mahasiswa "
         "sedang dalam satu layar tanpa perlu menggulir."],
        ["Data yang ditampilkan",
         "Nama dan NPM mahasiswa, program studi, IPK, semester berjalan, "
         "SKS lulus, serta tiga pengumuman terbaru."],
        ["Komponen",
         "AppBar, kartu identitas, tiga kartu ringkasan, judul bagian, dan "
         "daftar kartu pengumuman."],
        ["Aksi pengguna",
         "Menekan NavigationBar untuk berpindah tab, menggulir daftar "
         "pengumuman, dan menekan ikon keluar pada AppBar."],
        ["Pengactualité state",
         "StatelessWidget karena seluruh isinya berasal dari data konstanta "
         "yang tidak berubah selama pengguna berada di halaman ini."],
        ["Kondisi khusus",
         "Apabila pengumuman kosong, bagian tersebut menampilkan pesan "
         "bahwa belum ada pengumuman terbaru."],
    ],
    widths=[3.0, 12.0],
)

h("8.2 Halaman Pendukung", 2)
par("Rancangan tiap halaman pendukung disajikan pada Tabel 14.")
tabel(
    ["Halaman", "Peran", "Data", "Aksi Pengguna",
     "Validasi dan Kondisi Khusus"],
    [
        ["Login", "Gerbang masuk ke aplikasi",
         "NPM atau NIM, password",
         "Mengisi kedua kolom dan menekan tombol Masuk",
         "Kedua kolom wajib diisi; password tidak ditampilkan apa adanya; "
         "kredensial salah menampilkan pesan dan mempertahankan isian."],
        ["Jadwal", "Menampilkan jadwal kuliah semester berjalan",
         "Kode dan nama mata kuliah, hari, jam, SKS",
         "Menggulir daftar dan mencari mata kuliah",
         "Daftar kosong menampilkan pesan informatif."],
        ["KRS", "Menyusun pilihan mata kuliah semester berjalan",
         "Daftar mata kuliah pilihan, total SKS, batas 24 SKS",
         "Mencentang mata kuliah, melihat total SKS, menekan Simpan KRS",
         "Pilihan yang melampaui 24 SKS ditolak; bentrok hari dan jam "
         "ditandai; setelah disimpan muncul Snackbar konfirmasi."],
        ["Nilai", "Menampilkan riwayat nilai dan IPK",
         "Nama mata kuliah, SKS, huruf nilai, IPK kumulatif",
         "Menggulir daftar nilai",
         "Belum ada nilai menampilkan pesan bahwa nilai belum "
         "dipublikasikan."],
    ],
    widths=[1.5, 2.6, 2.6, 3.1, 5.2],
    size=9,
)

h("8.3 Aturan Konsistensi Antar Halaman", 2)
bullet(
    "Semua halaman selain login memakai AppBar berwarna sama dengan judul "
    "yang sama, sehingga pengguna selalu tahu sedang berada di bagian "
    "mana aplikasi."
)
bullet(
    "NavigationBar hanya muncul pada halaman utama dan tetap di posisi yang "
    "sama pada keempat tab, sehingga tidak terasa melompat saat berpindah "
    "tab."
)
bullet(
    "Ikon keluar hanya berada pada AppBar halaman utama, tidak diulang "
    "pada tiap tab, agar tidak memenuhi layar."
)
bullet(
    "Semua daftar memakai komponen kartu dengan jarak antar kartu yang "
    "sama, dan setiap daftar dapat digulir dengan satu ibu jari."
)
bullet(
    "Setiap aksi yang mengubah data 반드시 disertai umpan balik, berupa "
    "Snackbar untuk berhasil dan pesan di dalam formulir untuk gagal."
)
bullet(
    "Tidak ada tombol pada halaman yang tidak memiliki fungsi; seluruh "
    "elemen yang ditampilkan memiliki penjelasan atau tindakan yang jelas.")

h("8.4 Pemetaan Rancangan terhadap Implementasi Prototipe", 2)
par(
    "Tabel 15 menunjukkan sejauh mana rancangan pada dokumen ini sudah "
    "terimplementasikan di dalam prototipe saat ini. Daftar ini "
    "disertakan dengan sengaja agar selisih antara rancangan dan "
    "kenyataan diketahui sejak dini, bukan baru ditemukan pada saat "
    "pengujian."
)
tabel(
    ["Rancangan", "Bentuk pada Prototipe", "Status"],
    [
        ["Alur login dan validasi masukan",
         "Form dengan validator yang memeriksa kolom kosong sebelum "
         "berpindah halaman",
         "Terimplementasi"],
        ["Ringkasan total SKS pada halaman KRS",
         "Angka total SKS ditampilkan lengkap dengan batas 24 SKS",
         "Terimplementasi"],
        ["Penolakan otomatis apabila SKS melebihi 24",
         "Belum ada; prototipe hanya menampilkan angka tanpa memeriksa "
         "batas",
         "Belum dikerjakan"],
        ["Pemeriksaan bentrok jadwal",
         "Belum ada pada prototipe",
         "Belum dikerjakan"],
        ["Penyimpanan hasil pilihan KRS",
         "Tombol Simpan KRS baru menampilkan Snackbar konfirmasi",
         "Sebagian"],
        ["Model data berbasis kelas",
         "Tersedia kelas MataKuliah dan daftar konstanta",
         "Sebagian"],
        ["Basis data",
         "Belum ada; data masih disimpan di dalam kode",
         "Belum dikerjakan"],
        ["NavigationBar dengan empat tujuan",
         "NavigationBar pada halaman utama dengan empat tujuan",
         "Terimplementasi"],
        ["Umpan balik dan pesan galat",
         "Snackbar dan pesan validator pada formulir",
         "Terimplementasi"],
        ["Kolom pencarian",
         "Tersedia pada rancangan dan wireframe halaman Jadwal",
         "Rencana lanjutan"],
    ],
    widths=[4.2, 6.4, 4.4],
    size=9,
)

h("8.5 Langkah Selanjutnya", 2)
par(
    "Dengan tersusunnya diagram alur, kasus penggunaan, struktur "
    "navigasi, model data, wireframe, purwarupa antarmuka, serta "
    "rancangan halaman utama dan halaman pendukung, Tahap 2 dinyatakan "
    "selesai. Langkah berikutnya adalah Tahap 3, yaitu "
    "implementasi rancangan menjadi aplikasi Flutter. Prioritas "
    "implementasi adalah menyelesaikan item pada Tabel 15 yang "
    "berstatus belum dikerjakan, khususnya pemeriksaan batas 24 SKS, "
    "pemeriksaan bentrok jadwal, penyimpanan hasil KRS, dan "
    "pengelolaan data agar dapat diuji pada Tahap 4."
)

# ------------------------------------------------------------------ footer
footer = doc.sections[0].footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("KampusKu - Tahap 2 Perancangan Sistem dan Antarmuka  |  "
               "Halaman ")
r.font.size = Pt(9)
r.font.name = "Times New Roman"
run = fp.add_run()
run.font.size = Pt(9)
run.font.name = "Times New Roman"
f1 = OxmlElement("w:fldChar")
f1.set(qn("w:fldCharType"), "begin")
it = OxmlElement("w:instrText")
it.set(qn("xml:space"), "preserve")
it.text = "PAGE"
f2 = OxmlElement("w:fldChar")
f2.set(qn("w:fldCharType"), "end")
run._r.append(f1)
run._r.append(it)
run._r.append(f2)

# --------------------------------------------------------------- keterangan
KETERANGAN_TABEL = [
    "Pemetaan Kebutuhan Fungsional Tahap 1 ke Aset Rancangan Tahap 2",
    "Prinsip Perancangan dan Penerapannya",
    "Notasi Simbol pada Diagram Alur",
    "Aktor Aplikasi dan Tanggung Jawabnya",
    "Daftar Kasus Penggunaan Aplikasi KampusKu",
    "Relasi Antar Kasus Penggunaan",
    "Aturan Navigasi Antar Halaman",
    "Rute, Komponen, dan Peran Masing-masing Bagian",
    "Definisi Tabel pada Rancangan Basis Data",
    "Relasi Antar Tabel beserta Aturan Referential Integrity",
    "Komponen pada Setiap Sketsa Awal",
    "Sistem Desain pada Purwarupa Antarmuka",
    "Rancangan Halaman Utama: Beranda",
    "Rancangan Halaman Pendukung",
    "Pemetaan Rancangan terhadap Implementasi Prototipe Saat Ini",
]
for i, judul in enumerate(KETERANGAN_TABEL, start=1):
    tbl = doc.tables[i]
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = cap.add_run("Tabel %d. %s" % (i, judul))
    r.bold = True
    r.font.size = Pt(11)
    r.font.name = "Times New Roman"
    r.font.color.rgb = BIRU
    pf = cap.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(4)
    tbl._tbl.addprevious(cap._p)

# -------------------------------------------------------------- properti
doc.core_properties.title = ("Tahap 2 - Perancangan Sistem dan Antarmuka - "
                             "Prototype Sistem Akademik Kampus")
doc.core_properties.author = "Ryan Athallah Subekti"

doc.save(OUT)
print("Tersimpan:", OUT)
print("Paragraf:", len(doc.paragraphs), "| Tabel:", len(doc.tables),
      "| Gambar:", len(doc.inline_shapes))