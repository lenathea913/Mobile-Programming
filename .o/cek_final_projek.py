# -*- coding: utf-8 -*-
"""
Laporan akhir — cek apakah projek kampus_ku sudah final.

Metode:
- Jalankan cek_tahap1_docx.py dan cek_tahap2_docx.py, catat exit code.
- Verifikasi mandiri: ukuran halaman A4 + semua 18 inline shape <= 15.0 cm.
- Catat juga state file dart & tes flutter bila ada.
"""
import sys, zipfile, re, subprocess

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

proj = "Project"
f1 = f"{proj}/Tahap 1 - Menentukan Judul dan Topik - Prototype Sistem Akademik Kampus.docx"
f2 = f"{proj}/Tahap 2 - Perancangan Sistem dan Antarmuka - Prototype Sistem Akademik Kampus.docx"

TWIP = 1440 / 2.54  # 1 cm dalam twip


def cek_halaman_wide(dok:
                     str
                     ) -> dict:
    with zipfile.ZipFile(dok) as z:
        doc = z.read("word/document.xml").decode("utf-8")
    pg = re.search(r'<w:pgSz[^>]*/>', doc)
    w = int(re.search(r'w:w="(\d+)"', pg.group(0)).group(1))
    h = int(re.search(r'w:h="(\d+)"', pg.group(0)).group(1))
    return {
        "lebar_cm": w / TWIP,
        "tinggi_cm": h / TWIP,
        "a4": abs(w / TWIP - 21.0) < 0.01 and abs(h / TWIP - 29.7) < 0.01,
        "letter": abs(w / TWIP - 21.59) < 0.01 and abs(h / TWIP - 27.94) < 0.01,
    }


def cek_gambar(dok: str) -> dict:
    with zipfile.ZipFile(dok) as z:
        doc = z.read("word/document.xml").decode("utf-8")
    ext = re.findall(r'<a:ext[^>]*>', doc)
    lebar = []
    for t in ext:
        m = re.search(r'cx="(\d+)"', t)
        if m:
            lebar.append(int(m.group(1)) / 360000)
    maks = max(lebar) if lebar else 0.0
    return {
        "jumlah": len(lebar),
        "maks_lebar_cm": maks,
        "melebihi_15": [round(l, 3) for l in lebar if l > 15.0],
        "semua_leq_15": all(l <= 15.0 for l in lebar),
    }


def run(cmd: str):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


print("=" * 70)
print("CEK FINAL: apakah projek kampus_ku sudah final?")
print("=" * 70)

# 1) Verifier resmi Tahap 1 dan Tahap 2
for label, script in [("TAHAP 1", "cek_tahap1_docx.py"),
                      ("TAHAP 2", "cek_tahap2_docx.py")]:
    code, out = run(f'python {script}')
    print(f"\n[{label}] {script}: exit={code}")
    if code != 0:
        print(out[-4000:])

# 2) Verifikasi mandiri ukuran halaman + lebar gambar
for dok, nama in [(f1, "Tahap 1"), (f2, "Tahap 2")]:
    hp = cek_halaman_wide(dok)
    gm = cek_gambar(dok)
    print(f"\n[{nama}] ukuran halaman: {hp['lebar_cm']:.3f} x {hp['tinggi_cm']:.3f} cm "
          f"(A4={hp['a4']}, Letter={hp['letter']})")
    print(f"[{nama}] gambar embed: {gm['jumlah']} buah, "
          f"max lebar={gm['maks_lebar_cm']:.3f} cm, "
          f">15 cm={len(gm['melebihi_15'])} buah, "
          f"semua<=15 cm={gm['semua_leq_15']}")

# Ringkasan akhir
print("\n" + "=" * 70)
print("RINGKASAN")
print("=" * 70)
code1, _ = run("python cek_tahap1_docx.py")
code2, _ = run("python cek_tahap2_docx.py")
ok_halaman = cek_halaman_wide(f2)["a4"]
ok_lebar = cek_gambar(f2)["semua_leq_15"]
print(f"  T1 verifier exit : {code1}")
print(f"  T2 verifier exit : {code2}")
print(f"  Halaman T2 A4    : {ok_halaman}")
print(f"  Gambar T2 <=15cm: {ok_lebar}")
final = code1 == 0 and code2 == 0 and ok_halaman and ok_lebar
print(f"\nKESIMPULAN : {'PRODUK FINAL — semua cek lulus' if final else 'Masih ada yang perlu diperbaiki'}")
