# -*- coding: utf-8 -*-
"""Isi LKM 12 + lampiran tangkapan layar demo (mulai dari file LKM asli)."""
import os
import shutil
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.text.paragraph import Paragraph
from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # folder LKM 12
SRC = os.path.join(BASE, "LKM_12_Flutter_Firebase_Cloud_Firestore (1).docx")
DST = os.path.join(BASE, "LKM_12_Flutter_Firebase_Cloud_Firestore_Muhammad_Ainul_Yakhin.docx")
SHOT_DIR = os.path.join(BASE, "lkm_12", "screenshots")

NAMA = "Muhammad Ainul Yakhin / 240605110246 / Semester 5"
UID_A = "s82meHU4IBEydrMRH1eF90C8pAgy"
UID_B = "NYOD4xLBgNOVLYinsbn9NJmHlpDX"

# ---- Tabel F: bukti/aktual diperjelas (langkah -> hasil -> bukti) ----
BUKTI = {
    1: ("Langkah: aplikasi dijalankan; signInAnonymously() dipanggil otomatis sebelum halaman catatan dibuka. "
        "Hasil: tidak muncul layar \u201cAutentikasi gagal\u201d, halaman catatan langsung terbuka. "
        "Bukti: Authentication \u2192 Users menampilkan akun anonim dengan UID " + UID_A +
        " (dibuat 11/8/2026, provider anonymous) \u2014 Gambar 1."),
    2: ("Langkah: tombol Tambah \u2192 isi Judul \u201cPengantar Cloud\u201d dan Isi catatan \u2192 Simpan (diulang 3 kali). "
        "Hasil: snackbar \u201cCatatan berhasil ditambahkan\u201d dan kartu baru langsung muncul di daftar. "
        "Bukti: dokumen O6wvSBJYkVQiA60xRAW1 tersimpan di users/" + UID_A + "/catatan dengan field judul, isi, "
        "createdAt, dan updatedAt (Timestamp server) \u2014 Gambar 3, 4, dan 5."),
    3: ("Langkah: tiga catatan ditambahkan berurutan tanpa menekan refresh. "
        "Hasil: daftar bertambah seketika dan urut createdAt menurun (terbaru di atas); perubahan dari server "
        "langsung terkirim ke UI melalui snapshots(). "
        "Bukti: 3 kartu tampil bersamaan \u2014 Gambar 3; emulator mencatat request LIST yang diizinkan \u2014 Gambar 11."),
    4: ("Langkah: halaman dimuat ulang penuh (setara menutup lalu membuka kembali aplikasi). "
        "Hasil: ketiga catatan tetap tampil dengan UID sesi yang sama, tanpa perlu input ulang. "
        "Bukti: isi dan urutan kartu identik dengan sebelum restart \u2014 Gambar 6."),
    5: ("Langkah: ikon pensil pada \u201cPengantar Cloud\u201d \u2192 dialog Ubah Catatan terbuka dengan isi lama \u2192 isi diubah "
        "\u2192 Simpan. Hasil: snackbar \u201cCatatan berhasil diubah\u201d dan teks kartu langsung berubah. "
        "Bukti: updatedAt berubah 10:33:50 \u2192 10:47:17 sedangkan createdAt tetap 10:33:50; emulator mencatat request "
        "UPDATE \u2014 Gambar 7 dan 8."),
    6: ("Langkah: ikon tong sampah pada \u201cSecurity Rules\u201d \u2192 muncul dialog \u201cYakin ingin menghapus catatan ini?\u201d "
        "\u2192 Hapus. Hasil: snackbar \u201cCatatan berhasil dihapus\u201d dan kartu hilang dari daftar. "
        "Bukti: dokumen 8aROMn8K5cp6iadGQvtU tidak ada lagi di Firestore, jumlah dokumen 3 \u2192 2, emulator mencatat "
        "request DELETE \u2014 Gambar 9 dan 10."),
    7: ("Langkah: tombol Tambah \u2192 langsung tekan Simpan tanpa mengisi judul maupun isi. "
        "Hasil: penyimpanan ditolak; muncul pesan \u201cJudul wajib diisi\u201d dan \u201cIsi catatan wajib diisi\u201d, dialog tetap "
        "terbuka, dan tidak ada dokumen baru. "
        "Bukti: jumlah dokumen di Firestore tidak bertambah \u2014 Gambar 2."),
    8: ("Langkah: UID_B (" + UID_B + ") mencoba GET dan CREATE pada path " + UID_A + ", lalu percobaan yang sama tanpa "
        "token autentikasi. Hasil: ketiga permintaan ditolak 403 PERMISSION_DENIED \u201cfalse for get/create @ L5\u201d; "
        "aplikasi dengan UID baru hanya melihat ruang datanya sendiri yang masih kosong. "
        "Bukti: baris merah (remove_circle) pada Firestore \u2192 Requests pukul 17:48:39 \u2014 Gambar 11 dan 12."),
}

