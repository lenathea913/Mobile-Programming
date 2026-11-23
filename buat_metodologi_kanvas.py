# -*- coding: utf-8 -*-
"""
Membuat dokumen Metodologi Kanvas untuk penelitian KampusKu:
  1) Research Canvas  (Problems, Literature Gaps, Research Questions, Goals, Contribution)
  2) Methodology Canvas (tabel blok A-E sesuai template)

Output: Metodologi_Kanvas_KampusKu.docx
"""

import os

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

# ----------------------------------------------------------------------------
# Palet & tipografi
# ----------------------------------------------------------------------------
GREEN_DARK = "16382C"
GREEN = "1F4E3D"
GREEN_LINE = "C9D8CE"
GREEN_ZEBRA = "F2F7F4"
GREEN_SOFT = "EEF4EF"
INK = "1F2B26"
GRAY = "5C6B62"
ORANGE = "B4532A"
WHITE = "FFFFFF"

FONT = "Segoe UI"

OUT_DOCX = "Metodologi_Kanvas_KampusKu.docx"

JUDUL = ("RANCANG BANGUN PROTOTIPE SISTEM INFORMASI AKADEMIK "
         "\u201cKAMPUSKU\u201d DENGAN FLUTTER DAN PENDEKATAN CROSS-PLATFORM")

# ----------------------------------------------------------------------------
# Blok Research Canvas
# ----------------------------------------------------------------------------
KANAS_ATAS = [
    ("01", "Problems", "Pendahuluan \u00a71.1",
     "Layanan akademik kampus masih bergantung pada SIA berbasis web desktop, sehingga "
     "jadwal, nilai, dan presensi sulit diakses saat mahasiswa berpindah perangkat. "
     "Sementara itu, membangun aplikasi native Android dan iOS menuntut dua basis kode "
     "dengan biaya dan waktu hampir dua kali lipat."),
    ("02", "Literature Gaps", "Tinjauan Pustaka \u00a72.2\u20132.4",
     "Studi Flutter terdahulu (Daeli & Romli, 2024; Ramadhan & Julkarnain, 2024) menelaah "
     "aplikasi umum, belum sistem informasi akademik di Indonesia. Belum ditemukan studi "
     "yang mengukur performa, kompatibilitas, dan usability UEQ dalam satu rangkaian."),
    ("03", "Research Questions", "Rumusan Masalah \u00a71.2",
     "Bagaimana merancang prototipe SIA KampusKu dengan Flutter sesuai kebutuhan mahasiswa? "
     "Bagaimana implementasi cross-platform berjalan di Android dan iOS? Bagaimana hasil uji "
     "performa, kompatibilitas, serta kepuasan pengguna?"),
]

KANAS_BAWAH = [
    ("04", "Goals", "Tujuan \u00a71.3",
     "Merancang dan membangun prototipe KampusKu (autentikasi, jadwal, nilai, presensi, "
     "profil) dengan satu basis kode Flutter, lalu mengevaluasi performa, kompatibilitas, "
     "dan kemudahan penggunaannya."),
    ("05", "Contribution / Novelty", "Abstrak & Hasil \u00a74",
     "Prototipe SIA lintas platform satu basis kode disertai bukti empiris: render 16 ms "
     "(60 fps), respons API 450 ms, kepuasan 87,5% (UEQ), dan efisiensi waktu pengembangan "
     "42% dibanding native. Integrasi dengan SIA produksi kampus masih perlu diuji."),
]

METODE_PAPER = ("Metode paper: Prototyping Model (Pressman), observasi, wawancara 50 mahasiswa "
                "& 10 dosen, black-box testing, dan evaluasi usability dengan UEQ.")

SUMBER = ("Sumber: Subekti dkk. (2025), artikel KampusKu, Mobile Programming. Rujukan memakai "
          "nomor bagian artikel; selaraskan nomor halaman saat dikutip di laporan.")

