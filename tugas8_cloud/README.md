# LKM 12 — Catatan Kuliah Cloud (Flutter + Cloud Firestore)

Proyek praktikum **LKM 12: Flutter dan Cloud Firestore untuk CRUD**, dijalankan di
**Chrome (Flutter Web)**.

| Keterangan | Isi |
|---|---|
| Nama | Ryan Athallah Subekti |
| NIM | 240605110150 |
| Mata kuliah | Pemrograman Perangkat Bergerak (Mobile Programming) |
| Tugas | Pertemuan 12 / Tugas 12 |
| Proyek Firebase | `lkm12-20799` — Web app `tugas8-cloud-web`, database `(default)` di `asia-southeast2` |

Aplikasi Flutter yang menyimpan catatan di Cloud Firestore: autentikasi anonim untuk
memperoleh UID, CRUD lengkap, daftar real time, validasi isian, konfirmasi hapus, dan
penanganan kesalahan Firebase.

## Struktur data

```
users/{uid}/catatan/{idCatatan}
  judul      : String    (wajib, maks. 80 karakter)
  isi        : String    (wajib, maks. 500 karakter)
  createdAt  : Timestamp (FieldValue.serverTimestamp)
  updatedAt  : Timestamp (FieldValue.serverTimestamp)
```

UID menjadi nama dokumen induk sehingga setiap pengguna memiliki ruang data sendiri,
dan Security Rules menolak akses ke `users/{uid}` milik orang lain.

## Operasi CRUD di kode

| Operasi | Kode | Berkas |
|---|---|---|
| Create | `_catatan.add({...})` dengan `FieldValue.serverTimestamp()` | `lib/services/firestore_catatan_repository.dart` |
| Read | `_catatan.orderBy('createdAt', descending: true).snapshots()` | idem, dibaca `StreamBuilder` di `lib/screens/halaman_catatan.dart` |
| Update | `_catatan.doc(id).update({... 'updatedAt': FieldValue.serverTimestamp()})` | idem |
| Delete | `_catatan.doc(id).delete()` setelah dialog konfirmasi | idem + `lib/screens/halaman_catatan.dart` |

## Struktur proyek

```
lib/
├── main.dart                        # inisialisasi Firebase, tema
├── firebase_options.dart            # konfigurasi Firebase (dart-define / flutterfire)
├── konfigurasi.dart                 # penanda demo & emulator
├── models/catatan.dart              # model + validator judul/isi
├── services/
│   ├── catatan_repository.dart          # kontrak CRUD (dapat diganti fake saat uji)
│   └── firestore_catatan_repository.dart# implementasi users/{uid}/catatan
├── screens/
│   ├── gerbang_autentikasi.dart     # signInAnonymously() + petunjuk/error
│   └── halaman_catatan.dart         # daftar real time, tambah/ubah/hapus
├── utils/waktu.dart                 # format tanggal & jam updatedAt
└── widgets/form_catatan_dialog.dart # formulir tambah/ubah + validasi
firestore.rules                      # aturan keamanan (Langkah 6)
test/                                # unit + widget test
```

## Menjalankan di Chrome

### 1. Siapkan proyek Firebase

1. Buat proyek di <https://console.firebase.google.com> (jangan memakai database kampus).
2. Project settings → General → **Your apps** → pilih **Web** (`</>`), beri nama,
   lalu salin nilai konfigurasi: `apiKey`, `appId`, `projectId`,
   `messagingSenderId`.
3. Authentication → Sign-in method → **Anonymous** → Enable → Save.
4. Firestore Database → Create database (mode Production, region terdekat).
5. Firestore → Rules → tempel isi `firestore.rules` → **Publish**.

### 2. Hubungkan proyek ke aplikasi

Proyek ini **sudah terhubung** ke `lkm12-20799`; langkah di bawah hanya diperlukan
bila ingin memakai proyek Firebase lain.

**Cara A — FlutterFire CLI (disarankan, sesuai Langkah 3 LKM):**

```bash
dart pub global activate flutterfire_cli
flutterfire configure --platforms=web,android
```

Perintah ini menimpa `lib/firebase_options.dart` dengan kredensial proyek Anda.

**Cara B — tanpa CLI, lewat `--dart-define`:**

