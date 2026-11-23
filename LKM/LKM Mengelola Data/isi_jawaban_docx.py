# -*- coding: utf-8 -*-
"""Isi semua soal LKM Mengelola Data ke salinan docx TERJAWAB.

Cara kerja:
- Salin docx asli menjadi ..._TERJAWAB.docx.
- Setiap paragraf pertanyaan dipetakan ke jawaban; paragraf titik-titik
  setelahnya diisi jawaban (format asli paragraf dipertahankan).
- Pasangan baris titik-titik kedua dihapus agar rapi.
- Kode jawaban bagian N ditulis ke paragraf '// Tuliskan jawaban di sini'.
- Tabel identitas diisi (Nama, NIM, Kelas, Tanggal).
"""
import re
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import docx
from docx.shared import Pt

SRC = "LKM/LKM Mengelola Data/LKM_Mengelola_Data_List_Koleksi_Flutter_Dart.docx"
DST = "LKM/LKM Mengelola Data/LKM_Mengelola_Data_List_Koleksi_Flutter_Dart_TERJAWAB.docx"

shutil.copyfile(SRC, DST)
d = docx.Document(DST)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip())


# ---------------------------------------------------------------- jawaban
ANSWERS = {
    # D. Praktikum Dasar
    "Tuliskan hasil keluaran program:":
        "[Ahmad, Budi, Citra, Dewi]",
    "Apa perbedaan mahasiswa[0] dengan mahasiswa.first?":
        "Keduanya mengembalikan elemen pertama, tetapi mahasiswa[0] mengakses "
        "lewat indeks (error RangeError jika list kosong), sedangkan "
        "mahasiswa.first adalah getter yang akan melempar StateError ketika "
        "list kosong. Untuk elemen pertama, penggunaan first lebih ekspresif.",
    "Prediksi output:":
        "[Ahmad, Budi, Citra, Citra, Dewi, Eka, Farhan] — add('Citra') "
        "menambah duplikat karena List boleh menyimpan elemen yang sama.",
    "Data apa yang berubah dan mengapa indeks yang digunakan adalah 1?":
        "Elemen kedua ('Budi') berubah menjadi 'Budi Santoso'. Indeks 1 "
        "dipakai karena indeks List dimulai dari 0, sehingga elemen kedua "
        "berada pada indeks 1.",
    "Cara iterasi mana yang paling mudah menurut Anda? Jelaskan alasannya.":
        "for-in paling mudah karena sintaksnya paling ringkas, tidak perlu "
        "mengelola indeks, dan aman dari kesalahan batas indeks "
        "(RangeError). forEach juga ringkas, namun for-in lebih fleksibel "
        "karena mendukung break dan continue.",
    "Jelaskan fungsi map():":
        "map() mentransformasikan setiap elemen collection menjadi nilai "
        "baru sesuai fungsi yang diberikan, lalu mengembalikan Iterable "
        "berisi hasil transformasi tersebut. Contoh di atas menghasilkan: "
        "[AHMAD, BUDI, ANDI, CITRA, ANISA].",

    # L. Pertanyaan Analisis
    "1. Apa perbedaan List, Set, dan Map?":
        "List menyimpan data berurutan berdasarkan indeks dan boleh "
        "duplikat. Set hanya menyimpan elemen unik tanpa urutan/indeks. "
        "Map menyimpan pasangan key-value, dan value diakses melalui key "
        "yang unik.",
    "2. Mengapa indeks List dimulai dari 0?":
        "Karena indeks merepresentasikan jarak (offset) elemen dari awal "
        "list; elemen pertama berjarak 0 posisi dari awal, sehingga alamat "
        "memori dihitung langsung: alamat_awal + indeks × ukuran_elemen.",
    "3. Apa fungsi add()?":
        "add() menambahkan satu elemen baru di akhir List sehingga panjang "
        "list bertambah satu.",
    "4. Apa perbedaan remove() dan removeAt()?":
        "remove(objek) menghapus kemunculan pertama objek tertentu, sedang "
        "removeAt(indeks) menghapus elemen berdasarkan posisi indeksnya dan "
        "mengembalikan elemen yang dihapus.",
    "5. Apa fungsi where()?":
        "where() memfilter elemen yang memenuhi kondisi (predicate) dan "
        "mengembalikan Iterable baru berisi elemen yang lolos seleksi.",
    "6. Apa fungsi map()?":
        "map() mentransformasikan setiap elemen menjadi nilai lain sesuai "
        "fungsi transformasi, menghasilkan collection baru dengan jumlah "
        "elemen yang sama.",
    "7. Apa kegunaan toList()?":
        "toList() mengubah Iterable lazily (hasil where()/map()) menjadi "
        "List sungguhan yang dapat diindeks, dihitung, dan disimpan.",
    "8. Mengapa aplikasi Flutter menggunakan setState() setelah data List berubah?":
        "Karena Flutter tidak memantau perubahan data secara otomatis. "
        "setState() menandai bahwa state berubah sehingga metode build() "
        "dipanggil ulang dan UI menampilkan data terbaru.",
    "9. Apa keuntungan menggunakan ListView.builder dibanding menuliskan widget secara manual?":
        "Item dibangun secara lazy hanya saat terlihat di layar sehingga "
        "hemat memori dan cepat untuk data besar; jumlah item juga "
        "mengikuti panjang list secara otomatis melalui itemCount.",
    "10. Mengapa model Mahasiswa lebih baik dibanding menggunakan banyak List<String> terpisah?":
        "Model mengikat seluruh atribut satu entitas dalam satu objek, "
        "sehingga data tidak mudah salah pasang antar-indeks, kode lebih "
        "rapi, type-safe, dan mudah dikembangkan (misal menambah semester "
        "atau IPK).",

    # M. Analisis Kesalahan Program
    "Apa yang terjadi?":
        "Program berhenti (crash) dan melempar exception "
        "'RangeError (index): Index out of range: index should be less "
        "than 2, but 5' karena mengakses indeks yang tidak ada.",
    "Mengapa hal tersebut terjadi?":
        "List hanya memiliki 2 elemen sehingga indeks yang valid hanyalah "
        "0 dan 1; indeks 5 berada di luar rentang tersebut.",
    "Bagaimana cara menghindarinya?":
        "Selalu periksa panjang list terlebih dahulu, misalnya "
        "if (index < mahasiswa.length), gunakan indeks maksimal "
        "mahasiswa.length - 1, atau akses data lewat iterasi for-in.",

    # U. Refleksi Mahasiswa
    "Konsep baru yang saya pahami:":
        "Konsep collection Dart (List, Set, Map), operasi where(), map(), "
        "sort(), fold(), model data List<Object>, ListView.builder yang "
        "membangun item secara lazy, serta hubungan setState() dengan "
        "pembangunan ulang widget.",
    "Bagian praktikum yang paling sulit:":
        "Memahami kapan dan mengapa UI diperbarui (peran setState()), serta "
        "menyusun alur pencarian, filter, dan sorting agar tidak saling "
        "menimpa hasil satu sama lain.",
    "Solusi yang saya lakukan:":
        "Bereksperimen langsung dengan hot reload, memisahkan logika ke "
        "satu getter _dataTampil dengan urutan search → filter → sort pada "
        "salinan list, dan membaca dokumentasi dart.dev serta api.flutter.dev.",
    "Fitur tambahan yang berhasil saya buat:":
        "Filter kategori IPK, lima opsi pengurutan (nama A-Z/Z-A, IPK "
        "tertinggi/terendah, semester), pencarian semester, dashboard "
        "statistik (jumlah mahasiswa, rata-rata IPK, jumlah IPK >= 3.50), "
        "aplikasi mata kuliah dengan filter SKS, dan inventory barang.",
    "Kesimpulan pembelajaran hari ini:":
        "List adalah fondasi pengelolaan data dinamis pada Flutter: data "
        "disimpan dalam List<Model>, dimanipulasi dengan operasi "
        "collection, dan setiap perubahan diakhiri setState() agar UI "
        "dibangun ulang. Pola ini menjadi dasar sebelum beralih ke "
        "database lokal, REST API, dan state management.",
}

