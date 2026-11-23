# LKM 12 — Catatan Kuliah Cloud (Flutter + Cloud Firestore)

Aplikasi CRUD catatan dengan Cloud Firestore dan autentikasi anonim, dibuat mengikuti
LKM 12 (Flutter dan Cloud Firestore untuk CRUD). Kode `lib/main.dart` sama dengan
Lampiran A; ditambah satu blok opsional untuk mengarahkan SDK ke Firebase Emulator
saat demo lokal.

Identitas: Muhammad Ainul Yakhin / 240605110246

## Struktur data

```
users/{uid}/catatan/{idCatatan}
  judul      : String
  isi        : String
  createdAt  : Timestamp (server)
  updatedAt  : Timestamp (server)
```

## Menjalankan dengan Firebase Emulator (mode demo, tanpa akun Google)

```bash
npx firebase-tools emulators:start --project demo-lkm12 --only auth,firestore
flutter run -d web-server --web-port=5555 \
  --dart-define=USE_EMULATOR=true --dart-define=EMULATOR_HOST=127.0.0.1
```

Firebase Emulator membutuhkan Java 21 atau lebih baru. Jika menggunakan Edge,
pastikan emulator sudah menampilkan pesan `All emulators ready!` sebelum
menjalankan Flutter.

Untuk Android Emulator, jalankan tanpa `EMULATOR_HOST` agar aplikasi otomatis
menggunakan `10.0.2.2`. Untuk perangkat fisik, isi `EMULATOR_HOST` dengan alamat
IP komputer yang menjalankan Firebase Emulator.

Aturan keamanan yang dipakai ada di `firestore.rules` (hanya pemilik UID yang boleh
membaca/menulis). Emulator UI: http://127.0.0.1:4000 (Authentication dan Firestore).

## Menjalankan dengan proyek Firebase asli

1. Buat proyek di https://console.firebase.google.com (jangan pakai database produksi).
2. `dart pub global activate flutterfire_cli` lalu `flutterfire configure`
   (pilih platform Android). File `lib/firebase_options.dart` akan dibuat ulang
   dengan kredensial proyek Anda — jangan ditulis manual.
3. Aktifkan Authentication → Sign-in method → Anonymous.
4. Buat Firestore Database, lalu tempel isi `firestore.rules` di Firestore → Rules → Publish.
5. `flutter run` pada emulator/perangkat Android (tanpa `--dart-define` emulator).

## Hasil pengujian

Delapan skenario pada bagian F LKM lulus; bukti tangkapan layar ada di `screenshots/`.
