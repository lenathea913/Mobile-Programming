import sys
import re

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = "kampus_ku/lib/screens/"

# (file, nama_variabel_penerima, nama_fungsi_lokal, daftar_model)
RENCANA = [
    ("jadwal_screen.dart", "_jadwalList", "jadwalLokal", "JadwalModel"),
    ("nilai_screen.dart", "_nilaiList", "nilaiLokal", "NilaiModel"),
    ("presensi_screen.dart", "_presensiList", "presensiLokal", "PresensiModel"),
]

GANTI = (
    "    // Bila server tidak membalas, pakai data lokal dari\n"
    "    // lib/data/data_lokal.dart supaya prototipe tetap bisa\n"
    "    // dijalankan tanpa backend.\n"
    "    {var} = {fun}()\n"
    "        .map((m) => {mod}.fromJson(m))\n"
    "        .toList();\n"
)


def tanpa_blok_dummy(teks, var, fun, mod):
    """Hapus blok `if (<var kosong>) { ...dummy... } else { <var> = ...; }`."""
    # Pola mencakup komentar "data dummy" bila ada, lalu if/else-nya.
    pola = (
        r"[ \t]*//[^\n]*[Dd]ummy[^\n]*\n"
        r"[ \t]*if \([^\n]*\.isEmpty\) \{\n"
        r".*?"
        r"\n[ \t]*\} else \{\n"
        r"[ \t]*" + re.escape(var) + r" = [^\n]*\n"
        r"[ \t]*\}\n"
    )
    hasil, jumlah = re.subn(
        pola, GANTI.format(var=var, fun=fun, mod=mod), teks, flags=re.DOTALL
    )
    return hasil, jumlah


total = 0
for nama_file, var, fun, mod in RENCANA:
    path = BASE + nama_file
    with open(path, encoding="utf-8") as f:
        teks = f.read()

    teks_baru, jumlah = tanpa_blok_dummy(teks, var, fun, mod)
    if jumlah != 1:
        # Perlu diperiksa manual: pola tidak cocok atau ambigu.
        print(f"{nama_file}: KOCOKAN={jumlah} -> GAGAL, tidak ditulis")
        total += 1
        continue

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(teks_baru)
    print(f"{nama_file}: blok dummy diganti {fun}()")
    total += jumlah

print("SELESAI" if total == 0 else f"ADA {total} MASALAH")
