# -*- coding: utf-8 -*-
"""Buat dokumen Tahap 1 Proyek Akhir (Menentukan Judul dan Topik) format .docx.

Judul proyek: Implementasi Pendekatan Cross-Platform Menggunakan Flutter
untuk Prototipe Sistem Akademikampus.

Luaran Tahap 1 yang dicakup:
1. Judul aplikasi
2. Latar belakang dan permasalahan
3. Tujuan pengembangan aplikasi
4. Identifikasi pengguna aplikasi
5. Kebutuhan fungsional dan nonfungsional
6. Fitur utama aplikasi
7. Deskripsi singkat solusi yang ditawarkan
"""
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = "Project/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus.docx"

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


def par(text, align="justify", italic=False, bold=False, size=12, space_after=6):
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
    """Baris bernomor manual dengan indentasi gantung."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(f"{n}. {text}")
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
    # tandai baris header agar berulang di halaman berikutnya
    trPr = hdr._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    trPr.append(tbl_header)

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


# ------------------------------------------------------------------ kop
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("PROYEK AKHIR  |  MOBILE PROGRAMMING")
r.bold = True
r.font.size = Pt(13)
r.font.color.rgb = BIRU

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("TAHAP 1: MENENTUKAN JUDUL DAN TOPIK APLIKASI")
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
        ["Tanggal", "27 September 2026"],
    ],
    widths=[5.0, 10.0],
    size=11,
)

par(
    "Dokumen ini merupakan luaran Tahap 1 dari tahapan Proyek Akhir, yaitu "
    "tahap menentukan judul dan topik aplikasi mobile. Tahap ini berisi "
    "identifikasi masalah, penentuan sasaran pengguna, analisis kebutuhan "
    "pengguna, serta penentuan fungsi utama aplikasi sebelum masuk ke "
    "perancangan sistem pada Tahap 2.",
    italic=True,
    size=11,
)

# ============================================================ 1. JUDUL
h("1. Judul Aplikasi", 1)
par(
    "Judul proyek yang ditetapkan adalah “Implementasi Pendekatan "
    "Cross-Platform Menggunakan Flutter untuk Prototipe Sistem Akademik "
    "Kampus”. Judul ini menggambarkan dua hal utama, yaitu penerapan "
    "pendekatan cross-platform melalui Flutter agar aplikasi hanya "
    "perlu dikembangkan sekali untuk banyak platform, serta objek "
    "prototipe yang dikembangkan, yaitu sistem informasi akademik kampus."
)

par(
    "Agar prototipe mudah dikenali dan diingat pengguna, aplikasi diberi "
    "nama “KampusKu” dengan keterangan “Sistem Informasi Akademik”. "
    "Ringkasan judul dan topik aplikasi disajikan pada Tabel 1."
)

tabel(
    ["Aspek", "Keterangan"],
    [
        [
            "Judul proyek",
            "Implementasi Pendekatan Cross-Platform Menggunakan Flutter "
            "untuk Prototipe Sistem Akademik Kampus",
        ],
        ["Nama aplikasi (prototipe)", "KampusKu — Sistem Informasi Akademik"],
        [
            "Topik",
            "Prototipe aplikasi sistem informasi akademik kampus bagi mahasiswa",
        ],
        [
            "Objek yang dimodelkan",
            "Data mahasiswa: identitas, jadwal kuliah, mata kuliah, "
            "KRS, nilai, dan pengumuman",
        ],
        ["Teknologi utama", "Flutter dan Dart (Material Design 3)"],
        ["Platform sasaran", "Android, iOS, Web, Windows, macOS, dan Linux"],
    ],
    widths=[4.5, 10.5],
)

# ================================================ 2. LATAR BELAKANG
h("2. Latar Belakang dan Permasalahan", 1)

h("2.1 Latar Belakang", 2)
par(
    "Mahasiswa mengikuti kegiatan akademik yang padat dan dinamis. "
    "Jadwal kuliah dapat berubah, mata kuliah yang diambil setiap "
    "semester berbeda, nilai keluar pada akhir semester, dan berbagai "
    "pengumuman resmi mengenai pengisian KRS, ujian, serta pembayaran "
    "biaya kuliah. Informasi tersebut saat ini tersebar di banyak kanal, "
    "mulai dari portal web kampus, grup pesan instan, papan pengumuman, "
    "hingga penjelasan dari bagian akademik atau dosen. Mahasiswa harus "
    "membuka beberapa sumber hanya untuk memperoleh satu informasi, "
    "misalnya jadwal kuliah hari ini."
)
par(
    "Akses melalui portal web kampus pada perangkat mobile umumnya "
    "kurang nyaman karena tata letaknya dirancang untuk layar lebar dan "
    "sering membutuhkan banyak proses navigasi. Padahal sebagian besar "
    "mahasiswa menggunakan smartphone dan membutuhkan informasi akademik "
    "dalam waktu singkat, misalnya di antara dua kelas, saat menunggu di "
    "kantin, atau sebelum pulang. Akibatnya, pengumuman mengenai tenggat "
    "KRS dan ujian sering terlambat dibaca, mahasiswa kesulitan menentukan "
    "pilihan mata kuliah karena tidak mengetahui jadwal dan batas SKS, "
    "serta hasil nilai dan IPK baru diperiksa ketika membuka situs atau "
    "berkas tertentu."
)
par(
    "Dari sisi pengembangan, membangun aplikasi akademik secara terpisah "
    "untuk Android, iOS, dan web membutuhkan waktu serta biaya yang "
    "besar. Flutter menyediakan solusi cross-platform, yaitu satu basis "
    "kode Dart dapat dijalankan pada banyak platform tanpa menulis ulang "
    "logika aplikasi. Hal inilah yang menjadi alasan pemilihan Flutter "
    "pada proyek ini, dan menjelaskan bagian “cross-platform” pada judul "
    "proyek."
)

h("2.2 Permasalahan", 2)
for i, t in enumerate(
    [
        "Belum ada satu aplikasi yang menyatukan informasi akademik "
        "mahasiswa, yaitu jadwal, KRS, nilai, dan pengumuman, dalam satu "
        "tempat yang mudah diakses.",
        "Informasi akademik tersebar di banyak kanal sehingga sulit "
        "dicari dan sering terlambat diterima oleh mahasiswa.",
        "Pengambilan mata kuliah (KRS) masih dilakukan secara manual "
        "sehingga rawan bentrok jadwal, kelebihan SKS, atau terlewatnya "
        "batas waktu pengisian.",
        "Nilai dan IPK sulit dipantau secara berkala karena mahasiswa "
        "harus membuka situs atau berkas terpisah.",
        "Penyampaian pengumuman akademik, seperti jadwal UTS, batas "
        "pengisian KRS, dan pembayaran biaya kuliah, bergantung pada grup "
        "chat yang mudah tenggelam di antara pesan lain.",
        "Aplikasi akademik yang umumnya tersedia berbasis web desktop "
        "dan tidak responsif untuk perangkat mobile.",
    ],
    start=1,
):
    nomor(t, i)

h("2.3 Dampak Permasalahan bagi Pengguna", 2)
bullet(
    "Keterlambatan informasi menyebabkan mahasiswa tertinggal pengumuman "
    "dan kehilangan tenggat penting."
)
bullet(
    "Pilihan mata kuliah yang tidak tepat menyebabkan bentrok jadwal, "
    "kelebihan SKS, atau semester mundur."
)
bullet(
    "Pemantauan nilai dan IPK yang terlambat menyulitkan mahasiswa "
    "merencanakan studi pada semester berikutnya."
)
bullet(
    "Banyaknya pertanyaan berulang mengenai jadwal, KRS, dan nilai "
    "menambah beban kerja bagian akademik."
)

# ==================================================== 3. TUJUAN
h("3. Tujuan Pengembangan Aplikasi", 1)

h("3.1 Tujuan Umum", 2)
par(
    "Merancang dan membangun prototipe aplikasi sistem informasi akademik "
    "kampus berbasis Flutter yang dapat dijalankan lintas platform, "
    "sehingga mahasiswa dapat memperoleh informasi akademik, yaitu "
    "jadwal, KRS, nilai, dan pengumuman, secara cepat, sederhana, dan "
    "konsisten dari satu aplikasi."
)

h("3.2 Tujuan Khusus", 2)
for i, t in enumerate(
    [
        "Menghasilkan satu basis kode Flutter yang dapat dijalankan pada "
        "Android, iOS, Web, Windows, macOS, dan Linux.",
        "Menyediakan halaman autentikasi (login) sebagai gerbang akses "
        "data akademik mahasiswa.",
        "Menyediakan halaman Beranda yang merangkum identitas mahasiswa, "
        "IPK, semester berjalan, SKS lulus, serta pengumuman akademik.",
        "Menyediakan halaman Jadwal Kuliah yang menampilkan seluruh "
        "mata kuliah aktif beserta hari, jam, dan jumlah SKS.",
        "Menyediakan halaman KRS interaktif untuk memilih mata kuliah, "
        "menghitung total SKS secara otomatis, serta membatasi "
        "pengambilan maksimum 24 SKS per semester.",
        "Menyediakan halaman Nilai (KHS) yang menampilkan riwayat nilai "
        "per mata kuliah beserta IPK kumulatif.",
        "Menerapkan StatefulWidget dan setState() sehingga setiap "
        "perubahan data pada aplikasi langsung tercermin di antarmuka.",
        "Melakukan validasi masukan pengguna dan menampilkan umpan balik "
        "untuk setiap aksi penting.",
        "Menyediakan struktur navigasi yang konsisten sehingga aplikasi "
        "mudah dipahami dan mudah digunakan.",
    ],
    start=1,
):
    nomor(t, i)

# ============================================ 4. IDENTIFIKASI PENGGUNA
h("4. Identifikasi Pengguna Aplikasi", 1)
par(
    "Pengguna aplikasi beserta kebutuhannya diidentifikasi berikut ini "
    "dan disajikan pada Tabel 2."
)

tabel(
    ["Pengguna", "Peran", "Kebutuhan Utama", "Intensitas"],
    [
        [
            "Mahasiswa",
            "Pengguna utama aplikasi",
            "Melihat jadwal, mengisi KRS, memantau nilai dan IPK, "
            "membaca pengumuman",
            "Harian (2–5 kali per hari)",
        ],
        [
            "Dosen Pengampu",
            "Pengguna pendukung",
            "Mengetahui mahasiswa dan kelas yang diampu, memasukkan atau "
            "mengonfirmasi nilai",
            "Mingguan",
        ],
        [
            "Staff atau Admin Akademik",
            "Pengelola data",
            "Mengelola data master, memvalidasi KRS, dan menerbitkan "
            "pengumuman",
            "Harian",
        ],
        [
            "Pembimbing Akademik",
            "Pemantau",
            "Memantau progres mahasiswa bimbingannya, yaitu IPK dan SKS",
            "Mingguan",
        ],
    ],
    widths=[3.2, 3.2, 6.4, 2.2],
)

h("4.1 Karakteristik Pengguna Utama", 2)
bullet(
    "Mahasiswa berusia sekitar 18 sampai 24 tahun, terbiasa menggunakan "
    "smartphone dan sudah mahir memakai aplikasi mobile."
)
bullet(
    "Koneksi internet di lapangan tidak selalu stabil, sehingga "
    "sebagian besar akses dilakukan di luar jaringan kampus."
)
bullet(
    "Penggunaan aplikasi berlangsung singkat, sekitar 1 sampai 3 menit, "
    "di antara kegiatan kuliah."
)
bullet(
    "Sebagian mahasiswa juga memakai tablet atau laptop, sehingga "
    "aplikasi perlu tersedia pada lebih dari satu jenis perangkat."
)

# ================================================ 5. KEBUTUHAN
h("5. Kebutuhan Aplikasi", 1)

h("5.1 Kebutuhan Fungsional", 2)
par(
    "Kebutuhan fungsional menggambarkan kemampuan yang harus disediakan "
    "oleh aplikasi. Daftar kebutuhan fungsional disajikan pada Tabel 3."
)
tabel(
    ["Kode", "Kebutuhan Fungsional", "Sasaran Halaman atau Modul", "Prioritas"],
    [
        [
            "FR-01",
            "Autentikasi pengguna melalui NPM/NIM dan password, disertai "
            "validasi masukan",
            "Login",
            "MVP",
        ],
        [
            "FR-02",
            "Menampilkan dashboard berupa identitas mahasiswa, ringkasan "
            "IPK, semester, SKS lulus, dan pengumuman",
            "Beranda",
            "MVP",
        ],
        [
            "FR-03",
            "Menampilkan daftar mata kuliah aktif beserta kode, nama, "
            "hari, jam, dan SKS",
            "Jadwal",
            "MVP",
        ],
        [
            "FR-04",
            "Memilih dan membatalkan pilihan mata kuliah, menghitung "
            "total SKS otomatis dengan batas maksimum 24 SKS, lalu "
            "menyimpan pilihan",
            "KRS",
            "MVP",
        ],
        [
            "FR-05",
            "Menampilkan riwayat nilai per mata kuliah beserta huruf "
            "nilai dan IPK kumulatif",
            "Nilai",
            "MVP",
        ],
        [
            "FR-06",
            "Memindahkan pengguna antarhalaman Beranda, Jadwal, KRS, dan "
            "Nilai melalui bottom navigation",
            "Struktur navigasi",
            "MVP",
        ],
        [
            "FR-07",
            "Memvalidasi masukan pengguna dan menampilkan pesan galat "
            "bila data tidak valid atau kolom wajib kosong",
            "Login dan KRS",
            "MVP",
        ],
        [
            "FR-08",
            "Menampilkan konfirmasi umpan balik setelah aksi penting, "
            "misalnya penyimpanan KRS",
            "KRS",
            "MVP",
        ],
        [
            "FR-09",
            "Menyediakan fitur keluar yang mengembalikan pengguna ke "
            "halaman login",
            "AppBar",
            "MVP",
        ],
        [
            "FR-10",
            "Mengelola data aplikasi, yaitu menyimpan, memuat, dan "
            "menampilkan data akademik dari sumber data",
            "Seluruh halaman",
            "MVP",
        ],
        [
            "FR-11",
            "Menyediakan pencarian dan penyaringan data pada daftar mata "
            "kuliah dan mahasiswa",
            "Jadwal dan KRS",
            "Pelengkap",
        ],
        [
            "FR-12",
            "Menyinkronkan data dengan server melalui REST API atau "
            "Firebase pada versi lanjutan",
            "Lapisan data",
            "Lanjutan",
        ],
    ],
    widths=[1.6, 7.6, 4.0, 1.8],
)

h("5.2 Kebutuhan Nonfungsional", 2)
par(
    "Kebutuhan nonfungsional menjelaskan kualitas dan karakteristik yang "
    "harus dimiliki aplikasi, bukan fungsi yang disediakan aplikasi. "
    "Daftar kebutuhan nonfungsional disajikan pada Tabel 4."
)
tabel(
    ["Kode", "Aspek", "Deskripsi Kebutuhan"],
    [
        [
            "NFR-01",
            "Cross-platform",
            "Satu basis kode Flutter dapat dijalankan pada Android, iOS, "
            "Web, Windows, macOS, dan Linux.",
        ],
        [
            "NFR-02",
            "Tampilan adaptif",
            "Tata letak menyesuaikan ukuran layar, memakai navigasi bawah "
            "pada ponsel dan tata letak yang lebih luas untuk layar besar.",
        ],
        [
            "NFR-03",
            "Kinerja",
            "Halaman utama tampil kurang dari dua detik; daftar panjang "
            "ditampilkan dengan ListView.builder agar hemat memori.",
        ],
        [
            "NFR-04",
            "Kemudahan penggunaan",
            "Antarmuka sederhana berbahasa Indonesia, alur utama selesai "
            "dengan maksimal tiga sentuhan, dan setiap ikon disertai label.",
        ],
        [
            "NFR-05",
            "Keamanan",
            "Password tidak ditampilkan apa adanya, masukan divalidasi, "
            "dan tidak disimpan dalam bentuk terbuka.",
        ],
        [
            "NFR-06",
            "Keandalan",
            "Aplikasi tidak berhenti mendadak saat data kosong atau tidak "
            "ditemukan; kondisi tersebut ditangani dengan pesan yang jelas.",
        ],
        [
            "NFR-07",
            "Privasi data",
            "Hanya menampilkan data akademik milik pengguna yang sedang "
            "masuk ke aplikasi.",
        ],
        [
            "NFR-08",
            "Kemudahan pemeliharaan",
            "Kode terstruktur dengan pemisahan model data, logika, dan "
            "tampilan, serta pilihan widget sesuai kebutuhan halaman.",
        ],
        [
            "NFR-09",
            "Keterbacaan",
            "Teks berukuran memadai dengan kontras yang jelas agar nyaman "
            "dibaca oleh semua pengguna.",
        ],
        [
            "NFR-10",
            "Ketahanan terhadap koneksi",
            "Versi prototipe memakai data lokal sehingga aplikasi tetap "
            "dapat dibuka tanpa koneksi internet.",
        ],
    ],
    widths=[1.6, 3.4, 10.0],
)

# ================================================ 6. FITUR UTAMA
h("6. Daftar Fitur Utama Aplikasi", 1)
par(
    "Berdasarkan kebutuhan fungsional di atas, fitur utama aplikasi "
    "ditetapkan seperti pada Tabel 5."
)
tabel(
    ["No", "Fitur Utama", "Deskripsi Singkat", "Halaman", "Status"],
    [
        [
            "1",
            "Login dan Autentikasi",
            "Masuk menggunakan NPM/NIM dan password; masukan divalidasi "
            "sebelum halaman utama ditampilkan.",
            "Login",
            "Terimplementasi",
        ],
        [
            "2",
            "Dashboard Beranda",
            "Menampilkan kartu identitas mahasiswa, ringkasan IPK, "
            "semester berjalan, SKS lulus, dan daftar pengumuman akademik.",
            "Beranda",
            "Terimplementasi",
        ],
        [
            "3",
            "Jadwal Kuliah",
            "Menampilkan seluruh mata kuliah aktif beserta kode, nama, "
            "hari, jam, dan SKS.",
            "Jadwal",
            "Terimplementasi",
        ],
        [
            "4",
            "KRS Interaktif",
            "Memilih mata kuliah melalui centang; total SKS dihitung "
            "otomatis dan dibandingkan dengan batas 24 SKS; pilihan "
            "disimpan melalui tombol Simpan KRS.",
            "KRS",
            "Terimplementasi",
        ],
        [
            "5",
            "Nilai dan IPK",
            "Menampilkan daftar nilai per mata kuliah dengan huruf nilai "
            "serta kartu ringkasan IPK.",
            "Nilai",
            "Terimplementasi",
        ],
        [
            "6",
            "Navigasi Bottom Bar",
            "Empat tab utama, yaitu Beranda, Jadwal, KRS, dan Nilai, "
            "beserta tombol keluar pada AppBar.",
            "Seluruh aplikasi",
            "Terimplementasi",
        ],
        [
            "7",
            "Pencarian dan Filter",
            "Pencarian serta penyaringan daftar data untuk memudahkan "
            "mahasiswa menemukan informasi tertentu.",
            "Jadwal dan KRS",
            "Rencana lanjutan",
        ],
        [
            "8",
            "Sinkronisasi Data",
            "Pengambilan data dari REST API atau Firebase agar data selalu "
            "terbaru.",
            "Lapisan data",
            "Rencana lanjutan",
        ],
    ],
    widths=[1.0, 3.2, 6.6, 2.6, 2.0],
)

# ================================================ 7. SOLUSI
h("7. Deskripsi Singkat Solusi yang Ditawarkan", 1)
par(
    "Solusi yang ditawarkan adalah prototipe aplikasi sistem informasi "
    "akademik kampus bernama KampusKu yang menyatukan seluruh informasi "
    "akademik mahasiswa dalam satu aplikasi. Aplikasi dibuka melalui "
    "halaman login yang memvalidasi NPM/NIM dan password, kemudian "
    "menampilkan halaman utama dengan bottom navigation yang menghubungkan "
    "empat halaman, yaitu Beranda, Jadwal, KRS, dan Nilai."
)
par(
    "Halaman Beranda menampilkan kartu identitas mahasiswa disertai "
    "ringkasan IPK, semester berjalan, dan SKS lulus, serta daftar "
    "pengumuman akademik. Halaman Jadwal menampilkan seluruh mata kuliah "
    "aktif lengkap dengan hari, jam, dan SKS. Halaman KRS memungkinkan "
    "mahasiswa memilih mata kuliah dengan menyentuh centang; total SKS "
    "dihitung secara otomatis dan dibandingkan dengan batas maksimum 24 "
    "SKS, kemudian pilihan disimpan ketika tombol Simpan KRS ditekan. "
    "Halaman Nilai menampilkan riwayat nilai setiap mata kuliah beserta "
    "IPK kumulatif. Setiap perubahan data, khususnya pemilihan mata "
    "kuliah pada halaman KRS, diproses melalui setState() sehingga "
    "antarmuka dibangun ulang secara otomatis dan selalu sesuai dengan "
    "data terbaru."
)
par(
    "Seluruh kemampuan tersebut dibangun menggunakan satu basis kode "
    "Flutter. Aplikasi yang sama dapat dijalankan pada Android, iOS, "
    "Web, Windows, macOS, dan Linux tanpa menulis ulang logika, sehingga "
    "sesuai dengan pendekatan cross-platform yang menjadi tema pada judul "
    "proyek. Kesesuaian antara permasalahan dan solusi yang ditawarkan "
    "disajikan pada Tabel 6."
)

tabel(
    ["Permasalahan", "Solusi yang Ditawarkan"],
    [
        [
            "Informasi akademik tersebar di banyak kanal",
            "Disatukan dalam satu aplikasi, yaitu halaman Beranda, "
            "Jadwal, KRS, dan Nilai.",
        ],
        [
            "Portal web kampus kurang nyaman dibuka di ponsel",
            "Antarmuka ramah ponsel yang dapat dijalankan di Android dan "
            "iOS maupun melalui browser.",
        ],
        [
            "Pengambilan KRS secara manual rawan bentrok dan kelebihan SKS",
            "Halaman KRS dengan centang mata kuliah, penghitungan total "
            "SKS otomatis, dan batas 24 SKS.",
        ],
        [
            "Nilai dan IPK sulit dipantau",
            "Halaman Nilai menampilkan riwayat nilai per mata kuliah "
            "beserta IPK kumulatif.",
        ],
        [
            "Pengumuman akademik terlambat dibaca",
            "Daftar pengumuman akademik ditampilkan langsung pada halaman "
            "Beranda.",
        ],
        [
            "Pengembangan terpisah untuk setiap platform",
            "Satu basis kode Flutter untuk enam platform sasaran.",
        ],
    ],
    widths=[6.0, 9.0],
)

h("7.1 Batasan Prototipe", 2)
bullet(
    "Data pada prototipe masih berupa data contoh yang disimpan di dalam "
    "kode, belum terhubung ke server atau basis data."
)
bullet(
    "Proses login belum melakukan verifikasi terhadap server, sehingga "
    "belum terdapat autentikasi yang sesungguhnya."
)
bullet(
    "Belum tersedia notifikasi dorongan (push notification) dan "
    "pembaruan data secara otomatis."
)
bullet(
    "Uji fungsional kepada pengguna secara langsung akan dilaksanakan "
    "pada Tahap 4 pengujian."
)

h("7.2 Teknologi dan Alat yang Digunakan", 2)
par("Komponen utama yang digunakan disajikan pada Tabel 7.")
tabel(
    ["Komponen", "Peran dalam Proyek"],
    [
        [
            "Flutter SDK",
            "Kerangka kerja cross-platform untuk membangun antarmuka dan "
            "logika aplikasi",
        ],
        ["Dart", "Bahasa pemrograman yang digunakan untuk seluruh kode aplikasi"],
        ["Material Design 3", "Standar tampilan agar konsisten dan mudah digunakan"],
        [
            "NavigationBar dan Navigator",
            "Navigasi antarhalaman dan perpindahan tab",
        ],
        [
            "ListView dan StatefulWidget",
            "Menampilkan daftar data dinamis serta mengelola perubahan state",
        ],
        ["Data contoh", "Sumber data prototipe sebelum tersedia basis data atau API"],
        ["flutter_test", "Pengujian otomatis terhadap fungsi utama aplikasi"],
        ["Visual Studio Code", "Alat pengembangan (editor) kode aplikasi"],
    ],
    widths=[4.5, 10.5],
)

h("7.3 Langkah Selanjutnya", 2)
par(
    "Dengan tersusunnya judul aplikasi, latar belakang, tujuan, "
    "identifikasi pengguna, kebutuhan fungsional dan nonfungsional, fitur "
    "utama, serta solusi yang ditawarkan, Tahap 1 dinyatakan selesai. "
    "Langkah berikutnya adalah Tahap 2, yaitu perancangan sistem dan "
    "antarmuka yang mencakup diagram alur aplikasi, kasus penggunaan, "
    "struktur navigasi, model data, serta wireframe setiap halaman."
)

# ------------------------------------------------------------------ footer
footer = doc.sections[0].footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("KampusKu - Tahap 1 Menentukan Judul dan Topik  |  Halaman ")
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

# -------------------------------------------------------------- properti
# Keterangan tabel (nomor dan judul) diletakkan di atas setiap tabel konten,
# mengikuti konvensi penulisan ilmiah. Tabel identitas pada kop tidak diberi
# nomor karena bagian itu merupakan kop dokumen, bukan tabel isi.
KETERANGAN_TABEL = [
    "Ringkasan Judul dan Topik Aplikasi",
    "Identifikasi Pengguna dan Kebutuhannya",
    "Daftar Kebutuhan Fungsional Aplikasi",
    "Daftar Kebutuhan Nonfungsional Aplikasi",
    "Daftar Fitur Utama Aplikasi",
    "Kesesuaian Permasalahan dan Solusi yang Ditawarkan",
    "Teknologi dan Alat yang Digunakan",
]
for i, judul in enumerate(KETERANGAN_TABEL, start=1):
    tbl = doc.tables[i]  # tabel[0] adalah tabel identitas pada kop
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

doc.core_properties.title = (
    "Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus"
)
doc.core_properties.author = "Ryan Athallah Subekti"

doc.save(OUT)
print("Tersimpan:", OUT)
print("Paragraf:", len(doc.paragraphs), "| Tabel:", len(doc.tables))