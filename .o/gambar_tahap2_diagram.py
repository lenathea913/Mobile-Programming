# -*- coding: utf-8 -*-
"""Generate seluruh diagram Tahap 2 (KampusKu).

Tata letak ditulis eksplisit memakai koordinat 0..100 agar tidak ada kotak yang
bertumpuk. Konvensi: alur utama di tengah, cabang keluar ke sisi, dan satu
saluran balik di tepi untuk semua kondisi gagal.
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import gambar_tahap2_lib as g  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle  # noqa: E402

OUT = os.path.join("Project", "gambar_tahap2")
os.makedirs(OUT, exist_ok=True)


def p(nama):
    return os.path.join(OUT, nama)


# ------------------------------------------------------------------ utilitas
def rantai(ax, x, ys, w, h, jenis, teks, warna=None, fs=8.4):
    """Gambar rantai node vertikal + panah turun.

    warna: list optional berisi (fill, tepi) per node untuk menyorot langkah
    penting. Mengembalikan daftar (x, titik_atas, titik_bawah).
    """
    titik = []
    for i, (y, k, t) in enumerate(zip(ys, jenis, teks)):
        fc, ec = warna[i] or (None, None)
        if k == "awal":
            lebar = max(24.0, len(t) * 1.55 + 9.0)
            g.awal_akhir(ax, x, y, lebar, 4.8, t, fs=fs - 0.4)
            titik.append((x, y + 2.4, x, y - 2.4))
        elif k == "kep":
            g.ketaksamaan(ax, x, y, w, h, t, fs=fs)
            titik.append((x, y + h / 2, x, y - h / 2))
        else:
            g.process(ax, x, y, w, h, t, fs=fs, fc=fc or g.PUTIH,
                      ec=ec or g.BIRU)
            titik.append((x, y + h / 2, x, y - h / 2))
    for i in range(len(titik) - 1):
        g.garis(ax, (x, titik[i + 1][2]), (x, titik[i][1]), lw=1.2, head=8)
    return titik


def ya_label(ax, x, titik, i, geser=4.2, fs=6.6):
    """Label 'Ya' di tengah celah antara node i+1 dan node i."""
    y = (titik[i + 1][2] + titik[i][1]) / 2
    g.label_arah(ax, x + geser, y, "Ya", fs=fs, color=g.HIJAU)


def catatan(ax, teks, y=2.5):
    ax.text(50, y, teks, fontsize=6.0, color=g.ABU, ha="center", va="center")


# ======================================================================
# 1. DIAGRAM ALUR LOGIN
# ======================================================================
def alur_login():
    fig, ax = g.kanvas(p("alur_login.png"), w=9.4, h=11.0)
    x, w, h = 46, 40, 6.0
    ys = [88, 79, 70, 61, 52, 43, 34, 25]
    jenis = ["awal", "proses", "proses", "kep", "proses", "kep", "proses", "awal"]
    teks = ["Mulai",
            "Menampilkan halaman Login",
            "Pengguna mengisi NPM/NIM dan password",
            "NPM dan password terisi?",
            "Memeriksa kredensial pada data contoh",
            "Kredensial sesuai?",
            "Menampilkan Halaman Utama aplikasi",
            "Selesai"]
    warna = [None] * 8
    warna[6] = ("#E8F5E9", g.HIJAU)
    titik = rantai(ax, x, ys, w, h, jenis, teks, warna=warna)
    for i in range(len(titik) - 1):
        ya_label(ax, x, titik, i)

    # satu kotak galat gabungan di sisi kanan
    ex, ew, eh = 83, 24, 13
    g.process(ax, ex, 52, ew, eh,
              "Menampilkan pesan galat:\n1. kolom kosong\n"
              "2. NPM atau password salah",
              fs=7.0, fc="#FDECEA", ec=g.MERAH)
    g.garis(ax, (x + w / 2, 61), (ex, 61))
    g.label_arah(ax, 68.6, 62.1, "Tidak", fs=6.2)
    g.garis(ax, (ex, 61), (ex, 52 + eh / 2))
    g.garis(ax, (x + w / 2, 43), (ex, 43), ls="--")
    g.label_arah(ax, 68.6, 44.1, "Tidak", fs=6.2)
    g.garis(ax, (ex, 43), (ex, 52 - eh / 2), ls="--")
    # saluran balik ke formulir
    g.garis(ax, (ex + ew / 2, 52), (98.5, 52), ls="--", color=g.MERAH)
    g.garis(ax, (98.5, 52), (98.5, 70), ls="--", color=g.MERAH)
    g.garis(ax, (98.5, 70), (x + w / 2, 70), ls="--", color=g.MERAH)

    catatan(ax, "Garis putus-putus merah = alur kembali untuk memperbaiki "
                "masukan pengguna", y=17)
    g.judul(ax, "Gambar 1. Diagram Alur Login dan Autentikasi", fs=10)
    return g.simpan(fig, p("alur_login.png"))


# ======================================================================
# 2. DIAGRAM ALUR UMUM APLIKASI
# ======================================================================
def alur_umum():
    fig, ax = g.kanvas(p("alur_umum.png"), w=9.4, h=11.0)
    x, w, h = 48, 46, 6.0
    ys = [88, 79, 70, 61, 52, 43, 34, 25, 16, 7]
    jenis = ["awal", "proses", "proses", "proses", "kep", "proses", "kep",
             "proses", "proses", "awal"]
    teks = ["Mulai: pengguna berhasil masuk",
            "Menampilkan Halaman Utama pada tab Beranda",
            "Beranda menampilkan identitas, IPK, SKS lulus, dan pengumuman",
            "Pengguna berpindah tab melalui NavigationBar",
            "Tab yang dipilih?",
            "Menampilkan isi halaman sesuai tab yang dipilih",
            "Pengguna menekan ikon keluar?",
            "Mengosongkan sesi pengguna",
            "Kembali ke Halaman Login",
            "Selesai"]
    warna = [None] * 10
    warna[1] = ("#E8F5E9", g.HIJAU)
    warna[2] = ("#E8F5E9", g.HIJAU)
    warna[7] = ("#FFF3E0", g.ORANYE)
    warna[8] = ("#FFF3E0", g.ORANYE)
    titik = rantai(ax, x, ys, w, h, jenis, teks, warna=warna)
    for i in range(len(titik) - 1):
        ya_label(ax, x, titik, i, geser=4.6)

    # tombol keluar: tidak -> kembali memilih tab
    g.garis(ax, (x + w / 2, 34), (88, 34), color=g.HIJAU)
    g.label_arah(ax, 82, 35.3, "Tidak", fs=6.6, color=g.HIJAU)
    g.garis(ax, (88, 34), (88, 61), color=g.HIJAU)
    g.garis(ax, (88, 61), (x + w / 2, 61), color=g.HIJAU)

    g.judul(ax, "Gambar 2. Diagram Alur Umum Aplikasi KampusKu", fs=10)
    return g.simpan(fig, p("alur_umum.png"))


# ======================================================================
# 3. DIAGRAM ALUR KRS
# ======================================================================
def alur_krs():
    fig, ax = g.kanvas(p("alur_krs.png"), w=9.4, h=12.0)
    x, w, h = 46, 40, 6.0
    ys = [90, 81.5, 73, 64.5, 54.5, 43.5, 33.5, 24.5, 15.5, 6.5]
    jenis = ["awal", "proses", "proses", "proses", "kep", "kep", "proses",
             "kep", "proses", "proses"]
    teks = ["Mulai: pengguna membuka tab KRS",
            "Menampilkan daftar mata kuliah yang dapat dipilih",
            "Pengguna mencentang mata kuliah",
            "Menghitung total SKS secara otomatis",
            "Total SKS tidak melebihi 24?",
            "Ada bentrok jadwal dengan pilihan lain?",
            "Menampilkan ringkasan pilihan KRS",
            "Pengguna menekan tombol Simpan KRS?",
            "Menyimpan data KRS ke penyimpanan lokal",
            "Menampilkan Snackbar konfirmasi"]
    warna = [None] * 10
    for idx in (6, 8, 9):
        warna[idx] = ("#E8F5E9", g.HIJAU)
    titik = rantai(ax, x, ys, w, h, jenis, teks, warna=warna, fs=8.2)
    for i in range(len(titik) - 1):
        ya_label(ax, x, titik, i, geser=4.4)

    # tiga kondisi gagal di sisi kanan, satu saluran balik
    eks = [(54.5, 9, "Menampilkan peringatan batas 24 SKS\ndan tidak menambah pilihan"),
           (43.5, 9, "Menampilkan peringatan bentrok jadwal\ndan menandai mata kuliah"),
           (24.5, 9, "Kembali ke pemilihan mata kuliah\nuntuk diperbaiki")]
    ex, ew = 82, 24
    for ye, hh, tt in eks:
        g.process(ax, ex, ye, ew, hh, tt, fs=6.8, fc="#FDECEA", ec=g.MERAH)
        g.garis(ax, (x + w / 2, ye), (ex - ew / 2, ye))
        g.label_arah(ax, 68.8, ye + 1.1, "Tidak", fs=6.2)
        # ke saluran balik di tepi kanan
        g.garis(ax, (ex + ew / 2, ye), (98.5, ye), ls="--", color=g.MERAH)
    g.garis(ax, (98.5, 24.5), (98.5, 73), ls="--", color=g.MERAH)
    g.garis(ax, (98.5, 73), (x + w / 2, 73), ls="--", color=g.MERAH)

    catatan(ax, "Garis putus-putus merah = alur kembali ke pemilihan mata "
                "kuliah untuk diperbaiki", y=1.0)

    g.judul(ax, "Gambar 3. Diagram Alur Terperinci Pengambilan Mata Kuliah",
            fs=10)
    return g.simpan(fig, p("alur_krs.png"))


# ======================================================================
# 4. DIAGRAM KASUS PENGGUNAAN
# ======================================================================
def use_case():
    fig, ax = g.kanvas(p("use_case.png"), w=12.6, h=8.8)
    g.batas(ax, 18, 3, 72, 89, "Sistem KampusKu")

    g.aktor(ax, 8, 50, "Mahasiswa", w=13, h=18)
    g.aktor(ax, 93, 76, "Staff /\nAdmin", w=12, h=15, fs=6.2)
    g.aktor(ax, 93, 22, "Server\nAkademik", w=12, h=15, fs=6.2)

    # kolom kiri: seluruh kasus penggunaan mahasiswa
    kx, kw = 40, 28
    kiri = [(84, "UC-01", "Masuk ke aplikasi"),
            (74.5, "UC-02", "Melihat ringkasan akademik"),
            (65, "UC-03", "Melihat jadwal kuliah"),
            (55.5, "UC-04", "Memilih mata kuliah (KRS)"),
            (46, "UC-05", "Memvalidasi total SKS dan jadwal"),
            (36.5, "UC-06", "Menyimpan KRS"),
            (27, "UC-07", "Melihat nilai dan IPK"),
            (17.5, "UC-08", "Membaca pengumuman"),
            (8, "UC-12", "Keluar dari aplikasi")]
    for y, kode, nama in kiri:
        fc = "#E8F5E9" if kode == "UC-08" else g.BIRU_LIGHT
        g.oval(ax, kx, y, kw, 8.2, "%s  %s" % (kode, nama), fc=fc, fs=6.6)
        g.garis(ax, (14.5, 50), (kx - kw / 2, y), lw=0.7, color=g.BIRU_MID,
                head=7)

    # kolom kanan: kasus penggunaan aktor pendukung
    sx, sw = 72, 26
    kanan = [(80, "UC-09", "Mengelola data master", "#E8F5E9"),
             (62, "UC-10", "Memasukkan nilai", "#E8F5E9"),
             (44, "UC-11", "Menyinkronkan data", "#FFF3E0"),
             (26, "UC-13", "Memantau nilai mahasiswa", "#E8F5E9")]
    for y, kode, nama, fc in kanan:
        g.oval(ax, sx, y, sw, 9.2, "%s  %s" % (kode, nama), fc=fc, fs=6.6)
    g.garis(ax, (88, 74), (sx + sw / 2, 62), lw=0.7, color=g.HIJAU, head=7)
    g.garis(ax, (88, 74), (sx + sw / 2, 44), lw=0.7, color=g.HIJAU, head=7)
    g.garis(ax, (88, 74), (sx + sw / 2, 80), lw=0.7, color=g.HIJAU, head=7)
    g.garis(ax, (88, 26), (sx + sw / 2, 26), lw=0.7, color=g.ORANYE, head=7)
    g.garis(ax, (88, 26), (sx + sw / 2, 44), lw=0.7, color=g.ORANYE, head=7)

    # relasi antar kasus penggunaan pada kolom kiri
    for y1, y2, label in ((55.5, 46.0, "<<include>>"),
                          (46.0, 36.5, "<<extend>>")):
        g.garis(ax, (kx, y1 - 4.1), (kx, y2 + 4.1), ls="--", color=g.MERAH,
                head=6)
        ax.text(kx + 1.6, (y1 + y2) / 2, label, fontsize=5.4, color=g.MERAH,
                ha="left", va="center")

    catatan(ax, "Garis biru = relasi aktor   |   Garis hijau = Staff/Admin   "
                "|   Garis oranye = Server   |   Garis putus merah = "
                "<<include>> dan <<extend>>", y=-1.5)
    g.judul(ax, "Gambar 4. Diagram Kasus Penggunaan Aplikasi KampusKu", fs=10)
    return g.simpan(fig, p("use_case.png"))


# ======================================================================
# 5. DIAGRAM AKTIVITAS
# ======================================================================
def aktivitas():
    fig, ax = g.kanvas(p("aktivitas.png"), w=9.6, h=8.6)

    M, S, D = 16.5, 49.5, 82.5
    lajur = [(2, 31, "Mahasiswa", g.BIRU_LIGHT),
             (33, 66, "Sistem", "#E8F5E9"),
             (68, 98, "Penyimpanan Data", "#FFF3E0")]
    for x1, x2, nama, warna in lajur:
        ax.add_patch(Rectangle((x1, 3), x2 - x1, 86, linewidth=0.9,
                               edgecolor=warna, facecolor=warna, alpha=0.40,
                               zorder=0))
        ax.text((x1 + x2) / 2, 91.5, nama, ha="center", va="center",
                fontsize=7.0, color=g.BIRU, fontweight="bold")

    g.awal_akhir(ax, M, 84, 15, 4.4, "Mulai", fs=7.2)
    g.process(ax, S, 77, 28, 6.0, "Menampilkan formulir Login", fs=7.0)
    g.process(ax, M, 68.5, 28, 6.0, "Mengisi NPM/NIM\ndan password", fs=7.0)
    g.ketaksamaan(ax, S, 59.5, 28, 5.5, "Validasi masukan berhasil?", fs=7.0)
    g.process(ax, M, 50, 28, 6.5, "Membuka tab KRS dan\nmencentang mata kuliah",
              fs=7.0)
    g.process(ax, S, 43, 28, 6.0, "Menghitung total SKS", fs=7.0,
              fc="#E8F5E9", ec=g.HIJAU)
    g.ketaksamaan(ax, S, 34, 28, 5.5, "Total SKS dan jadwal valid?", fs=7.0)
    g.process(ax, D, 25, 28, 6.0, "Menyimpan data KRS", fs=7.0)
    g.process(ax, S, 16, 28, 6.0, "Menampilkan Snackbar konfirmasi", fs=7.0,
              fc="#E8F5E9", ec=g.HIJAU)
    g.awal_akhir(ax, S, 7.5, 15, 4.4, "Selesai", fs=7.2)

    # alur utama
    g.garis(ax, (M, 81.8), (S, 80.0), lw=1.1, head=8)
    g.garis(ax, (S, 74.0), (M, 71.5), lw=1.1, head=8)
    g.garis(ax, (M, 65.5), (S, 62.3), lw=1.1, head=8)
    g.garis(ax, (S, 56.8), (M, 53.3), lw=1.1, head=8)
    g.label_arah(ax, 36, 55.5, "Ya", fs=6.6, color=g.HIJAU)
    g.garis(ax, (M, 46.8), (S, 46.0), lw=1.1, head=8)
    g.garis(ax, (S, 40.0), (S, 36.8), lw=1.1, head=8)
    g.garis(ax, (S, 31.3), (D, 28.0), lw=1.1, head=8)
    g.label_arah(ax, 68, 30.0, "Ya", fs=6.6, color=g.HIJAU)
    g.garis(ax, (D, 22.0), (S, 19.0), lw=1.1, head=8)
    g.garis(ax, (S, 13.0), (S, 9.7), lw=1.1, head=8)

    # dua cabang gagal di lajur mahasiswa
    for ye, teks, kembali in ((59.5, "Menampilkan pesan galat", 65.5),
                              (34.0, "Memperbaiki pilihan KRS", 46.8)):
        g.process(ax, M, ye, 27, 5.5, teks, fs=6.8, fc="#FDECEA",
                  ec=g.MERAH)
        g.garis(ax, (S - 14, ye), (M + 13.5, ye), lw=0.9, ls="--",
                color=g.MERAH, head=7)
        g.label_arah(ax, 33.5, ye + 1.3, "Tidak", fs=6.2)
        g.garis(ax, (M, ye + 2.75), (M, kembali), ls="--", color=g.MERAH,
                head=7)

    catatan(ax, "Lajur menunjukkan siapa yang bertanggung jawab; alur "
                "berlangsung dari atas ke bawah.", y=-1.0)
    g.judul(ax, "Gambar 5. Diagram Aktivitas Pengambilan Mata Kuliah", fs=10,
            y=99)
    return g.simpan(fig, p("aktivitas.png"))


# ======================================================================
# 6. STRUKTUR NAVIGASI
# ======================================================================
def navigasi():
    fig, ax = g.kanvas(p("navigasi.png"), w=10.4, h=9.0)

    g.kotak(ax, 50, 89, 32, 7.6, "Halaman Login\n(LoginScreen)", fc="#EEEEEE",
            ec=g.ABU, fs=8.2, bold=True)
    g.kotak(ax, 50, 66, 40, 8.4, "Halaman Utama\n(HomeScreen) + NavigationBar",
            fc=g.BIRU_LIGHT, ec=g.BIRU, fs=8.2, bold=True)
    g.garis(ax, (50, 85.2), (50, 70.2), lw=1.2, head=8)
    ax.text(51.5, 77.5, "pushReplacement\nsetelah validasi", fontsize=6.0,
            color=g.BIRU, ha="left", va="center", linespacing=1.2)

    xs = [12.5, 37.5, 62.5, 87.5]
    label = ["Beranda", "Jadwal", "KRS", "Nilai"]
    kode = ["BerandaTab", "JadwalTab", "KrsTab", "NilaiTab"]
    sub = {
        "Beranda": ["Kartu identitas mahasiswa",
                    "Kartu IPK, semester, SKS",
                    "Daftar pengumuman"],
        "Jadwal": ["Daftar mata kuliah",
                   "Kode, nama, hari, jam, SKS"],
        "KRS": ["Ringkasan total SKS", "Daftar centang",
                "Tombol Simpan KRS", "Snackbar konfirmasi"],
        "Nilai": ["Kartu ringkasan IPK", "Daftar nilai per mata kuliah"],
    }

    g.garis(ax, (50, 61.8), (50, 55.0), lw=1.0)
    g.garis(ax, (12.5, 55.0), (87.5, 55.0), lw=1.0)
    for i, x in enumerate(xs):
        g.garis(ax, (x, 55.0), (x, 50.0), lw=1.0)
        g.kotak(ax, x, 45.5, 23, 9.0, "%s\n(%s)" % (label[i], kode[i]),
                fc=g.PUTIH, ec=g.BIRU_MID, fs=7.0, bold=True)
    ax.text(50, 57.6, "perpindahan tab memakai setState, tanpa rute baru",
            fontsize=6.0, color=g.BIRU, ha="center", va="center")

    for x, lb, it_list in zip(xs, label, (sub[k] for k in label)):
        g.garis(ax, (x, 41.0), (x, 36.0), lw=0.8, ls="--", color=g.ABU)
        g.garis(ax, (x - 10.5, 36.0), (x + 10.5, 36.0), lw=0.8, ls="--",
                color=g.ABU)
        items = it_list
        for i, it in enumerate(items):
            yy = 32.0 - i * 5.0
            g.kotak(ax, x, yy, 21.5, 3.8, it, fc="#FAFAFA", ec=g.ABU_TEPI,
                    fs=5.4, radius=0.4)

    g.kotak(ax, 50, 6.5, 44, 7.0, "Kembali ke Halaman Login\n(ikon keluar pada AppBar)",
            fc="#FFF3E0", ec=g.ORANYE, fs=7.4)
    g.garis(ax, (70, 66), (99, 66), lw=0.9, ls="--", color=g.ORANYE)
    g.garis(ax, (99, 66), (99, 10), lw=0.9, ls="--", color=g.ORANYE)
    g.garis(ax, (99, 10), (72, 10), lw=0.9, ls="--", color=g.ORANYE)
    ax.text(88.0, 30.0, "berlaku di\nsemua tab", fontsize=5.8, color=g.ORANYE,
            ha="center", va="center", linespacing=1.25)

    g.judul(ax, "Gambar 6. Struktur Navigasi Aplikasi KampusKu", fs=10)
    return g.simpan(fig, p("navigasi.png"))


# ======================================================================
# 7. ERD
# ======================================================================
def erd():
    fig, ax = g.kanvas(p("erd.png"), w=12.6, h=9.0)

    def entitas(x, y, w, nama, kolom, baris=2.55):
        tinggi = 3.4 + len(kolom) * baris
        ax.add_patch(FancyBboxPatch(
            (x - w / 2, y - tinggi / 2), w, tinggi,
            boxstyle="round,pad=0,rounding_size=0.5",
            linewidth=1.3, edgecolor=g.BIRU, facecolor=g.PUTIH, zorder=3))
        ax.add_patch(Rectangle((x - w / 2, y + tinggi / 2 - 3.2), w, 3.2,
                               linewidth=0, facecolor=g.BIRU, zorder=4))
        ax.text(x, y + tinggi / 2 - 1.6, nama, ha="center", va="center",
                fontsize=7.4, color=g.PUTIH, fontweight="bold", zorder=5)
        for i, (k, t) in enumerate(kolom):
            yy = y + tinggi / 2 - 5.0 - i * baris
            pk = k.endswith("*")
            ax.text(x - w / 2 + 1.1, yy, k, ha="left", va="center",
                    fontsize=6.0, color=g.TEKS, zorder=5,
                    fontweight="bold" if pk else "normal")
            ax.text(x + w / 2 - 1.1, yy, t, ha="right", va="center",
                    fontsize=5.4, color=g.ABU, zorder=5)
        return tinggi / 2

    entitas(14, 74, 25, "mahasiswa",
            [("npm*", "varchar(12)"), ("password", "varchar(255)"),
             ("nama", "varchar(80)"), ("prodi", "varchar(40)"),
             ("semester", "int"), ("ipk", "decimal(3,2)")])
    entitas(50, 78, 25, "mata_kuliah",
            [("kode_mk*", "varchar(10)"), ("nama_mk", "varchar(100)"),
             ("sks", "tinyint"), ("semester_muncul", "tinyint")])
    entitas(86, 78, 24, "jadwal",
            [("id_jadwal*", "int"), ("kode_mk", "FK -> mata_kuliah"),
             ("hari", "enum"), ("jam_mulai", "time"), ("ruang", "varchar(20)")])
    entitas(40, 40, 25, "krs",
            [("id_krs*", "int"), ("npm", "FK -> mahasiswa"),
             ("kode_mk", "FK -> mata_kuliah"), ("semester", "int"),
             ("status", "enum"), ("tgl_simpan", "datetime")])
    entitas(78, 40, 24, "nilai",
            [("id_nilai*", "int"), ("npm", "FK -> mahasiswa"),
             ("kode_mk", "FK -> mata_kuliah"), ("huruf", "char(2)"),
             ("bobot", "decimal(3,2)")])
    entitas(12, 36, 22, "pengumuman",
            [("id_peng*", "int"), ("judul", "varchar(120)"),
             ("isi", "text"), ("tgl", "date")])

    def rel(p1, p2, label, ls="-", dx=0, dy=0):
        g.garis(ax, p1, p2, lw=1.0, ls=ls, head=7)
        ax.text((p1[0] + p2[0]) / 2 + dx, (p1[1] + p2[1]) / 2 + dy, label,
                fontsize=5.6, color=g.BIRU, ha="center", va="center",
                zorder=6,
                bbox=dict(boxstyle="round,pad=0.15", fc=g.PUTIH, ec="none",
                          alpha=0.9))

    rel((26.5, 64.7), (29.0, 50.5), "1 : N", dx=4.0, dy=0)
    rel((62.5, 72.0), (74.0, 72.0), "1 : N", dy=2.4)
    rel((52.5, 40.0), (66.0, 40.0), "N : N", dy=3.2)
    rel((23.0, 36.0), (27.5, 36.0), "1 : N", dy=2.6)
    rel((40.0, 49.3), (46.0, 71.2), "N : 1", ls="--", dx=3.6, dy=0)
    rel((33.0, 49.3), (42.0, 71.2), "N : 1", ls="--", dx=-3.6, dy=0)
    rel((74.0, 48.2), (76.0, 69.9), "N : 1", ls="--", dx=4.2, dy=0)

    ax.text(50, 4, "Solid = relasi data yang dipakai prototipe   |   "
                   "Putus-putus = relasi untuk pengembangan lanjutan",
            fontsize=5.8, color=g.ABU, ha="center")

    g.judul(ax, "Gambar 7. Rancangan Basis Data Aplikasi KampusKu", fs=10)
    return g.simpan(fig, p("erd.png"))


# ======================================================================
# 8. DIAGRAM KELAS LAPISAN MODEL
# ======================================================================
def model_kelas():
    fig, ax = g.kanvas(p("model_kelas.png"), w=11.2, h=7.6)

    def kelas(x, y, w, nama, atribut, metode, warna=g.BIRU):
        h_at = 2.8 + len(atribut) * 2.4
        h_me = 2.8 + len(metode) * 2.4
        total = 3.0 + h_at + h_me  # judul + atribut + metode
        bawah = y - total / 2
        atas = y + total / 2
        p_atas = atas - 3.0            # batas bawah kompartemen judul
        m_atas = p_atas - h_at          # batas bawah kompartemen atribut
        ax.add_patch(FancyBboxPatch(
            (x - w / 2, bawah), w, total,
            boxstyle="round,pad=0,rounding_size=0.5",
            linewidth=1.3, edgecolor=warna, facecolor=g.PUTIH, zorder=3))
        ax.add_patch(Rectangle((x - w / 2, p_atas), w, 3.0, linewidth=0,
                               facecolor=warna, zorder=4))
        ax.add_patch(Rectangle((x - w / 2, m_atas - h_me), w, h_me,
                               linewidth=0.7, edgecolor=warna,
                               facecolor="#F7FAFD", zorder=4))
        ax.plot([x - w / 2, x + w / 2], [m_atas, m_atas], color=warna,
                lw=0.9, zorder=5)
        ax.text(x, atas - 1.5, nama, ha="center", va="center", fontsize=7.2,
                color=g.PUTIH, fontweight="bold", zorder=6)
        for i, a in enumerate(atribut):
            ax.text(x - w / 2 + 1.1, p_atas - 2.8 - i * 2.4, a, ha="left",
                    va="center", fontsize=5.9, color=g.TEKS, zorder=6)
        for i, m in enumerate(metode):
            ax.text(x - w / 2 + 1.1, m_atas - 2.8 - i * 2.4, m, ha="left",
                    va="center", fontsize=5.7, color=warna, zorder=6)
        return total / 2

    kelas(19, 72, 26, "MataKuliah",
          ["+ String kode", "+ String nama", "+ int sks", "+ String hari",
           "+ String jam"], ["- (kelas data)"])
    kelas(52, 72, 26, "Nilai",
          ["+ String nama", "+ int sks", "+ String huruf", "+ double bobot"],
          ["+ double hitungIpk()"])
    kelas(85, 72, 24, "Pengumuman",
          ["+ String judul", "+ String isi", "+ Date tgl"],
          ["+ bool terbaru()"])

    kelas(28, 32, 30, "Mahasiswa",
          ["+ String npm", "+ String nama", "+ String prodi",
           "+ int semester", "+ double ipk", "+ int sksLulus"],
          ["+ double hitungIpk()"])
    kelas(74, 32, 30, "Krs",
          ["+ String npm", "+ Set<String> dipilih", "+ int totalSks",
           "+ int batasSks = 24"],
          ["+ void tambah(MataKuliah)", "+ void hapus(String kode)",
           "+ bool valid()"])

    g.garis(ax, (19, 60), (26, 53), lw=0.9, head=7)
    g.garis(ax, (52, 60), (32, 52), lw=0.9, head=7)
    g.garis(ax, (85, 60), (73, 51), lw=0.9, ls="--", head=7)
    ax.text(50, 57.0, "data dipakai pada tab Beranda, Jadwal, KRS, dan Nilai",
        fontsize=6.0, color=g.ABU, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.25", fc=g.PUTIH, ec="none",
                  alpha=0.95))

    ax.text(50, 8, "Atribut bertanda + bersifat publik, - bersifat privat; "
                   "Lapis model tidak bergantung pada antarmuka.",
            fontsize=5.8, color=g.ABU, ha="center")

    g.judul(ax, "Gambar 8. Model Data pada Lapisan Model (Dart)", fs=10)
    return g.simpan(fig, p("model_kelas.png"))


if __name__ == "__main__":
    for fn in (alur_login, alur_umum, alur_krs, use_case, aktivitas,
               navigasi, erd, model_kelas):
        print("dibuat:", fn())
    print("selesai")