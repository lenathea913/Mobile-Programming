# -*- coding: utf-8 -*-
"""Pustaka menggambar bersama untuk gambar Tahap 2 (KampusKu).

Semua fungsi memakai sistem koordinat-figure (0..100 x, 0..100 y) sehingga
posisi gambar mudah dibaca dan tidak perlu piksel.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import (  # noqa: E402
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
    Rectangle,
)

# ------------------------------------------------------------------ warna
BIRU = "#1F3B73"
BIRU_LIGHT = "#DCE6F1"
BIRU_MID = "#4A7EBB"
HIJAU = "#2E7D32"
ORANYE = "#E65100"
MERAH = "#C62828"
ABU = "#757575"
ABU_MUDA = "#EEEEEE"
ABU_TEPI = "#9E9E9E"
PUTIH = "#FFFFFF"
LATAR = "#F5F7FA"
TEKS = "#212121"

# material 3 untuk purwarupa
M_PRIMARY = "#1565C0"
M_ON_PRIMARY = "#FFFFFF"
M_BACK = "#F4F6FA"
M_CARD = "#FFFFFF"
M_BORDER = "#E0E4EA"
M_ON_SURF = "#1A1C1E"
M_ON_SURF_VAR = "#5A5F6A"
M_GREEN = "#2E7D32"
M_AMBER = "#F9A825"
M_RED = "#C62828"


def kanvas(nama, w=10, h=7, dpi=200):
    """Buat figure dan axis dengan koordinat 0..100."""
    fig, ax = plt.subplots(figsize=(w, h), dpi=dpi)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect("auto")
    ax.axis("off")
    fig.patch.set_facecolor(PUTIH)
    return fig, ax


def simpan(fig, nama, tight=True):
    if tight:
        fig.savefig(nama, dpi=200, bbox_inches="tight", pad_inches=0.18,
                    facecolor=PUTIH)
    else:
        fig.savefig(nama, dpi=200, facecolor=PUTIH)
    plt.close(fig)
    return nama


# ------------------------------------------------------------------ bentuk
def kotak(ax, x, y, w, h, teks, fc=PUTIH, ec=BIRU, fs=9, bold=False,
          radius=0.6, tc=TEKS, lw=1.4, align="center", ls="-"):
    """Kotak rounded dengan teks (bisa multi-baris dengan \n)."""
    p = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % radius,
        linewidth=lw, edgecolor=ec, facecolor=fc, linestyle=ls, zorder=2,
    )
    ax.add_patch(p)
    ha = "center" if align == "center" else "left"
    tx = x if align == "center" else x - w / 2 + 1.6
    ax.text(tx, y, teks, ha=ha, va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", zorder=3,
            linespacing=1.35)
    return p


def awal_akhir(ax, x, y, w, h, teks, fc=ABU, ec=ABU, fs=9, tc=PUTIH):
    return kotak(ax, x, y, w, h, teks, fc=fc, ec=ec, fs=fs, bold=True,
                 radius=h / 2, tc=tc)


def ketaksamaan(ax, x, y, w, h, teks, fs=8.5, fc=PUTIH, ec=BIRU):
    return kotak(ax, x, y, w, h, teks, fc=fc, ec=ec, fs=fs, radius=h / 2)


def data(ax, x, y, w, h, teks, fs=9):
    """Simbol data: persegi panjang miring."""
    poly = Polygon(
        [[x - w / 2, y - h / 2], [x - w / 2 + h * 0.3, y - h / 2],
         [x + w / 2, y - h / 2 + h * 0.3], [x + w / 2, y + h / 2],
         [x + w / 2 - h * 0.3, y + h / 2], [x - w / 2, y + h / 2 - h * 0.3]],
        closed=True, facecolor=PUTIH, edgecolor=BIRU, linewidth=1.4, zorder=2,
    )
    ax.add_patch(poly)
    ax.text(x, y, teks, ha="center", va="center", fontsize=fs, color=TEKS,
            zorder=3, linespacing=1.35)
    return poly


def process(ax, x, y, w, h, teks, fs=9, fc=PUTIH, ec=BIRU):
    return kotak(ax, x, y, w, h, teks, fc=fc, ec=ec, fs=fs, radius=0.6)


def oval(ax, x, y, w, h, teks, fc=BIRU_LIGHT, ec=BIRU, fs=8.5, tc=TEKS):
    ax.add_patch(Ellipse((x, y), w, h, facecolor=fc, edgecolor=ec,
                         linewidth=1.4, zorder=2))
    ax.text(x, y, teks, ha="center", va="center", fontsize=fs, color=tc,
            zorder=3, linespacing=1.3)


def garis(ax, p1, p2, color=BIRU, lw=1.3, ls="-", arrow=True,
          head=9, shrinkA=0, shrinkB=0, rad=0.0, zorder=1):
    ax.add_patch(FancyArrowPatch(
        p1, p2, arrowstyle="-|>" if arrow else "-",
        mutation_scale=head, color=color, linewidth=lw, linestyle=ls,
        shrinkA=shrinkA, shrinkB=shrinkB,
        connectionstyle="arc3,rad=%s" % rad, zorder=zorder,
    ))


def label_arah(ax, x, y, teks, fs=8, color=MERAH, ha="center", bg=True):
    ax.text(x, y, teks, ha=ha, va="center", fontsize=fs, color=color,
            fontweight="bold", zorder=5,
            bbox=dict(boxstyle="round,pad=0.18", fc=PUTIH, ec="none", alpha=0.9)
            if bg else None)


def garis_pjg(ax, p1, p2, color=BIRU, lw=1.3, ls="-", arrow=False):
    garis(ax, p1, p2, color=color, lw=lw, ls=ls, arrow=arrow)


# ------------------------------------------------------------ kerangka tel
def bingkai_telepon(ax, x0, y0, w, h, warna_bingkai="#37474F"):
    """Gambar bingkai ponsel pada area (x0,y0)-(x0+w, y0+h)."""
    ax.add_patch(FancyBboxPatch(
        (x0, y0), w, h,
        boxstyle="round,pad=0,rounding_size=3",
        linewidth=2.0, edgecolor=warna_bingkai, facecolor=M_BACK, zorder=1,
    ))
    # notch
    ax.add_patch(Rectangle((x0 + w * 0.34, y0 + h - 0.8), w * 0.32, 0.55,
                           linewidth=0, facecolor=warna_bingkai, zorder=2))


def appbar(ax, x0, y0, w, h, judul, warna=M_PRIMARY, tc=M_ON_PRIMARY,
           aksi=True):
    """AppBar Material di dalam bingkai telepon."""
    ax.add_patch(Rectangle((x0, y0 + h - 4.6), w, 4.6, linewidth=0,
                           facecolor=warna, zorder=3))
    ax.text(x0 + 2.0, y0 + h - 2.3, judul, ha="left", va="center", fontsize=9.5,
            color=tc, fontweight="bold", zorder=4)
    if aksi:
        ax.text(x0 + w - 2.4, y0 + h - 2.3, "->", ha="right", va="center",
                fontsize=9, color=tc, zorder=4)


def navbar(ax, x0, y0, w, h, label_terpilih=0, ratio=1.0,
           label=("Beranda", "Jadwal", "KRS", "Nilai")):
    """NavigationBar di bagian bawah bingkai telepon.

    ratio = lebar unit / tinggi unit figure, dipakai agar ikon berbentuk
    lingkaran sempurna meski sumbu gambar tidak sama panjang.
    """
    ax.add_patch(Rectangle((x0, y0), w, h, linewidth=0, facecolor=M_CARD,
                           zorder=3))
    ax.add_patch(Rectangle((x0, y0 + h), w, 0.25, linewidth=0,
                           facecolor=M_BORDER, zorder=4))
    lebar = w / len(label)
    for i, t in enumerate(label):
        cx = x0 + lebar * (i + 0.5)
        if i == label_terpilih:
            ax.add_patch(FancyBboxPatch(
                (cx - lebar * 0.30, y0 + 1.6), lebar * 0.60, 3.4 * ratio,
                boxstyle="round,pad=0,rounding_size=1.2",
                linewidth=0, facecolor="#D6E4F7", zorder=4))
        warna = M_PRIMARY if i == label_terpilih else M_ON_SURF_VAR
        ax.add_patch(Ellipse((cx, y0 + 3.3), 1.6, 1.6 * ratio, linewidth=0,
                             facecolor=warna, zorder=5))
        ax.text(cx, y0 + 1.0, t, ha="center", va="center", fontsize=4.6,
                color=warna, zorder=5,
                fontweight="bold" if i == label_terpilih else "normal")


# -------------------------------------------------- komponen wireframe/kartu
def wf_kotak(ax, x, y, w, h, label=None, fs=4.6, fc=PUTIH, ec=ABU_TEPI,
             lw=0.7, ls="-", txtc=ABU, radius=0.5):
    """Kotak sketsa low-fidelity."""
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % radius,
        linewidth=lw, edgecolor=ec, facecolor=fc, linestyle=ls, zorder=3))
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                fontsize=fs, color=txtc, zorder=4, linespacing=1.25)


def wf_teks(ax, x, y, w, label, fs=4.4, c=ABU):
    """Garis placeholder teks (Wireframe) atau teks mockup."""
    if isinstance(label, str) and label.startswith("="):
        n = int(label[1:])
        ax.add_patch(Rectangle((x, y), w, 0.9, linewidth=0, facecolor=c,
                               zorder=4))
        for i in range(n):
            yy = y - 1.5 - i * 1.7
            ax.add_patch(Rectangle((x, yy), w * (0.95 - 0.07 * i), 0.8,
                                   linewidth=0, facecolor=c, zorder=4))
    else:
        ax.text(x, y, label, ha="left", va="center", fontsize=fs, color=c,
                zorder=4)


def kartu(ax, x, y, w, h, fc=M_CARD, ec=M_BORDER, radius=0.8, lw=0.6):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % radius,
        linewidth=lw, edgecolor=ec, facecolor=fc, zorder=3))


def chip(ax, cx, cy, w, h, teks, fc="#D6E4F7", tc=M_PRIMARY, fs=4.4):
    ax.add_patch(FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % (h / 2),
        linewidth=0, facecolor=fc, zorder=4))
    ax.text(cx, cy, teks, ha="center", va="center", fontsize=fs, color=tc,
            zorder=5)


def tombol(ax, x, y, w, h, teks, fc=M_PRIMARY, tc=M_ON_PRIMARY, fs=5.0,
           radius=0.9, outline=False, ec=M_PRIMARY):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=%s" % radius,
        linewidth=0.8 if outline else 0, edgecolor=ec if outline else "none",
        facecolor=fc, zorder=4))
    ax.text(x + w / 2, y + h / 2, teks, ha="center", va="center",
            fontsize=fs, color=tc, zorder=5,
            fontweight="bold" if not outline else "normal")


def circles(ax, cx, cy, d, c=M_ON_SURF_VAR, ec="none", lw=0, ratio=1.0):
    """Lingkaran; ratio = lebar unit / tinggi unit figure."""
    ax.add_patch(Ellipse((cx, cy), d, d * ratio, linewidth=lw, edgecolor=ec,
                         facecolor=c, zorder=5))


def kotak_centang(ax, cx, cy, d, checked=True, fc=M_PRIMARY, ec=M_PRIMARY,
                  fs=4.2):
    ax.add_patch(FancyBboxPatch(
        (cx - d / 2, cy - d / 2), d, d,
        boxstyle="round,pad=0,rounding_size=0.18",
        linewidth=0.7, edgecolor=ec, facecolor=fc if checked else PUTIH,
        zorder=5))
    if checked:
        ax.text(cx, cy - d * 0.05, "v", ha="center", va="center",
                fontsize=fs, color=PUTIH, zorder=6, fontweight="bold")


def garis_bawah(ax, x0, y0, x1, y1, c=ABU_TEPI, lw=0.7):
    ax.plot([x0, x1], [y0, y1], color=c, linewidth=lw, zorder=4,
            solid_capstyle="round")


def legenda(ax, item, x, y, fs=5.4):
    """item: (label, warna) untuk kotak legenda di wireframe."""
    ax.add_patch(Rectangle((x, y - 0.55), 1.6, 1.1, linewidth=0.6,
                           edgecolor=ABU_TEPI, facecolor=item[1], zorder=5))
    ax.text(x + 2.4, y, item[0], ha="left", va="center", fontsize=fs,
            color=TEKS, zorder=5)


# --------------------------------------------------------------- utilitas
# Judul gambar tidak digambar di dalam berkas PNG, melainkan ditulis sebagai
# teks keterangan pada dokumen .docx. Dengan begitu keterangan tetap dapat
# diseleksi, dicari, dan dirujuk silang oleh pembaca.
TULIS_JUDUL_GAMBAR = False


def judul(ax, teks, sub=None, fs=11, y=97):
    if not TULIS_JUDUL_GAMBAR:
        return
    ax.text(50, y, teks, ha="center", va="top", fontsize=fs,
            fontweight="bold", color=BIRU)
    if sub:
        ax.text(50, y - 5.2, sub, ha="center", va="top", fontsize=fs - 2.4,
                color=ABU)


def batas(ax, x, y, w, h, label=None, fc="#F7FAFD", ec=BIRU_MID, fs=7.5):
    """Batas sistem pada diagram use case."""
    ax.add_patch(Rectangle((x, y), w, h, linewidth=1.4, edgecolor=ec,
                           facecolor=fc, linestyle=(0, (6, 3)), zorder=1))
    if label:
        ax.text(x + 1.6, y + h - 1.8, label, ha="left", va="top", fontsize=fs,
                color=ec, fontweight="bold", zorder=2)


def aktor(ax, x, y, nama, fs=7.5, w=13, h=17, fc=PUTIH):
    """Simbol aktor UML."""
    cx = x
    ax.add_patch(Ellipse((cx, y + h * 0.30), 3.4, 3.4, linewidth=1.2,
                         edgecolor=BIRU, facecolor=fc, zorder=4))
    ax.plot([cx, cx], [y + h * 0.16, y - h * 0.10], color=BIRU, lw=1.2,
            zorder=4)
    ax.plot([cx - 3.4, cx + 3.4], [y + h * 0.05, y + h * 0.05], color=BIRU,
            lw=1.2, zorder=4)
    ax.plot([cx - 2.8, cx + 2.8], [y - h * 0.10, y - h * 0.10], color=BIRU,
            lw=1.2, zorder=4)
    ax.text(cx, y - h * 0.28, nama, ha="center", va="top", fontsize=fs,
            color=BIRU, fontweight="bold", zorder=4, linespacing=1.25)