```bash
flutter run -d chrome \
  --dart-define=FIREBASE_API_KEY=... \
  --dart-define=FIREBASE_APP_ID=... \
  --dart-define=FIREBASE_PROJECT_ID=... \
  --dart-define=FIREBASE_MESSAGING_SENDER_ID=...
```

`FIREBASE_AUTH_DOMAIN` dan `FIREBASE_STORAGE_BUCKET` opsional (diturunkan dari
`projectId` bila tidak diisi). Untuk Android, tambahkan `FIREBASE_ANDROID_APP_ID`
bila berbeda.

### 3. Jalankan aplikasi

```bash
flutter pub get
flutter run -d chrome
```

**Cara cepat di Windows:** klik dua kali `jalankan.bat` di folder proyek. Skrip itu
menjalankan `flutter pub get` lalu `flutter run -d chrome` secara otomatis, dan
menahan jendela tetap terbuka bila terjadi error.

Bila konfigurasi masih demo (belum ada proyek asli), aplikasi menampilkan petunjuk
**"Konfigurasi Firebase belum diisi"** beserta langkah perbaikannya, bukan error
autentikasi yang membingungkan.

## Opsional: demo tanpa akun Firebase

Hanya untuk pengembangan lokal tanpa proyek cloud: jalankan Firebase Local Emulator
Suite lalu arahkan aplikasi ke sana.

```bash
npx firebase-tools emulators:start --project demo-tugas8-cloud --only auth,firestore
flutter run -d chrome --dart-define=USE_EMULATOR=true
```

Emulator UI: <http://127.0.0.1:4000> (Authentication dan Firestore).

## Security Rules

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid}/catatan/{idCatatan} {
      allow read, write: if request.auth != null
                         && request.auth.uid == uid;
    }
  }
}
```

`request.auth != null` menolak pengguna tanpa login, sedangkan
`request.auth.uid == uid` memastikan segmen `{uid}` pada path sama dengan UID pemilik
token. Jangan memakai `allow read, write: if true;` — API key tersedia di aplikasi klien,
sehingga seluruh database dapat dibaca, diubah, dan dihapus siapa pun.

## Pengujian

```bash
flutter analyze     # 0 error/warning
flutter test        # unit + widget test
```

| No. | Skenario LKM | Cakupan otomatis | Verifikasi manual di Chrome |
|---|---|---|---|
| 1 | Autentikasi anonim | `signInAnonymously()` di `gerbang_autentikasi.dart` | UID muncul di Authentication → Users |
| 2 | Create | test tambah catatan | Dokumen baru di `users/{uid}/catatan` |
| 3 | Read real time | test + `StreamBuilder` | Daftar tampil dan berubah tanpa reload |
| 4 | Restart aplikasi | `FirebaseAuth.currentUser` dipakai ulang | Catatan tetap terlihat setelah tab dibuka ulang |
| 5 | Update | test ubah catatan | `judul`/`isi` berubah, `updatedAt` diperbarui |
| 6 | Delete | test hapus + batal (konfirmasi) | Dokumen hilang dari console |
| 7 | Validasi input kosong | test validasi form | Tombol Simpan menolak isian kosong |
| 8 | UID lain / tanpa login | `firestore.rules` | Rules Simulator: UID_B dan tanpa auth ditolak |

Uji UI memakai `FakeCatatanRepository` agar dapat berjalan tanpa jaringan. Jalur
Firestore sebenarnya sudah diverifikasi di Chrome terhadap proyek `lkm12-20799`:
autentikasi anonim, create (timestamp server), update, dan delete berhasil; UID lain
serta permintaan tanpa login ditolak `403 PERMISSION_DENIED`.

## Catatan

- Akun anonim terikat pada instalasi/browser. Menghapus data situs atau berganti
  perangkat menghasilkan UID baru sehingga catatan lama tidak dapat diakses. Untuk
  aplikasi akademik produksi gunakan Email/Password atau Google Sign-In, lalu migrasikan
  dokumen ke UID baru saat penautan akun.
- Saat internet terputus, penulisan Firestore masuk antrean cache lokal sehingga UI dapat
  terlihat berhasil; keberhasilan sebenarnya dibuktikan oleh dokumen dan timestamp server
  yang muncul di console.
- Data pada proyek ini fiktif dan hanya untuk latihan.