# ----------------------------------------------------------------------------
# Tabel Methodology Canvas (blok A-E)
# ----------------------------------------------------------------------------
MATRIKS = [
    ("A. Fokus dan bukti",
     "Gap mana, RQ apa, bukti apa yang diperlukan?",
     "Gap: kajian Flutter di Indonesia masih seputar aplikasi umum, belum SIA kampus, dan "
     "belum ada studi yang mengukur performa, kompatibilitas, serta usability sekaligus. "
     "RQ: (1) bagaimana merancang prototipe KampusKu dengan Flutter; (2) bagaimana "
     "implementasi cross-platform di Android dan iOS; (3) bagaimana hasil uji performa, "
     "kompatibilitas, dan kepuasan pengguna. Bukti yang diperlukan: (a) hasil observasi SIA "
     "berjalan dan wawancara 50 mahasiswa + 10 dosen; (b) daftar kebutuhan "
     "fungsional/non-fungsional berprioritas; (c) metrik teknis (waktu render, respons API, "
     "memori); (d) skor UEQ; (e) perbandingan waktu pengembangan dengan native."),

    ("B. Rancangan dan artefak",
     "Metode apa, mengapa, objek/versi dan baseline apa?",
     "Metode: Prototyping Model (Pressman, 2014) \u2014 analisis kebutuhan, perancangan, "
     "implementasi, pengujian, lalu iterasi. Alasan: kebutuhan pengguna akademik belum stabil "
     "sehingga prototipe perlu cepat diuji dan direvisi. Objek: prototipe KampusKu (Flutter "
     "3.24.0, Dart 3.5.0, arsitektur MVVM, Provider, REST API, SharedPreferences) pada Android "
     "API 24+/33 dan iOS 14+/16.5. Baseline: pengembangan native terpisah (Kotlin/Java + "
     "Swift) dan SIA berbasis web yang dipakai saat ini, dengan target awal 60 fps dan respons "
     "API di bawah 1 detik."),

    ("C. Peserta dan data",
     "Siapa/sumber apa, rekrutmen, jumlah dan alasannya?",
     "Peserta: 50 mahasiswa aktif dan 10 dosen pengguna SIA kampus, dipilih purposive, "
     "ditambah 4 penguji ahli untuk reviu prototipe. Alasan: 60 responden memenuhi batas "
     "minimum UEQ (\u00b130) agar skor stabil, dan 10 dosen mewakili sisi pengelola kelas "
     "serta nilai. Data sekunder: dokumen/kebijakan SIA kampus, statistik Kemendikbudristek "
     "2024, Statista 2024, dan 15 referensi jurnal 2019\u20132025. Etika: informed consent, "
     "identitas dan NIM disamarkan, data akademik pribadi tidak dipublikasikan."),

    ("D. Pelaksanaan",
     "Tahap, tugas, instrumen, pilot dan prosedur apa?",
     "Tahap & PIC: (1) analisis kebutuhan \u2014 observasi, wawancara, kebutuhan F-01\u2026F-08 "
     "(Ryan); (2) perancangan \u2014 user flow, wireframe, ERD, prototipe Figma (Ainul); "
     "(3) implementasi \u2014 Dart/MVVM, API, penyimpanan lokal (Ryan & Ainul); (4) pengujian "
     "& dokumentasi \u2014 black-box, performa, kompatibilitas, UEQ (Imam). Instrumen: pedoman "
     "wawancara, kuesioner UEQ 26 item/6 skala, lembar test case, Flutter DevTools, Postman. "
     "Pilot: kuesioner diuji ke 5\u201310 responden dan prototipe awal ke 3 pengguna. "
     "Prosedur: empat siklus prototipe, tiap siklus ditutup demo dan daftar revisi."),

    ("E. Analisis dan batas",
     "Indikator, rumus/kode, etika, ancaman dan batas klaim?",
     "Indikator: task success rate black-box (target 100% test case), waktu render per frame, "
     "respons API, penggunaan memori, kompatibilitas perangkat, dan skor UEQ per skala "
     "(Attractiveness, Perspicuity, Efficiency, Dependability, Stimulation, Novelty). Rumus: "
     "rerata skor UEQ per item menjadi skala; efisiensi waktu = (native \u2212 Flutter) / "
     "native \u00d7 100%. Ancaman validitas: sampel satu kampus, prototipe belum terhubung SIA "
     "produksi, perangkat iOS terbatas, dan bias self-report UEQ. Batas klaim: temuan berlaku "
     "untuk prototipe pada konteks satu kampus, bukan klaim kesiapan produksi."),
]

