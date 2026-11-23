# -*- coding: utf-8 -*-
"""Sketsa awal (wireframe) low-fidelity untuk 5 halaman KampusKu.

Bingkai telepon memakai rasio yang mendekati ukuran ponsel sungguhan sehingga
lingkaran avatar tidak menjadi lonjong.
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import gambar_tahap2_lib as g  # noqa: E402

OUT = os.path.join("Project", "gambar_tahap2")
os.makedirs(OUT, exist_ok=True)

# geometri bingkai (dalam satuan 0..100)
X0, Y0, W, H = 18, 3, 64, 88
FIG_W, FIG_H = 6.6, 10.6
RATIO = FIG_W / FIG_H      # lebar unit / tinggi unit
APPH = 8          # tinggi AppBar
NAVH = 12         # tinggi NavigationBar
L, R = X0 + 4, X0 + W - 4      # margin kiri dan kanan konten
CW = R - L                     # lebar area konten


def p(nama):
    return os.path.join(OUT, nama)


def bulat(ax, cx, cy, d, fc, ec="none", lw=0.0):
    g.circles(ax, cx, cy, d, c=fc, ec=ec, lw=lw, ratio=RATIO)


def halaman(nama, judul, sub, tab=0, appbar=True, judul_app="Judul aplikasi"):
    """Figure berisi bingkai telepon; tab: None berarti tanpa NavigationBar."""
    fig, ax = g.kanvas(p(nama), w=FIG_W, h=FIG_H)
    g.bingkai_telepon(ax, X0, Y0, W, H)
    if appbar:
        g.appbar(ax, X0, Y0, W, H, "", aksi=False)
        ax.text(X0 + 3, Y0 + H - APPH / 2, judul_app, ha="left", va="center",
                fontsize=5.6, color=g.PUTIH, fontweight="bold", zorder=5)
        bulat(ax, X0 + W - 5, Y0 + H - APPH / 2, 3.6, g.PUTIH)
    if tab is not None:
        g.navbar(ax, X0, Y0, W, NAVH, label_terpilih=tab, ratio=RATIO)
    g.judul(ax, judul, sub, fs=9.5, y=99)
    return fig, ax


def garis_teks(ax, x, y, w, c=None):
    ax.plot([x, x + w], [y, y], color=c or g.ABU_TEPI, lw=0.8, zorder=4,
            solid_capstyle="round")


# ------------------------------------------------------------- 1. LOGIN
def wire_login():
    fig, ax = halaman("wire_login.png", "Wireframe 1. Halaman Login",
                      "ragam huruf, tanpa warna", tab=None, appbar=False)
    cx = X0 + W / 2
    bulat(ax, cx, 63, 15, "#E2E2E2", ec=g.ABU_TEPI, lw=0.8)
    ax.text(cx, 52.5, "[logo dan nama aplikasi]", ha="center", va="center",
            fontsize=4.8, color=g.ABU)
    ax.text(cx, 48.0, "[tagline aplikasi]", ha="center", va="center",
            fontsize=4.2, color=g.ABU)

    g.wf_kotak(ax, L, 33, CW, 8, "Kolom NPM/NIM", fs=5.0)
    g.wf_kotak(ax, L, 22, CW, 8, "Kolom password", fs=5.0)
    g.wf_kotak(ax, L, 10, CW, 9, "Tombol Masuk", fs=5.2, fc="#D5D5D5")
    g.wf_kotak(ax, L, 4, CW, 5, "[pesan galat]", fs=4.4)
    return g.simpan(fig, p("wire_login.png"))


# ----------------------------------------------------------- 2. BERANDA
def wire_beranda():
    fig, ax = halaman("wire_beranda.png", "Wireframe 2. Halaman Beranda",
                      "ragam huruf, tanpa warna", tab=0)

    # kartu identitas (wf_kotak memakai titik kiri-bawah)
    g.wf_kotak(ax, L, 65, CW, 12, None)
    bulat(ax, L + 5, 71, 7, g.ABU_TEPI)
    garis_teks(ax, L + 11, 73, 30)
    garis_teks(ax, L + 11, 68.5, 22)

    # tiga kartu ringkasan
    lebar = (CW - 6) / 3
    for i in range(3):
        x = L + lebar / 2 + i * (lebar + 3)
        g.wf_kotak(ax, x - lebar / 2, 53, lebar, 10, None)
        garis_teks(ax, x - lebar / 2 + 4, 59.5, lebar - 8)
        garis_teks(ax, x - lebar / 2 + 4, 56.5, lebar - 12)

    ax.text(L, 45.5, "[judul bagian pengumuman]", ha="left", va="center",
            fontsize=4.8, color=g.ABU)
    for i, y in enumerate((38, 29.5, 21)):
        g.wf_kotak(ax, L, y - 4, CW, 8, None)
        bulat(ax, L + 4, y, 4.2, g.ABU_TEPI)
        garis_teks(ax, L + 8, y + 1.4, CW - 12)
        garis_teks(ax, L + 8, y - 1.6, CW - 22)

    ax.text(R, 16, "[daftar digulir ke bawah]", ha="right", va="center",
            fontsize=4.2, color=g.ABU)
    return g.simpan(fig, p("wire_beranda.png"))


# ------------------------------------------------------------ 3. JADWAL
def wire_jadwal():
    fig, ax = halaman("wire_jadwal.png", "Wireframe 3. Halaman Jadwal",
                      "ragam huruf, tanpa warna", tab=1)
    g.wf_kotak(ax, L, 73, CW, 7, "[pencarian mata kuliah]", fs=4.8)
    for i in range(5):
        y = 63 - i * 10
        g.wf_kotak(ax, L, y - 4, CW, 8, None)
        bulat(ax, L + 4, y, 4.2, g.ABU_TEPI)
        garis_teks(ax, L + 8, y + 1.4, CW - 12)
        garis_teks(ax, L + 8, y - 1.6, CW - 26)
    ax.text(R, 16, "[daftar digulir]", ha="right", va="center", fontsize=4.2,
            color=g.ABU)
    return g.simpan(fig, p("wire_jadwal.png"))


# --------------------------------------------------------------- 4. KRS
def wire_krs():
    fig, ax = halaman("wire_krs.png", "Wireframe 4. Halaman KRS",
                      "ragam huruf, tanpa warna", tab=2)
    g.wf_kotak(ax, L, 72, CW, 9, "Ringkasan total SKS / batas 24", fs=4.8,
               fc="#E6E6E6")
    for i in range(4):
        y = 61 - i * 9
        g.wf_kotak(ax, L, y - 3.8, CW, 7.6, None)
        g.kotak_centang(ax, L + 4, y, 4.0, checked=(i < 3))
        garis_teks(ax, L + 8, y + 1.4, CW - 12)
        garis_teks(ax, L + 8, y - 1.4, CW - 26)
    g.wf_kotak(ax, L + 6, 20, CW - 12, 8, "Tombol Simpan KRS", fs=5.0,
               fc="#D5D5D5")
    g.wf_kotak(ax, L + 6, 16, CW - 12, 4.6, "[Snackbar konfirmasi]", fs=4.4)
    return g.simpan(fig, p("wire_krs.png"))


# ------------------------------------------------------------- 5. NILAI
def wire_nilai():
    fig, ax = halaman("wire_nilai.png", "Wireframe 5. Halaman Nilai",
                      "ragam huruf, tanpa warna", tab=3)
    g.wf_kotak(ax, L, 65.5, CW, 11, None, fc="#E9E9E9")
    bulat(ax, L + 5, 71, 5, g.ABU_TEPI)
    garis_teks(ax, L + 10, 73, 26)
    garis_teks(ax, L + 10, 68.5, 34)

    for i in range(5):
        y = 59 - i * 9
        g.wf_kotak(ax, L, y - 3.6, CW, 7.2, None)
        garis_teks(ax, L + 3, y + 1.2, CW - 16)
        garis_teks(ax, L + 3, y - 1.4, CW - 28)
        g.wf_kotak(ax, R - 9, y - 2.2, 7, 4.4, "[nilai]", fs=4.4,
                   fc="#D5D5D5")
    ax.text(R, 16, "[daftar digulir]", ha="right", va="center", fontsize=4.2,
            color=g.ABU)
    return g.simpan(fig, p("wire_nilai.png"))


if __name__ == "__main__":
    for fn in (wire_login, wire_beranda, wire_jadwal, wire_krs, wire_nilai):
        print("dibuat:", fn())
    print("selesai")