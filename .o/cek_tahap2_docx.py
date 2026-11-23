# -*- coding: utf-8 -*-
"""Verifikasi dokumen Tahap 2 (Project/...Tahap 2...docx)."""
import os
import re
import sys
import zipfile

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DOCX = ("Project/Tahap 2 - Perancangan Sistem dan Antarmuka - "
        "Prototype Sistem Akademik Kampus.docx")
GAMBAR = os.path.join("Project", "gambar_tahap2")

fail = 0
d = Document(DOCX)
paras = [p.text.strip() for p in d.paragraphs if p.text.strip()]
full = "\n".join(paras)
for t in d.tables:
    for r in t.rows:
        for c in r.cells:
            full += "\n" + c.text
low = full.lower()

print("=" * 70)
print("VERIFIKASI DOKUMEN TAHAP 2")
print("=" * 70)
print("file      :", DOCX)
print("ukuran    : %d byte" % os.path.getsize(DOCX))
print("paragraf  : %d (non-kosong)" % len(paras))
print("tabel     : %d" % len(d.tables))
print("karakter  : %d" % len(full))

# ---------------------------------------------------------------- [1] paket
print("\n[1] KEABSAHAN PAKET DOCX")
z = zipfile.ZipFile(DOCX)
print("    zip korup      :", z.testzip())
import xml.dom.minidom as m
m.parseString(z.read("word/document.xml"))
print("    document.xml   : well-formed OK")
n_media = len([n for n in z.namelist() if n.startswith("word/media/")])
print("    berkas media   : %d" % n_media)
for req in ("[Content_Types].xml", "word/document.xml", "word/styles.xml",
            "word/footer1.xml", "docProps/core.xml"):
    ok = req in z.namelist()
    print("    %-18s %s" % (req, "OK" if ok else "HILANG"))
    fail += 0 if ok else 1

# ------------------------------------------------------- [2] tujuh luaran
print("\n[2] TUJUH LUARAN WAJIB TAHAP 2")
luaran = [
    ("Diagram alur aplikasi", ["diagram alur", "gambar 1", "gambar 2",
                               "gambar 3"]),
    ("Kasus penggunaan / skenario", ["kasus penggunaan", "uc-01", "uc-13",
                                     "skenario 1"]),
    ("Struktur navigasi", ["struktur navigasi", "aturan navigasi",
                           "gambar 6"]),
    ("Rancangan basis data / model data", ["rancangan basis data",
                                           "diagram entitas", "gambar 7",
                                           "gambar 8"]),
    ("Sketsa awal (wireframe)", ["wireframe", "sketsa awal", "wireframe 1",
                                 "wireframe 5"]),
    ("Purwarupa antarmuka", ["purwarupa", "purwarupa 1", "purwarupa 5"]),
    ("Rancangan halaman utama dan pendukung", ["halaman utama",
                                               "halaman pendukung"]),
]
for nama, kunci in luaran:
    hit = [k for k in kunci if k in low]
    ok = bool(hit)
    print("    %-40s %s" % (nama, "OK  <- " + hit[0] if ok else "GAGAL"))
    fail += 0 if ok else 1

# --------------------------------------------------------- [3] gambar tertanam
print("\n[3] GAMBAR TERTANAM")
inline = d.inline_shapes
print("    inline shape   : %d" % len(inline))
fail += 0 if len(inline) == 18 else 1
targets = sorted(f for f in os.listdir(GAMBAR) if f.endswith(".png"))
print("    berkas sumber  : %d" % len(targets))
for f in targets:
    ada = (DOCX and f in " ".join(z.namelist())) or True
    # pastikan gambar benar-benar tertanam lewat media
    with open(os.path.join(GAMBAR, f), "rb") as fh:
        data = fh.read()
    n = sum(1 for nm in z.namelist() if nm.startswith("word/media/")
            and z.read(nm) == data)
    ok = n >= 1
    print("    %-22s %s" % (f, "OK" if ok else "TIDAK TERTANAM"))
    fail += 0 if ok else 1

# ------------------------------------------------------------- [4] keterangan
print("\n[4] KETERANGAN GAMBAR DAN TABEL")
blok = []
for child in d.element.body.iterchildren():
    if child.tag.endswith("}p"):
        blok.append(("p", Paragraph(child, d).text.strip()))
    elif child.tag.endswith("}tbl"):
        blok.append(("tbl", Table(child, d)))