PEMETAAN = [
    ("A. Fokus dan bukti", "Pendahuluan \u00a71.1\u20131.2; Tinjauan Pustaka \u00a72.4"),
    ("B. Rancangan dan artefak", "Metode \u00a73.1 dan \u00a73.4 (Tahap 1\u20134)"),
    ("C. Peserta dan data", "Metode \u00a73.2\u20133.3; pengujian UEQ \u00a74.4"),
    ("D. Pelaksanaan", "Metode \u00a73.3\u20133.4; Hasil \u00a74.3\u20134.4"),
    ("E. Analisis dan batas", "Hasil \u00a74.4; Kesimpulan \u00a75.1\u20135.2"),
]

# ----------------------------------------------------------------------------
# Helper XML
# ----------------------------------------------------------------------------
def _set(el, tag, **attrs):
    child = OxmlElement(tag)
    for k, v in attrs.items():
        child.set(qn("w:" + k), v)
    el.append(child)
    return child


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    _set(tcPr, "w:shd", val="clear", color="auto", fill=color)


def cell_margins(cell, top=110, start=140, bottom=110, end=140):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = OxmlElement("w:" + tag)
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tcPr.append(mar)


def table_borders(table, color=GREEN_LINE, size=6, inside=True, val="single"):
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    borders = OxmlElement("w:tblBorders")
    edges = ["top", "left", "bottom", "right"]
    if inside:
        edges += ["insideH", "insideV"]
    for edge in edges:
        node = OxmlElement("w:" + edge)
        node.set(qn("w:val"), val)
        node.set(qn("w:sz"), str(size))
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)
        borders.append(node)
    tblPr.append(borders)


def clear_borders(table):
    table_borders(table, color="auto", size=0, inside=True, val="nil")


def fixed_layout(table):
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)


def row_height(row, cm, rule="atLeast"):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight")
    h.set(qn("w:val"), str(int(Cm(cm).twips)))
    h.set(qn("w:hRule"), rule)
    trPr.append(h)


def keep_with_next(par):
    par.paragraph_format.keep_with_next = True


def field(par, instr, size=8, color=GRAY):
    run = par.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), instr)
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), color)
    rPr.append(col)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = "1"
    r.append(t)
    fld.append(r)
    run._r.addnext(fld)


def para(container, text="", size=9, bold=False, color=INK, align=None,
         before=0, after=0, line=1.15, italic=False, font=FONT, caps=False):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if text:
        run = p.add_run(text)
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = font
        run.font.color.rgb = RGBColor.from_string(color)
        if caps:
            run.font.all_caps = True
    return p


# ----------------------------------------------------------------------------
# Bagian dokumen
# ----------------------------------------------------------------------------
def buat_header(section):
    header = section.header
    p = header.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(17.4), WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run("MOBILE PROGRAMMING\t")
    r.font.size = Pt(8)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = RGBColor.from_string(GRAY)
    field(p, "PAGE")


def judul_halaman(doc, teks, nomor_kanvas):
    p = para(doc, teks, size=21, bold=True, color=GREEN, after=2, line=1.05)
    p.paragraph_format.keep_with_next = True
    para(doc, nomor_kanvas, size=8.5, color=GRAY, after=10)


def blok_kanvas(cell, nomor, judul, sumber, isi, size_judul=9.5, size_isi=8.5):
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(nomor + "  ")
    r.font.size = Pt(size_judul)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = RGBColor.from_string(GREEN_DARK)
    r = p.add_run(judul)
    r.font.size = Pt(size_judul)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = RGBColor.from_string(GREEN_DARK)

    para(cell, sumber, size=7.5, color=ORANGE, after=5, line=1.0)
    para(cell, isi, size=size_isi, color=INK, after=0, line=1.2)


