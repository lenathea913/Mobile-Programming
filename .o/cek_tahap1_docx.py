# -*- coding: utf-8 -*-
"""Verifikasi akhir dokumen Tahap 1 (Project/...docx)."""
import re
import sys

from docx import Document
from docx.shared import Pt

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DOCX = "Project/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem AkademikCampus.docx"
DOCX = "Project/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus.docx"

d = Document(DOCX)
paras = [p.text.strip() for p in d.paragraphs if p.text.strip()]
full = "\n".join(paras)
for t in d.tables:
    for r in t.rows:
        for c in r.cells:
            full += "\n" + c.text

fail = 0

print("=" * 68)
print("VERIFIKASI DOKUMEN TAHAP 1")
print("=" * 68)
print("file       : %s" % DOCX)
print("paragraf   : %d (non-kosong)" % len(paras))
print("tabel      : %d" % len(d.tables))
print("karakter   : %d" % len(full))

# 1. Judul resmi utuh
print("\n[1] JUDUL RESMI")
judul = open("Project/Judul.txt", encoding="utf-8").read().strip()
judul = judul.splitlines()[0].strip()
ok = judul in full
print("    Judul.txt  : %s" % judul)
print("    tercakup   : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

# 2. Tujuh luaran wajib
print("\n[2] LUARAN WAJIB TAHAP 1")
luaran = [
    ("Judul aplikasi", ["judul aplikasi", "implementasi pendekatan cross-platform"]),
    ("Latar belakang & permasalahan", ["latar belakang", "permasalahan"]),
    ("Tujuan pengembangan", ["tujuan pengembangan"]),
    ("Identifikasi pengguna", ["identifikasi pengguna"]),
    ("Kebutuhan fungsional", ["kebutuhan fungsional"]),
    ("Kebutuhan nonfungsional", ["kebutuhan nonfungsional"]),
    ("Daftar fitur utama", ["fitur utama"]),
    ("Deskripsi solusi", ["deskripsi singkat solusi", "solusi yang ditawarkan"]),
]
low = full.lower()
for name, keys in luaran:
    hit = [k for k in keys if k in low]
    ok = bool(hit)
    print("    %-32s %s" % (name, "OK  <- " + hit[0] if ok else "GAGAL"))
    fail += 0 if ok else 1

# 3. Heading
print("\n[3] STRUKTUR HEADING")
h = [(p.style.name, p.text.strip()) for p in d.paragraphs
     if p.text.strip() and p.style.name.startswith("Heading")]
print("    total heading : %d" % len(h))
h1 = [t for s, t in h if s == "Heading 1"]
h2 = [t for s, t in h if s == "Heading 2"]
print("    Heading 1     : %d" % len(h1))
print("    Heading 2     : %d" % len(h2))
ok = len(h) >= 15
print("    minimal 15    : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

# 4. Tabel
print("\n[4] TABEL")
for i, t in enumerate(d.tables):
    print("    tabel %d : %d baris x %d kolom" % (i + 1, len(t.rows), len(t.columns)))
fr = d.tables[3]
nfr = d.tables[4]
fitur = d.tables[5]
print("    baris data fungsional   : %d" % (len(fr.rows) - 1))
print("    baris data nonfungsional : %d" % (len(nfr.rows) - 1))
print("    baris fitur utama       : %d" % (len(fitur.rows) - 1))
ok = len(fr.rows) - 1 == 12 and len(nfr.rows) - 1 == 10 and len(fitur.rows) - 1 == 8
print("    12 FR / 10 NFR / 8 fitur: %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

# 5. Kode unik
print("\n[5] KODE KEBUTUHAN")
frc = sorted(set(re.findall(r"FR-\d{2}", full)))
nfrc = sorted(set(re.findall(r"NFR-\d{2}", full)))
print("    FR  unik : %d -> %s" % (len(frc), ", ".join(frc)))
print("    NFR unik : %d -> %s" % (len(nfrc), ", ".join(nfrc)))
ok = len(frc) == 12 and len(nfrc) == 10
print("    sesuai   : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

# 6. Kata asing / sisa basa
print("\n[6] KEBERSIHAN BAHASA")
# Kata fungsi/konektor Inggris = tanda kontaminasi terjemahan (mis. sisa mesin
# terjemahan seperti "fungsi yang performed" atau "Uji amongst pengguna").
CONTROL = (r"\b(the|and|with|for|than|performed|amongst|should|from|are|was|"
           r"will|this|that|these|those|which|been|has|have|had)\b")
# Istilah teknis yang sah dipakai apa adanya dalam dokumentasi Flutter/UI
# Indonesia: login, tab, widget, user, page.
TECHNICAL = (r"\b(login|logout|tab|widget|user|page|snackbar|navbar)\b")
fungsi = re.findall(CONTROL, low)
teknis = sorted(set(re.findall(TECHNICAL, low)))
print("    kontaminasi terjemahan : %d %s" % (len(fungsi), sorted(set(fungsi))))
print("    istilah teknis diizinkan: %d %s" % (len(teknis), teknis))
fail += 0 if not fungsi else 1

nonlatin = re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\u0400-\u04ff]", full)
print("    karakter non-Latin   : %d" % len(nonlatin))
fail += 0 if not nonlatin else 1

titik = re.findall(r"\.{4,}", full)
print("    baris titik-titik    : %d" % len(titik))
fail += 0 if not titik else 1

# Keterangan tabel sengaja tidak diakhiri titik (konvensi caption), dan heading
# juga bukan kalimat, jadi keduanya dikecualikan dari pemeriksaan ini.
HEADING = {p.text.strip() for p in d.paragraphs
           if p.text.strip() and p.style.name.startswith("Heading")}


def _perlu_berhenti(p):
    if re.match(r"^Tabel \d+\. ", p):
        return False
    # heading dan judul tidak berupa kalimat
    if p in HEADING or not re.search(r"[a-z]", p):
        return False
    return len(p) > 40 and not re.search(r"[.:!?\u2026)\u201d]$", p)


belum = [p for p in paras if _perlu_berhenti(p)]
print("    paragraf tanpa akhir kalimat : %d" % len(belum))
for p in belum:
    print("        - %s" % p[:95])
fail += 0 if not belum else 1

# 7. Format
print("\n[7] FORMAT")
sec = d.sections[0]
cm = lambda v: round(v.cm, 2)
print("    font dasar : %s %spt" % (d.styles["Normal"].font.name,
                                   d.styles["Normal"].font.size.pt
                                   if d.styles["Normal"].font.size else "-"))
print("    spasi      : %.2f" % d.styles["Normal"].paragraph_format.line_spacing)
print("    margin K/L : %s/%s cm" % (cm(sec.left_margin), cm(sec.right_margin)))
print("    margin A/B : %s/%s cm" % (cm(sec.top_margin), cm(sec.bottom_margin)))
ok = (d.styles["Normal"].font.name == "Times New Roman"
      and cm(sec.left_margin) == 3.0 and cm(sec.right_margin) == 3.0)
print("    sesuai     : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

# 8. Footer
print("\n[8] FOOTER")
ft = " ".join(p.text for p in sec.footer.paragraphs)
has_field = "PAGE" in sec.footer._element.xml
print("    teks footer : %r" % ft.strip())
print("    field PAGE  : %s" % ("OK" if has_field else "GAGAL"))
fail += 0 if has_field else 1

# 9. Identitas
print("\n[9] IDENTITAS MAHASISWA")
for key in ["Ryan Athallah Subekti", "240605110150", "Teknik Informatika",
            "Mobile Programming"]:
    ok = key.lower() in low
    print("    %-22s %s" % (key, "OK" if ok else "GAGAL"))
    fail += 0 if ok else 1

# 10. Keterangan tabel dan rujukan silang
print("\n[10] KETERANGAN TABEL DAN RUJUKAN")
from docx.table import Table  # noqa: E402
from docx.text.paragraph import Paragraph  # noqa: E402

HARAP = [
    "Ringkasan Judul dan Topik Aplikasi",
    "Identifikasi Pengguna dan Kebutuhannya",
    "Daftar Kebutuhan Fungsional Aplikasi",
    "Daftar Kebutuhan Nonfungsional Aplikasi",
    "Daftar Fitur Utama Aplikasi",
    "Kesesuaian Permasalahan dan Solusi yang Ditawarkan",
    "Teknologi dan Alat yang Digunakan",
]
blok = []
for child in d.element.body.iterchildren():
    if child.tag.endswith("}p"):
        blok.append(("p", Paragraph(child, d).text.strip()))
    elif child.tag.endswith("}tbl"):
        blok.append(("tbl", Table(child, d)))

ti = -1
for i, (jenis, val) in enumerate(blok):
    if jenis != "tbl":
        continue
    ti += 1
    ket = ""
    for j in range(i - 1, -1, -1):
        if blok[j][0] == "p":
            ket = blok[j][1]
            break
    m = re.match(r"^Tabel (\d+)\. (.+)$", ket)
    if ti == 0:
        ok = not ket.startswith("Tabel ")
        ket_tampil = "tanpa nomor (kop)" if ok else ket
    else:
        ok = bool(m) and int(m.group(1)) == ti and m.group(2) == HARAP[ti - 1]
        ket_tampil = m.group(0) if m else repr(ket)
    print("    tabel %d : %-56s %s" % (ti, ket_tampil, "OK" if ok else "GAGAL"))
    fail += 0 if ok else 1

ruj = []
for jenis, t in blok:
    if jenis == "p" and not re.match(r"^Tabel \d+\. ", t):
        ruj += re.findall(r"Tabel (\d+)", t)
print("    rujukan di badan teks : %s" % ruj)
ok = ruj == [str(k) for k in range(1, len(HARAP) + 1)]
print("    sesuai urutan 1-7      : %s" % ("OK" if ok else "GAGAL"))
fail += 0 if ok else 1

print("\n" + "=" * 68)
print("HASIL: %s (gagal: %d)" % ("SEMUA LULUS" if fail == 0 else "ADA MASALAH", fail))
print("=" * 68)
sys.exit(1 if fail else 0)