JAWABAN = {
    "Jelaskan perbedaan penyimpanan lokal": (
        "Penyimpanan lokal menaruh data di perangkat (berkas/SQLite) sehingga tetap dapat dibaca-tulis tanpa jaringan, "
        "tetapi data hanya ada di perangkat itu dan tidak otomatis sinkron. Penyimpanan cloud (Cloud Firestore) menyimpan data "
        "di server penyedia layanan sehingga perangkat harus terhubung internet; setiap perubahan langsung disebarkan ke perangkat "
        "lain melalui stream snapshots() \u2014 pada uji ini daftar berubah tanpa memuat ulang halaman. Pengelolaan akses: data lokal "
        "dilindungi sandi/izin sistem operasi perangkat dan tidak punya aturan terpusat, sedangkan data cloud diatur Firebase "
        "Authentication + Security Rules (pada uji ini UID lain dan pengguna tanpa login ditolak dengan PERMISSION_DENIED)."
    ),
    "Gambarkan hierarki collection": (
        "Hierarki: koleksi users \u2192 dokumen users/{uid} (hanya wadah, tanpa field) \u2192 subkoleksi catatan \u2192 dokumen "
        "catatan/{idCatatan} dengan ID otomatis 20 karakter (mis. O6wvSBJYkVQiA60xRAW1) \u2192 field judul (String), isi (String), "
        "createdAt (Timestamp), dan updatedAt (Timestamp). UID adalah identitas pengguna hasil signInAnonymously(); UID dipakai "
        "sebagai nama dokumen induk sehingga tiap pengguna punya ruang data sendiri, dan Security Rules memeriksa "
        "request.auth.uid == uid agar hanya pemilik yang boleh membaca/menulis. Pada uji ini UID = " + UID_A + "."
    ),
    "Sebutkan baris perintah": (
        "Create: await _catatan.add({'judul': judul, 'isi': isi, 'createdAt': FieldValue.serverTimestamp(), 'updatedAt': "
        "FieldValue.serverTimestamp()}). Read: stream _catatan.orderBy('createdAt', descending: true).snapshots() yang dibaca "
        "StreamBuilder, dengan path FirebaseFirestore.instance.collection('users').doc(widget.uid).collection('catatan'). "
        "Update: await dokumen.reference.update({'judul': judul, 'isi': isi, 'updatedAt': FieldValue.serverTimestamp()}). "
        "Delete: await dokumen.reference.delete(). Pendukung: flutter pub add firebase_core firebase_auth cloud_firestore, "
        "flutterfire configure, serta Publish pada Firestore \u2192 Rules."
    ),
    "Mengapa snapshots() digunakan": (
        "snapshots() menghasilkan Stream yang mengirim data awal lalu setiap perubahan dari server (tambah/ubah/hapus), sehingga "
        "daftar pada StreamBuilder ikut berubah tanpa setState atau memuat ulang halaman \u2014 pada uji ini catatan baru langsung "
        "muncul dan catatan yang dihapus langsung hilang. get() hanya membaca satu kali (Future) dan bersifat statis: walaupun data "
        "di server berubah, UI tidak tahu sampai dibaca ulang, sehingga lebih cocok untuk data sekali tampil seperti halaman detail. "
        "snapshots() juga memakai cache lokal sehingga tampilan tetap ada saat koneksi lambat, dengan konsekuensi jumlah pembacaan "
        "dan biaya lebih besar bila daftar sering berubah."
    ),
    "Jelaskan risiko aturan": (
        "allow read, write: if true; membuka seluruh dokumen bagi siapa pun yang memegang konfigurasi proyek (API key tersedia di "
        "aplikasi klien), termasuk penulisan dan penghapusan massal, serta berpotensi menghabiskan kuota/biaya. Ekspresi "
        "request.auth.uid == uid berarti permintaan hanya diizinkan bila pengguna terautentikasi (request.auth != null) dan UID pada "
        "token sama dengan segmen {uid} pada path. Uji membuktikan UID_B (" + UID_B + ") yang membaca dan menulis path UID_A "
        "ditolak 403 PERMISSION_DENIED \u201cfalse for get/create @ L5\u201d, dan permintaan tanpa autentikasi juga 403."
    ),
    "Apa akibatnya jika internet terputus": (
        "SDK Firestore memakai cache lokal, sehingga penulisan masuk antrean lokal dan UI dapat terlihat seolah berhasil, tetapi "
        "Future add()/update() belum tentu selesai dan dokumen belum ada di server. Bila aplikasi ditutup atau data aplikasi "
        "dihapus sebelum sinkron, penulisan bisa hilang; bila koneksi pulih, antrean dikirim ulang. Karena itu keberhasilan harus "
        "dipastikan dari sisi server \u2014 dokumen muncul di console dengan createdAt/updatedAt dari server \u2014 bukan hanya dari "
        "tampilan lokal. Pada uji ini catatan baru dinyatakan berhasil setelah dokumennya tampil di Firestore beserta kedua timestamp."
    ),
    "Mengapa data anonim kurang tepat": (
        "Akun anonim terikat pada instalasi/aplikasi: menghapus data aplikasi atau berganti perangkat menghasilkan UID baru sehingga "
        "catatan lama tidak dapat diakses lagi, tidak ada verifikasi identitas, akun tidak dapat dipulihkan, dan pelaku "
        "penyalahgunaan tidak dapat ditelusuri. Untuk aplikasi akademik produksi sebaiknya memakai akun permanen seperti "
        "Email/Password atau Google Sign-In (Firebase Authentication), lalu kepemilikan catatan dipindahkan dengan menulis ulang "
        "dokumen dari users/{uidLama} ke users/{uidBaru} saat migrasi/penautan akun, dan peran dosen/mahasiswa dibedakan memakai "
        "Custom Claims pada Security Rules."
    ),
    "Lampirkan hasil delapan pengujian": (
        "Seluruh delapan skenario pada tabel F berhasil. Tangkapan layar bukti dikumpulkan pada Lampiran C (Gambar 1\u201312) dan "
        "salinan berkasnya ada di folder screenshots proyek lkm_12. Dua kendala yang ditemukan: (1) perintah flutterfire tidak "
        "dikenali karena folder Pub Cache belum ada di PATH \u2014 diatasi dengan menambahkan %LOCALAPPDATA%\\Pub\\Cache\\bin lalu "
        "membuka ulang terminal; (2) sempat muncul permission-denied saat UID pada path tidak sama dengan UID sesi \u2014 diatasi "
        "dengan memastikan path users/{uid}/catatan selalu diambil dari FirebaseAuth.instance.currentUser!.uid dan aturan sudah "
        "dipublikasikan."
    ),
    "Pertanyaan refleksi:": (
        "Pemeriksaan di Flutter (validator TextFormField) hanya menjaga kenyamanan pengguna dan mencegah isian tidak lengkap dari "
        "aplikasi yang kita tulis; pemeriksaan ini dapat dilewati karena aplikasi klien dapat dimodifikasi atau API dipanggil "
        "langsung. Security Rules dijalankan di server sebelum data ditulis, sehingga tetap berlaku walaupun klien dipalsukan: "
        "Rules dapat membatasi tipe dan panjang judul, membatasi field yang boleh diubah (mis. createdAt tidak boleh diubah), serta "
        "memastikan uid cocok. Keduanya diperlukan \u2014 validasi klien untuk umpan balik cepat, validasi server untuk keamanan dan "
        "integritas data."
    ),
}