CODE_N = (
    "var lulus = nilai.where((n) => n >= 80).toList();\n"
    "print(lulus);        // [80, 90, 95]\n"
    "print(lulus.length); // 3 -> jumlah data yang memenuhi kondisi"
)

QUESTION_KEYS = {norm(k): k for k in ANSWERS}


# ---------------------------------------------------------------- helpers
def set_text(p, text: str) -> None:
    """Ganti isi paragraf mempertahankan format run pertama."""
    for r in p.runs:
        r.text = ""
    if p.runs:
        p.runs[0].text = text
    else:
        p.add_run(text)


def set_code(p, code: str) -> None:
    """Tulis kode multi-baris dengan font Consolas."""
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run()
    for i, line in enumerate(code.split("\n")):
        if i:
            run.add_break()
        run.add_text(line)
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)


# ------------------------------------------------------- isi tabel identitas
IDENTITAS = {
    "Nama Mahasiswa": "Ryan Athallah Subekti",
    "NIM": "240605110150",
    "Kelas": "E",
    "Tanggal": "27 September 2026",
}
for tbl in d.tables:
    if not tbl.rows or len(tbl.columns) < 2:
        continue
    label = norm(tbl.rows[0].cells[0].text)
    if label in IDENTITAS and "NIM" in norm(tbl.rows[1].cells[0].text):
        for row in tbl.rows:
            lab = norm(row.cells[0].text)
            if lab in IDENTITAS:
                set_text(row.cells[1].paragraphs[0], IDENTITAS[lab])
        break

# ------------------------------------------------------------ isi jawaban
is_dots = lambda t: bool(t) and set(t) <= {"."}
filled, removed, pending, just_filled = [], [], None, False

for p in list(d.paragraphs):
    t = norm(p.text)
    if not t:
        continue
    if is_dots(t):
        if just_filled:               # hapus baris titik kedua
            p._element.getparent().remove(p._element)
            just_filled = False
            removed.append(t[:20])
        elif pending:                 # isi jawaban
            set_text(p, ANSWERS[pending])
            filled.append(pending)
            pending = None
            just_filled = True
        continue
    just_filled = False
    if t == "// Tuliskan jawaban di sini":
        set_code(p, CODE_N)
        filled.append("(N) kode problem solving")
        continue
    if pending is None and t in QUESTION_KEYS:
        pending = QUESTION_KEYS[t]

d.save(DST)

print(f"Jawaban diisi : {len(filled)}")
for k in filled:
    print("  +", k)
print(f"Baris titik dihapus: {len(removed)}")
missing = set(QUESTION_KEYS.values()) - set(filled)
if missing:
    print("BELUM TERISI:", missing)
else:
    print("Semua area jawaban terisi ✔")
