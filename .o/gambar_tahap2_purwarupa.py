# -*- coding: utf-8 -*-
"""Purwarupa antarmuka (mockup) high-fidelity untuk 5 halaman KampusKu.

Warna mengikuti Material 3 yang dipakai prototipe: seed biru, useMaterial3.
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import gambar_tahap2_lib as g  # noqa: E402
from matplotlib.patches import Ellipse  # noqa: E402

OUT = os.path.join("Project", "gambar_tahap2")
os.makedirs(OUT, exist_ok=True)

X0, Y0, W, H = 18, 3, 64, 88
FIG_W, FIG_H = 6.6, 10.6
RATIO = FIG_W / FIG_H
APPH, NAVH = 8, 12
L, R = X0 + 4, X0 + W - 4
CW = R - L

# warna
PRIMARY = "#1565C0"
ON_PRIMARY = "#FFFFFF"
CARD = "#FFFFFF"
BORDER = "#E2E6EC"
ON_SURF = "#1A1C1E"
ON_VAR = "#5A5F6A"
SURF2 = "#F4F6FA"
GREEN = "#2E7D32"
AMBER = "#F9A825"
RED = "#C62828"
SEL = "#D6E4F7"


def p(nama):
    return os.path.join(OUT, nama)


def bulat(ax, cx, cy, d, fc, ec="none", lw=0.0, z=5):
    ax.add_patch(Ellipse((cx, cy), d, d * RATIO, linewidth=lw, edgecolor=ec,
                         facecolor=fc, zorder=z))


def kotak(ax, x, y, w, h, fc=CARD, ec=BORDER, radius=0.9, lw=0.6, z=3):
    """Kotak dengan titik tengah (x, y)."""
    ax.add_patch(g.FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % radius,
        linewidth=lw, edgecolor=ec, facecolor=fc, zorder=z))


kartu = kotak  # alias agar pemanggilan tetap ringkas


def halaman(nama, judul, sub, tab=0, appbar=True, judul_app="KampusKu"):
    fig, ax = g.kanvas(p(nama), w=FIG_W, h=FIG_H)
    g.bingkai_telepon(ax, X0, Y0, W, H, warna_bingkai="#2B3540")
    if appbar:
        g.appbar(ax, X0, Y0, W, H, "", aksi=False, warna=PRIMARY)
        ax.text(X0 + 3, Y0 + H - APPH / 2, judul_app, ha="left", va="center",
                fontsize=6.2, color=ON_PRIMARY, fontweight="bold", zorder=5)
        bulat(ax, X0 + W - 5.5, Y0 + H - APPH / 2, 3.4, ON_PRIMARY)
    if tab is not None:
        g.navbar(ax, X0, Y0, W, NAVH, label_terpilih=tab, ratio=RATIO)
    g.judul(ax, judul, sub, fs=9.5, y=99)
    return fig, ax


def ikon(ax, cx, cy, d, c):
    bulat(ax, cx, cy, d, c)


# ------------------------------------------------------------- 1. LOGIN
def mock_login():
    fig, ax = halaman("mock_login.png", "Purwarupa 1. Halaman Login",
                      "warna, ikon, dan tipografi", tab=None, appbar=False)
    cx = X0 + W / 2
    bulat(ax, cx, 62, 20, "#E3EDF9", ec=PRIMARY, lw=1.0)
    ax.text(cx, 62, "logo", ha="center", va="center", fontsize=5.0,
            color=PRIMARY, zorder=6)
    ax.text(cx, 51.5, "KampusKu", ha="center", va="center", fontsize=7.6,
            color=ON_SURF, fontweight="bold")
    ax.text(cx, 47.5, "Sistem Informasi Akademik", ha="center", va="center",
            fontsize=5.0, color=ON_VAR)

    kotak(ax, X0 + W / 2, 37.5, CW, 9)
    ax.text(L + 2.5, 39.5, "NPM / NIM", fontsize=4.4, color=ON_VAR, zorder=4)
    ax.text(L + 2.5, 35.5, "2410511045", fontsize=5.2, color=ON_SURF,
            zorder=4)

    kotak(ax, X0 + W / 2, 26.5, CW, 9)
    ax.text(L + 2.5, 28.5, "Password", fontsize=4.4, color=ON_VAR, zorder=4)
    ax.text(L + 2.5, 24.5, "• • • • • •", fontsize=5.2, color=ON_SURF,
            zorder=4)

    g.tombol(ax, L, 9, CW, 10, "Masuk", fs=6.0, fc=PRIMARY, tc=ON_PRIMARY)
    ax.text(cx, 4.5, "Lupa password? Hubungi bagian akademik",
            ha="center", va="center", fontsize=4.2, color=PRIMARY, zorder=5)
    return g.simpan(fig, p("mock_login.png"))


# ----------------------------------------------------------- 2. BERANDA
def mock_beranda():
    fig, ax = halaman("mock_beranda.png", "Purwarupa 2. Halaman Beranda",
                      "warna, ikon, dan tipografi", tab=0)

    kartu(ax, X0 + W / 2, 71, CW, 12)
    bulat(ax, L + 5, 71, 7.5, "#C9D9F2")
    ax.text(L + 5, 71, "AP", ha="center", va="center", fontsize=4.6,
            color=PRIMARY, fontweight="bold", zorder=6)
    ax.text(L + 11, 73.2, "Andini Putri Ramadhani", fontsize=5.4,
            color=ON_SURF, fontweight="bold", zorder=5, ha="left", va="center")
    ax.text(L + 11, 68.8, "NPM 2410511045 - Teknik Informatika", fontsize=4.4,
            color=ON_VAR, zorder=5, ha="left", va="center")

    lebar = (CW - 6) / 3
    for i, (nil, lab) in enumerate((("3.62", "IPK"), ("5", "Semester"),
                                    ("55", "SKS Lulus"))):
        x = L + lebar / 2 + i * (lebar + 3)
        kartu(ax, x, 58, lebar, 10)
        ax.text(x, 59.4, nil, ha="center", va="center", fontsize=6.0,
                color=ON_SURF, fontweight="bold", zorder=5)
        ax.text(x, 56.0, lab, ha="center", va="center", fontsize=4.2,
                color=ON_VAR, zorder=5)

    ax.text(L, 54.0, "Pengumuman", ha="left", va="center", fontsize=5.4,
            color=ON_SURF, fontweight="bold", zorder=5)
    peng = ["Pengisian KRS diperpanjang hingga 17 September 2026.",
            "UTS dilaksanakan pada 19-24 Oktober 2026.",
            "Batas pembayaran UKT Gelombang II: 30 September 2026."]
    for i, t in enumerate(peng):
        y = 47.5 - i * 9
        kartu(ax, X0 + W / 2, y, CW, 7.4)
        bulat(ax, L + 4, y, 4.2, AMBER)
        ax.text(L + 8, y, t, ha="left", va="center", fontsize=4.1,
                color=ON_SURF, zorder=5)
    return g.simpan(fig, p("mock_beranda.png"))


# ------------------------------------------------------------ 3. JADWAL
def mock_jadwal():
    fig, ax = halaman("mock_jadwal.png", "Purwarupa 3. Halaman Jadwal",
                      "warna, ikon, dan tipografi", tab=1)
    kotak(ax, X0 + W / 2, 76, CW, 8, fc="#EDEFF2", ec="none", radius=1.4)
    bulat(ax, L + 4, 76, 3.2, ON_VAR)
    ax.text(L + 8, 76, "Cari mata kuliah", ha="left", va="center",
            fontsize=4.6, color=ON_VAR, zorder=5)

    mk = [("IF3204", "Basis Data Lanjut", "Senin, 07:30-09:10 (3 SKS)"),
          ("IF3205", "Pemrograman Mobile", "Senin, 10:00-11:40 (3 SKS)"),
          ("IF3201", "Kecerdasan Buatan", "Selasa, 08:00-09:40 (3 SKS)"),
          ("IF3202", "Jaringan Komputer", "Selasa, 13:00-14:40 (3 SKS)"),
          ("IF3203", "Rekayasa Perangkat Lunak", "Rabu, 07:30-09:10 (3 SKS)")]
    for i, (kode, nama, ket) in enumerate(mk):
        y = 65 - i * 10
        kartu(ax, X0 + W / 2, y, CW, 8.4)
        bulat(ax, L + 4, y, 4.6, "#E3EDF9")
        ax.text(L + 4, y, "J", ha="center", va="center", fontsize=4.2,
                color=PRIMARY, fontweight="bold", zorder=6)
        ax.text(L + 8, y + 2.0, "%s - %s" % (kode, nama), ha="left",
                va="center", fontsize=4.5, color=ON_SURF, zorder=5)
        ax.text(L + 8, y - 2.0, ket, ha="left", va="center", fontsize=4.1,
                color=ON_VAR, zorder=5)
    return g.simpan(fig, p("mock_jadwal.png"))


# --------------------------------------------------------------- 4. KRS
def mock_krs():
    fig, ax = halaman("mock_krs.png", "Purwarupa 4. Halaman KRS",
                      "warna, ikon, dan tipografi", tab=2)
    kartu(ax, X0 + W / 2, 72, CW, 9, fc="#E3EDF9", ec="#C9D9F2")
    ax.text(L + 3, 72, "Total SKS diambil: 9 / 24", ha="left", va="center",
            fontsize=5.4, color=PRIMARY, fontweight="bold", zorder=5)

    mk = [("IF3204", "Basis Data Lanjut", "3 SKS | Senin, 07:30-09:10", True),
          ("IF3205", "Pemrograman Mobile", "3 SKS | Senin, 10:00-11:40", True),
          ("IF3201", "Kecerdasan Buatan", "3 SKS | Selasa, 08:00-09:40", True),
          ("IF3202", "Jaringan Komputer", "3 SKS | Selasa, 13:00-14:40", False)]
    for i, (kode, nama, ket, dipilih) in enumerate(mk):
        y = 62 - i * 9
        kartu(ax, X0 + W / 2, y, CW, 7.6,
              fc=SEL if dipilih else CARD,
              ec="#C9D9F2" if dipilih else BORDER)
        g.kotak_centang(ax, L + 4, y, 4.0, checked=dipilih, fc=PRIMARY,
                        ec=PRIMARY)
        ax.text(L + 8, y + 1.6, "%s - %s" % (kode, nama), ha="left",
                va="center", fontsize=4.4, color=ON_SURF, zorder=5)
        ax.text(L + 8, y - 1.6, ket, ha="left", va="center", fontsize=4.0,
                color=ON_VAR, zorder=5)

    g.tombol(ax, L + 4, 22, CW - 8, 8, "Simpan KRS", fs=5.6, fc=PRIMARY,
             tc=ON_PRIMARY)
    kartu(ax, X0 + W / 2, 17.5, CW - 8, 5.0, fc="#2E2E2E", ec="#2E2E2E")
    ax.text(X0 + W / 2, 17.5, "KRS tersimpan (9 SKS).", ha="center",
            va="center", fontsize=4.4, color="#F1F1F1", zorder=5)
    return g.simpan(fig, p("mock_krs.png"))


# ------------------------------------------------------------- 5. NILAI
def mock_nilai():
    fig, ax = halaman("mock_nilai.png", "Purwarupa 5. Halaman Nilai",
                      "warna, ikon, dan tipografi", tab=3)
    kartu(ax, X0 + W / 2, 72, CW, 10, fc="#E3EDF9", ec="#C9D9F2")
    bulat(ax, L + 5, 72, 4.6, AMBER)
    ax.text(L + 5, 72, "IPK", ha="center", va="center", fontsize=3.6,
            color="#7A5200", fontweight="bold", zorder=6)
    ax.text(L + 10, 73.5, "IPK: 3.62", ha="left", va="center", fontsize=5.4,
            color=ON_SURF, fontweight="bold", zorder=5)
    ax.text(L + 10, 69.8, "Total 55 SKS lulus", ha="left", va="center",
            fontsize=4.3, color=ON_VAR, zorder=5)

    nilai = [("Dasar Pemrograman", "3 SKS", "A"),
             ("Kalkulus", "3 SKS", "AB"),
             ("Algoritma dan Pemrograman", "3 SKS", "B"),
             ("Basis Data", "3 SKS", "A"),
             ("Pemrograman Web", "3 SKS", "A")]
    for i, (nama, sks, huruf) in enumerate(nilai):
        y = 60 - i * 9
        kartu(ax, X0 + W / 2, y, CW, 7.4)
        ax.text(L + 3, y, nama, ha="left", va="center", fontsize=4.5,
                color=ON_SURF, zorder=5)
        ax.text(L + 3, y - 2.6, sks, ha="left", va="center", fontsize=4.0,
                color=ON_VAR, zorder=5)
        warna = GREEN if huruf in ("A", "AB") else (AMBER if huruf == "B" else RED)
        g.tombol(ax, R - 9, y - 2.0, 7, 4.2, huruf, fc=warna, tc=ON_PRIMARY,
                 fs=5.0, radius=0.7)
    return g.simpan(fig, p("mock_nilai.png"))


if __name__ == "__main__":
    for fn in (mock_login, mock_beranda, mock_jadwal, mock_krs, mock_nilai):
        print("dibuat:", fn())
    print("selesai")