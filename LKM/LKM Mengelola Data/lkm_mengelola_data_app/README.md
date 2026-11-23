# LKM Mengelola Data — Aplikasi Flutter

Implementasi **Lembar Kerja Mahasiswa (LKM) "Mengelola Data List atau Koleksi dengan Flutter dan Dart Programming"** — Mata Kuliah Mobile Programming, Teknik Informatika.

## Struktur

- `lib/main.dart` — MaterialApp + navigasi bottom bar (4 tab)
- `lib/models/` — model data: `Mahasiswa`, `MataKuliah`, `Barang`
- `lib/pages/student_page.dart` — **Praktikum Utama (F) + Mini Project (O)**: CRUD mahasiswa (NIM, nama, prodi, semester, IPK), search, filter IPK (Semua / ≥ 3.50 / < 3.50), 5 opsi sorting, `ListView.builder`, dashboard (jumlah mahasiswa, rata-rata IPK, jumlah IPK ≥ 3.50)
- `lib/pages/matakuliah_page.dart` — **Tugas Praktikum Individu (J) + Challenge**: CRUD mata kuliah, pencarian, filter SKS (2/3/4/Semua), jumlah mata kuliah, total SKS, rata-rata SKS, sorting nama & SKS
- `lib/pages/inventory_page.dart` — **Tugas Pengayaan (K)**: inventory barang, nilai per barang (stok × harga) dan total persediaan
- `lib/pages/exploration_page.dart` — **Latihan Eksplorasi (I) + Problem Solving (N)**: operasi `List<int>` (length, max, min, rata-rata, where, sort)

## Konsep yang dicakup

Collection (List/Set/Map), model data `List<Object>`, operasi CRUD dengan `add`/`remove`/`setState`, iterasi `for-in`/`forEach`, filtering `where()`, transformasi `map()`, sorting `sort()`/`compareTo()`, `ListView.builder`, dan pencarian berdasarkan NIM/nama/prodi/semester.

## Menjalankan

```bash
flutter pub get
flutter run
```

## Verifikasi

```bash
flutter analyze
flutter test
```