# ---- Lampiran tangkapan layar: (file, judul, keterangan, lebar cm) ----
GAMBAR = [
    ("11_authentication_uid.png", "Autentikasi anonim",
     "Authentication \u2192 Users: akun anonim dibuat otomatis; kolom User UID menampilkan " + UID_A +
     " (pemilik catatan) dan " + UID_B + " (pengguna kedua untuk uji aturan).", 15.5),
    ("01_validasi_input_kosong.png", "Validasi input kosong",
     "Form Tambah Catatan menolak penyimpanan: \u201cJudul wajib diisi\u201d dan \u201cIsi catatan wajib diisi\u201d, dialog tetap terbuka.", 7.2),
    ("02_daftar_tiga_catatan.png", "Create dan Read real time",
     "Tiga catatan uji tersimpan dan langsung tampil berurutan createdAt menurun tanpa refresh.", 7.2),
    ("10_dokumen_firestore_field.png", "Field dokumen hasil Create",
     "Dokumen O6wvSBJYkVQiA60xRAW1 berisi createdAt (timestamp), isi (string), judul (string), dan updatedAt (timestamp).", 15.5),
    ("09_firestore_data.png", "Struktur koleksi",
     "Hierarki users \u2192 " + UID_A + " \u2192 catatan berisi dokumen EYhzCPQyeLAD7QW9UR6j dan O6wvSBJYkVQiA60xRAW1.", 15.5),
    ("04_data_tetap_setelah_restart.png", "Restart aplikasi",
     "Setelah halaman dimuat ulang, ketiga catatan tetap terbaca dengan UID sesi yang sama.", 7.2),
    ("05_form_ubah_catatan.png", "Update \u2013 form terisi data lama",
     "Dialog Ubah Catatan terbuka dengan judul dan isi sebelumnya (15/80 dan 70/500 karakter) siap diubah.", 7.2),
    ("06_ubah_berhasil.png", "Update \u2013 hasil",
     "Snackbar \u201cCatatan berhasil diubah\u201d dan isi kartu sudah memuat versi baru; updatedAt bergerak 10:33:50 \u2192 10:47:17.", 7.2),
    ("07_konfirmasi_hapus.png", "Delete \u2013 konfirmasi",
     "Dialog konfirmasi \u201cYakin ingin menghapus catatan ini?\u201d muncul sebelum data dihapus.", 7.2),
    ("08_setelah_hapus.png", "Delete \u2013 hasil",
     "Dokumen \u201cSecurity Rules\u201d hilang; jumlah catatan berkurang dari 3 menjadi 2.", 7.2),
    ("12_requests_allowed_denied.png", "Keamanan \u2013 izin dan penolakan",
     "Firestore \u2192 Requests: CREATE/UPDATE/DELETE/LIST milik UID pemilik diizinkan (centang hijau), sedangkan GET dan CREATE "
     "UID lain serta tanpa autentikasi ditolak pukul 17:48:39 (tanda merah).", 15.5),
    ("13_uid_lain_ruang_data_terpisah.png", "Keamanan \u2013 UID lain",
     "Sesi anonim baru membuka aplikasi hanya melihat \u201cBelum ada catatan\u201d; catatan UID pertama tidak terlihat.", 9.5),
]