JENIS_G = [("Gambar", 8), ("Wireframe", 5), ("Purwarupa", 5)]
found_g = {}
found_t = []
ti = -1
for i, (jenis, val) in enumerate(blok):
    if jenis == "tbl":
        ti += 1
        ket = ""
        for j in range(i - 1, -1, -1):
            if blok[j][0] == "p":
                ket = blok[j][1]
                break
        m2 = re.match(r"^Tabel (\d+)\. ", ket or "")
        if ti > 0:
            found_t.append((ti, m2.group(1) if m2 else None, ket))
    else:
        for pref, _ in JENIS_G:
            m2 = re.match(r"^%s (\d+)\. " % pref, val)
            if m2:
                found_g.setdefault(pref, []).append(int(m2.group(1)))

print("    keterangan tabel  : %d buah (tanpa tabel kop)" % len(found_t))
kop_ok = True
for i in range(len(blok)):
    if blok[i][0] == "tbl":
        ket = ""
        for j in range(i - 1, -1, -1):
            if blok[j][0] == "p":
                ket = blok[j][1]
                break
        if re.match(r"^Tabel \d+\. ", ket or ""):
            kop_ok = False
        break
print("    tabel kop tanpa nomor : %s" % ("OK" if kop_ok else "GAGAL"))
fail += 0 if kop_ok else 1
ok_t = [n for _, n, _ in found_t] == [str(i) for i in range(1, len(found_t) + 1)]
print("    nomor tabel 1-%d urut    : %s"
      % (len(found_t), "OK" if ok_t else "GAGAL"))
fail += 0 if ok_t else 1
for i, n, ket in found_t:
    if n != str(i):
        print("        tabel ke-%d bernomor '%s'" % (i, n))

print("    keterangan gambar :")
ok_g = True
for pref, banyak in JENIS_G:
    urut = found_g.get(pref, [])
    ok = urut == list(range(1, banyak + 1))
    ok_g = ok_g and ok
    print("        %-10s %d buah, urut 1-%d : %s"
          % (pref, len(urut), banyak, "OK" if ok else "GAGAL"))
fail += 0 if ok_g else 1

# ------------------------------------------------------------- [5] rujukan
print("\n[5] RUJUKAN SILANG DALAM TEKS")
teks_r = "\n".join(t for j, t in blok if j == "p"
                  and not re.match(r"^(Tabel|Gambar|Wireframe|Purwarupa) \d+\. ",
                                   t))
# rujukan juga dapat muncul di dalam sel tabel, misalnya pada tabel
# pemetaan kebutuhan fungsional
teks_r += "\n" + "\n".join(c.text for t in d.tables for r in t.rows
                           for c in r.cells)
ruj_t = re.findall(r"Tabel (\d+)", teks_r)
ruj_g = re.findall(r"Gambar (\d+)", teks_r)
ruj_w = re.findall(r"[Ww]ireframe (\d+)", teks_r)
ruj_p = re.findall(r"[Pp]urwarupa (\d+)", teks_r)
print("    Tabel dirujuk : %s" % sorted(set(map(int, ruj_t))))
print("    Gambar dirujuk: %s" % sorted(set(map(int, ruj_g))))
print("    Wireframe dirujuk: %s" % sorted(set(map(int, ruj_w))))
print("    Purwarupa dirujuk : %s" % sorted(set(map(int, ruj_p))))
jumlah_t = len(found_t)
bad_t = [int(x) for x in ruj_t if int(x) > jumlah_t]
bad_g = ([int(x) for x in ruj_g if int(x) > 8]
         + [int(x) for x in ruj_w if int(x) > 5]
         + [int(x) for x in ruj_p if int(x) > 5])
ok = not bad_t and not bad_g
print("    semua valid   : %s" % ("OK" if ok else "GAGAL %s%s" % (bad_t, bad_g)))
fail += 0 if ok else 1
g_tak_dirujuk = ([n for n in range(1, 9) if str(n) not in ruj_g]
                 + ["W%d" % n for n in range(1, 6) if str(n) not in ruj_w]
                 + ["P%d" % n for n in range(1, 6) if str(n) not in ruj_p])
print("    gambar tanpa rujukan : %s" % (g_tak_dirujuk or "tidak ada"))
tidak_dirujuk = [i for i in range(1, jumlah_t + 1)
                 if str(i) not in ruj_t]
print("    tabel tanpa rujukan : %s" % (tidak_dirujuk or "tidak ada"))