def halaman_research_canvas(doc):
    judul_halaman(doc, "Metodologi Kanvas: KampusKu sebagai titik awal",
                  "Mobile Programming \u00b7 Pengantar metodologi \u00b7 Halaman 1 dari 3")

    identitas = ("Ryan Athallah Subekti (240605110150) \u00b7 Muhammad Ainul Yakhin (240605110346) "
                 "\u00b7 Imam Abdul Hakim (240605110125)")
    para(doc, identitas, size=8.5, color=GRAY, after=1, line=1.2)
    para(doc, "Program Studi Informatika, Universitas Islam Negeri Maulana Malik Ibrahim Malang",
         size=8.5, color=GRAY, after=12, line=1.2)

    # Kartu kanvas: bingkai luar
    outer = doc.add_table(rows=1, cols=1)
    outer.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(outer)
    table_borders(outer, color=GREEN, size=12)
    card = outer.cell(0, 0)
    shade(card, "FBFDFC")
    card.width = Cm(17.4)
    cell_margins(card, top=220, start=300, bottom=240, end=300)

    # label kecil di dalam kartu
    p = card.paragraphs[0]
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("MOBILE PROGRAMMING")
    r.font.size = Pt(7)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = RGBColor.from_string(GRAY)
    r.font.all_caps = True

    para(card, JUDUL, size=11, bold=True, color=GREEN_DARK,
         align=WD_ALIGN_PARAGRAPH.CENTER, after=10, line=1.15)

    # grid 6 kolom
    grid = card.add_table(rows=2, cols=6)
    grid.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(grid)
    unit = 16.4 / 6
    for row in list(grid.rows):
        for i, c in enumerate(row.cells):
            c.width = Cm(unit)
    table_borders(grid, color=GREEN_DARK, size=10)

    for i, (nomor, judul, sumber, isi) in enumerate(KANAS_ATAS):
        blok_kanvas(grid.cell(0, i), nomor, judul, sumber, isi)
        shade(grid.cell(0, i), WHITE)
    row_height(grid.rows[0], 5.4)

    kiri = grid.cell(1, 0).merge(grid.cell(1, 1))
    kanan = grid.cell(1, 2).merge(grid.cell(1, 5))
    for cell, blok in ((kiri, KANAS_BAWAH[0]), (kanan, KANAS_BAWAH[1])):
        blok_kanvas(cell, *blok)
        shade(cell, WHITE)
    row_height(grid.rows[1], 3.9)

    # bar metode
    bar = card.add_table(rows=1, cols=1)
    bar.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(bar)
    table_borders(bar, color=GREEN_DARK, size=8)
    bcell = bar.cell(0, 0)
    bcell.width = Cm(16.4)
    shade(bcell, GREEN_SOFT)
    cell_margins(bcell, top=90, start=140, bottom=90, end=140)
    para(bcell, METODE_PAPER, size=8.5, color=INK, after=0, line=1.15)

    para(doc, SUMBER, size=7.5, color=ORANGE, before=8, after=0, line=1.2)