def set_text(paragraph, text):
    runs = paragraph.runs
    if not runs:
        paragraph.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._element.getparent().remove(r._element)


shutil.copyfile(SRC, DST)
doc = docx.Document(DST)

# 1. Identitas
set_text(doc.tables[0].rows[7].cells[1].paragraphs[0], NAMA)

# 2. Tabel F
tabel_f = doc.tables[4]
for no, teks in BUKTI.items():
    set_text(tabel_f.rows[no].cells[3].paragraphs[0], teks)

# 3. ID proyek + jumlah data + platform
for p in doc.paragraphs:
    if p.text.startswith("ID proyek Firebase:"):
        set_text(p, "ID proyek Firebase: demo-lkm12 (Firebase Local Emulator Suite, mode demo lokal)")
    elif p.text.startswith("Jumlah data sebelum uji hapus:"):
        set_text(
            p,
            "Jumlah data sebelum uji hapus: 3    Sesudah uji hapus: 2    "
            "Platform uji: Chrome (Flutter Web) + Firebase Emulator",
        )

# 4. Jawaban G + refleksi
targets = []
for p in doc.paragraphs:
    for kunci, jawaban in JAWABAN.items():
        if p.text.strip().startswith(kunci):
            targets.append((p, jawaban))
            break

for p, jawaban in targets:
    baru = OxmlElement("w:p")
    p._p.addnext(baru)
    jawab = Paragraph(baru, p._parent)
    jawab.style = doc.styles["Normal"]
    jawab.add_run("Jawaban: " + jawaban)
    fmt = jawab.paragraph_format
    fmt.left_indent = Cm(0.75)
    fmt.space_before = Pt(2)
    fmt.space_after = Pt(6)