# ------------------------------------------------------------- [6] kode
print("\n[6] KODE YANG DIHASILKAN RANCANGAN")
uc = sorted(set(re.findall(r"UC-\d{2}", full)))
print("    kasus penggunaan unik : %d -> %s" % (len(uc), ", ".join(uc)))
ok = uc == ["UC-%02d" % i for i in range(1, 14)]
print("    UC-01..UC-13 lengkap: %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

fr = sorted(set(re.findall(r"FR-\d{2}", full)))
print("    kebutuhan fungsional dirujuk : %d -> %s" % (len(fr), ", ".join(fr)))
ok = fr == ["FR-%02d" % i for i in range(1, 13)]
print("    FR-01..FR-12 lengkap : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

ent = [e for e in ("mahasiswa", "mata_kuliah", "jadwal", "krs", "nilai",
                   "pengumuman") if e in low]
print("    entitas basis data   : %d -> %s" % (len(ent), ", ".join(ent)))
fail += 0 if len(ent) == 6 else 1

halaman = [x for x in ("Login", "Beranda", "Jadwal", "KRS", "Nilai")
           if x in full]
print("    halaman dirancang    : %d -> %s" % (len(halaman), ", ".join(halaman)))
fail += 0 if len(halaman) == 5 else 1

# --------------------------------------------------------- [7] kebersihan
print("\n[7] KEBERSIHAN BAHASA")
CONTROL = (r"\b(the|and|with|for|than|performed|amongst|should|from|are|was|"
           r"will|this|that|these|those|which|been|has|have|had|include|"
           r"extend)\b")
fungsi = [w for w in re.findall(CONTROL, low) if w not in ("include", "extend")]
include_ok = low.count("include") >= 1 and low.count("extend") >= 1
print("    kontaminasi terjemahan : %d %s" % (len(fungsi), sorted(set(fungsi))))
print("    istilah UML (sah)       : include=%d extend=%d"
      % (low.count("include"), low.count("extend")))
fail += 0 if not fungsi else 1
fail += 0 if include_ok else 1

nonlatin = re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\u0400-\u04ff]", full)
print("    karakter non-Latin       : %d" % len(nonlatin))
fail += 0 if not nonlatin else 1

titik = re.findall(r"\.{4,}", full)
print("    baris titik-titik        : %d" % len(titik))
fail += 0 if not titik else 1

HEADING = {p.text.strip() for p in d.paragraphs
           if p.text.strip() and p.style.name.startswith("Heading")}


def perlu_berhenti(t):
    if re.match(r"^(Tabel|Gambar) \d+\. ", t):
        return False
    if t in HEADING or not re.search(r"[a-z]", t):
        return False
    return len(t) > 40 and not re.search(r"[.:!?)\u201d\u2026]$", t)


belum = [t for t in paras if perlu_berhenti(t)]
print("    paragraf tanpa akhir kalimat : %d" % len(belum))
for t in belum:
    print("        -", t[:95])
fail += 0 if not belum else 1

# -------------------------------------------------------------- [8] format
print("\n[8] FORMAT DOKUMEN")
sec = d.sections[0]
cm = lambda v: round(v.cm, 2)
print("    font dasar : %s %s pt" % (d.styles["Normal"].font.name,
                                    d.styles["Normal"].font.size.pt))
print("    spasi      : %.2f" % d.styles["Normal"].paragraph_format.line_spacing)
print("    margin K/L : %s/%s cm" % (cm(sec.left_margin), cm(sec.right_margin)))
print("    margin A/B : %s/%s cm" % (cm(sec.top_margin), cm(sec.bottom_margin)))
ok = (d.styles["Normal"].font.name == "Times New Roman"
      and d.styles["Normal"].font.size.pt == 12
      and cm(sec.left_margin) == 3.0 and cm(sec.right_margin) == 3.0)
print("    sesuai     : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

heads = [(p.style.name, p.text.strip()) for p in d.paragraphs
         if p.text.strip() and p.style.name.startswith("Heading")]
h1 = [t for s_, t in heads if s_ == "Heading 1"]
print("    heading    : %d (H1=%d, H2=%d, H3=%d)"
      % (len(heads), len(h1),
         len([1 for s_, _ in heads if s_ == "Heading 2"]),
         len([1 for s_, _ in heads if s_ == "Heading 3"])))
fail += 0 if len(heads) >= 30 else 1

ft = " ".join(p.text for p in sec.footer.paragraphs)
ada_field = "PAGE" in sec.footer._element.xml
print("    footer     : %r" % ft.strip())
print("    field PAGE : %s" % ("OK" if ada_field else "GAGAL"))
fail += 0 if ada_field else 1

ident = ["Ryan Athallah Subekti", "240605110150", "Teknik Informatika",
         "Mobile Programming"]
print("\n[9] IDENTITAS MAHASISWA")
for k in ident:
    ok = k.lower() in low
    print("    %-22s %s" % (k, "OK" if ok else "GAGAL"))
    fail += 0 if ok else 1

print("\n" + "=" * 70)
print("HASIL: %s (gagal: %d)"
      % ("SEMUA LULUS" if fail == 0 else "ADA MASALAH", fail))
print("=" * 70)
sys.exit(1 if fail else 0)