def halaman_methodology_canvas(doc):
    doc.add_page_break()
    judul_halaman(doc, "Methodology Canvas",
                  "Mobile Programming \u00b7 Template blok A\u2013E \u00b7 Halaman 2 dari 3")

    para(doc, "Isi kanvas diturunkan dari Pendahuluan, Tinjauan Pustaka, dan Metode Penelitian "
              "artikel KampusKu, lalu dilengkapi rencana kerja kelompok.",
         size=8.5, color=GRAY, after=12, line=1.2)

    table = doc.add_table(rows=1 + len(MATRIKS), cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(table)
    widths = (3.7, 5.0, 8.7)
    table_borders(table, color="D3DED7", size=6)

    header = table.rows[0]
    header.cells[0].width = Cm(widths[0])
    header.cells[1].width = Cm(widths[1])
    header.cells[2].width = Cm(widths[2])
    for i, teks in enumerate(("Blok", "Pertanyaan yang harus dijawab", "Isian kelompok")):
        cell = header.cells[i]
        shade(cell, GREEN_DARK)
        cell_margins(cell, top=110, start=140, bottom=110, end=140)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(teks)
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(WHITE)
    row_height(header, 0.95)

    for idx, (blok, pertanyaan, isian) in enumerate(MATRIKS, start=1):
        row = table.rows[idx]
        zebra = idx % 2 == 0
        for c in row.cells:
            if zebra:
                shade(c, GREEN_ZEBRA)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            cell_margins(c, top=100, start=140, bottom=100, end=140)

        p = row.cells[0].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1
        r = p.add_run(blok)
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(GREEN_DARK)

        p = row.cells[1].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1
        r = p.add_run(pertanyaan)
        r.font.size = Pt(8.5)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(INK)

        p = row.cells[2].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.12
        r = p.add_run(isian)
        r.font.size = Pt(8)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(INK)

    para(doc, "Isian awal diturunkan dari Introduction dan matriks literatur kelompok. "
              "Perbarui kolom isian setiap kali instrumen atau jumlah responden berubah.",
         size=7.5, color=ORANGE, before=8, after=0, line=1.25)

    # Catatan pemetaan
    para(doc, "Pemetaan blok kanvas ke artikel", size=10, bold=True, color=GREEN,
         before=16, after=2)
    para(doc, "Gunakan tabel ini saat menyusun bab Metode agar setiap isian kanvas punya "
              "rujukan yang bisa diperiksa dosen/penguji.",
         size=8, color=GRAY, after=8, line=1.2)

    map_table = doc.add_table(rows=1 + len(PEMETAAN), cols=2)
    map_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(map_table)
    table_borders(map_table, color="D3DED7", size=4)

    head = map_table.rows[0]
    for i, teks in enumerate(("Blok", "Sumber isian pada artikel KampusKu")):
        cell = head.cells[i]
        cell.width = Cm((5.4, 12.0)[i])
        shade(cell, GREEN_SOFT)
        cell_margins(cell, top=90, start=140, bottom=90, end=140)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(teks)
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(GREEN_DARK)

    for idx, (blok, sumber) in enumerate(PEMETAAN, start=1):
        row = map_table.rows[idx]
        for c in row.cells:
            cell_margins(c, top=80, start=140, bottom=80, end=140)
        row.cells[0].width = Cm(5.4)
        row.cells[1].width = Cm(12.0)
        p = row.cells[0].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(blok)
        r.font.size = Pt(8.5)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(INK)
        p = row.cells[1].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(sumber)
        r.font.size = Pt(8.5)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(INK)


def halaman_lampiran(doc):
    doc.add_page_break()
    judul_halaman(doc, "Lampiran: bukti yang wajib dilampirkan",
                  "Mobile Programming \u00b7 Checklist pengumpulan \u00b7 Halaman 3 dari 3")

    para(doc, "Kanvas baru sah sebagai janji metodologis bila setiap klaim punya bukti. "
              "Centang butir berikut sebelum dikumpulkan.",
         size=8.5, color=GRAY, after=12, line=1.2)

    butir = [
        ("A", "Matriks literatur (15 referensi) dan pernyataan gap yang eksplisit."),
        ("A", "Rumusan masalah, tujuan, dan daftar kebutuhan F-01\u2026F-08 berprioritas."),
        ("B", "Diagram alur prototyping, arsitektur MVVM, ERD, dan tautan prototipe Figma."),
        ("B", "Spesifikasi versi Flutter/Dart serta daftar perangkat dan OS yang diuji."),
        ("C", "Kriteria inklusi responden, jumlah (50 mahasiswa, 10 dosen), dan surat izin."),
        ("D", "Pedoman wawancara, kuesioner UEQ 26 item, dan lembar test case black-box."),
        ("D", "Bukti pilot: revisi kuesioner dan catatan demo prototipe siklus pertama."),
        ("E", "Tabel skor UEQ per skala beserta rumus dan cara perhitungannya."),
        ("E", "Daftar ancaman validitas dan batas klaim yang disetujui seluruh anggota."),
    ]

    check = doc.add_table(rows=len(butir), cols=3)
    check.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(check)
    table_borders(check, color="D3DED7", size=4)
    widths = (1.4, 1.2, 14.8)
    for idx, (blok, teks) in enumerate(butir):
        row = check.rows[idx]
        for i in range(3):
            row.cells[i].width = Cm(widths[i])
            cell_margins(row.cells[i], top=90, start=120, bottom=90, end=120)
            row.cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = row.cells[0].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run("\u2610")
        r.font.size = Pt(11)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(GREEN)

        p = row.cells[1].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(blok)
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(GREEN_DARK)

        p = row.cells[2].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(teks)
        r.font.size = Pt(8.5)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(INK)

    para(doc, "Catatan: angka pada blok Contribution (16 ms, 450 ms, 87,5%, 42%) berasal dari "
              "artikel KampusKu. Ganti dengan hasil pengukuran kelompok sendiri bila datanya "
              "diperbarui.",
         size=7.5, color=ORANGE, before=10, after=0, line=1.25)


def main():
    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(9)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.7)
    section.bottom_margin = Cm(1.6)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)
    section.header_distance = Cm(1.0)
    buat_header(section)

    halaman_research_canvas(doc)
    halaman_methodology_canvas(doc)
    halaman_lampiran(doc)

    doc.save(OUT_DOCX)
    print("DOCX dibuat:", os.path.abspath(OUT_DOCX))


if __name__ == "__main__":
    main()