# 5. Lampiran C: tangkapan layar per fitur
section = doc.sections[0]
usable_cm = (section.page_width - section.left_margin - section.right_margin) / 360000.0

judul = doc.add_paragraph("Lampiran C  Tangkapan layar demo per fitur", style="Heading 1")
judul.paragraph_format.page_break_before = True

intro = doc.add_paragraph(
    "Tangkapan layar berikut diambil dari demo aplikasi \u201cCatatan Kuliah Cloud\u201d (proyek lkm_12) yang dijalankan "
    "pada 8 November 2026 dengan Flutter serta Firebase Local Emulator Suite (project demo-lkm12, Authentication dan "
    "Firestore). Setiap gambar mewakili satu fitur atau satu skenario pengujian pada bagian F."
)
intro.paragraph_format.space_after = Pt(10)

max_tall = (section.page_height - section.top_margin - section.bottom_margin) / 360000.0 - 2.5

for i, (berkas, judul_gambar, ket, _lebar) in enumerate(GAMBAR, start=1):
    cap = doc.add_paragraph()
    r1 = cap.add_run("Gambar %d. %s. " % (i, judul_gambar))
    r1.bold = True
    cap.add_run(ket)
    cap.paragraph_format.space_before = Pt(10)
    cap.paragraph_format.space_after = Pt(4)
    cap.paragraph_format.keep_with_next = True

    path = os.path.join(SHOT_DIR, berkas)
    w_px, h_px = Image.open(path).size
    if w_px >= h_px:  # tangkapan layar console (landscape)
        lebar = min(usable_cm, max_tall * w_px / h_px)
    else:  # tangkapan layar aplikasi (portrait)
        lebar = min(7.6, usable_cm, max_tall * w_px / h_px)
    doc.add_picture(path, width=Cm(lebar))
    pic = doc.paragraphs[-1]
    pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pic.paragraph_format.space_after = Pt(8)

doc.save(DST)
print("tersimpan:", DST)
print("jawaban:", len(targets), "| gambar:", len(GAMBAR))
print("lebar area teks (cm):", round(usable_cm, 2))
