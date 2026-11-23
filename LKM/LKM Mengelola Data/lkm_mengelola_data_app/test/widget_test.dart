// Test widget untuk aplikasi LKM Mengelola Data.
//
// Memverifikasi alur dasar: dashboard mahasiswa, operasi CRUD lewat
// dialog, filter IPK, serta tab Mata Kuliah (jumlah, total SKS, rata-rata).
//
// Viewport diperbesar agar seluruh item ListView berada dalam layar
// (default test surface 800x600 memotong daftar panjang).

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:lkm_mengelola_data_app/main.dart';

void main() {
  Future<void> pumpApp(WidgetTester tester) async {
    tester.view.physicalSize = const Size(1080, 1920);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const LkmMengelolaDataApp());
  }

  testWidgets('Menampilkan dashboard mahasiswa dari List', (tester) async {
    await pumpApp(tester);

    // Data awal tampil di ListView.
    expect(find.text('Ryan Athallah Subekti'), findsOneWidget);
    expect(find.text('Ahmad Fauzi'), findsOneWidget);

    // Dashboard mini project: jumlah mahasiswa, rata-rata IPK, jumlah IPK >= 3.50.
    expect(find.text('Total Mahasiswa'), findsOneWidget);
    expect(find.text('Rata-rata IPK'), findsOneWidget);
    expect(find.text('3.60'), findsOneWidget);
    expect(find.text('3'), findsOneWidget); // jumlah IPK >= 3.50
  });

  testWidgets('Create: menambah mahasiswa baru lewat form dialog',
      (tester) async {
    await pumpApp(tester);

    await tester.tap(find.text('Tambah Mahasiswa'));
    await tester.pumpAndSettle();

    await tester.enterText(
      find.widgetWithText(TextField, 'NIM'),
      '23010999',
    );
    await tester.enterText(
      find.widgetWithText(TextField, 'Nama Lengkap'),
      'Zaki Pratama',
    );
    await tester.enterText(
      find.widgetWithText(TextField, 'Semester'),
      '2',
    );
    await tester.enterText(
      find.widgetWithText(TextField, 'IPK (cth: 3.75)'),
      '2.90',
    );

    await tester.tap(find.widgetWithText(FilledButton, 'Simpan'));
    await tester.pumpAndSettle();

    expect(find.text('Zaki Pratama'), findsOneWidget);
    // Jumlah mahasiswa bertambah dari 5 menjadi 6.
    expect(find.text('6'), findsOneWidget);
  });

  testWidgets('Update: mengubah IPK mahasiswa lewat form dialog',
      (tester) async {
    await pumpApp(tester);

    // Edit data Budi Santoso.
    await tester.tap(
      find.descendant(
        of: find.widgetWithText(Card, 'Budi Santoso'),
        matching: find.byIcon(Icons.edit),
      ),
    );
    await tester.pumpAndSettle();

    await tester.enterText(
      find.widgetWithText(TextField, 'IPK (cth: 3.75)'),
      '3.80',
    );
    await tester.tap(find.widgetWithText(FilledButton, 'Update'));
    await tester.pumpAndSettle();

    // Rata-rata IPK berubah: (3.85+3.65+3.80+3.90+3.40)/5 = 3.72.
    expect(find.text('3.72'), findsOneWidget);
  });

  testWidgets('Delete: konfirmasi lalu menghapus mahasiswa', (tester) async {
    await pumpApp(tester);

    await tester.tap(
      find.descendant(
        of: find.widgetWithText(Card, 'Budi Santoso'),
        matching: find.byIcon(Icons.delete),
      ),
    );
    await tester.pumpAndSettle();

    await tester.tap(find.widgetWithText(FilledButton, 'Hapus'));
    await tester.pumpAndSettle();

    expect(find.text('Budi Santoso'), findsNothing);
    // Jumlah mahasiswa berkurang dari 5 menjadi 4.
    expect(find.text('4'), findsOneWidget);
  });

  testWidgets('Search: mencari mahasiswa berdasarkan nama', (tester) async {
    await pumpApp(tester);

    await tester.enterText(find.byType(TextField).first, 'citra');
    await tester.pumpAndSettle();

    expect(find.text('Citra Lestari'), findsOneWidget);
    expect(find.text('Ahmad Fauzi'), findsNothing);
  });

  testWidgets('Filter IPK: hanya mahasiswa berprestasi yang tampil',
      (tester) async {
    await pumpApp(tester);

    // "IPK ≥ 3.50" juga muncul sebagai label kartu statistik, jadi target
    // tap-nya adalah ChoiceChip-nya, bukan sembarang Text.
    await tester.tap(find.widgetWithText(ChoiceChip, 'IPK ≥ 3.50'));
    await tester.pumpAndSettle();

    expect(find.text('Ahmad Fauzi'), findsOneWidget);
    expect(find.text('Budi Santoso'), findsNothing); // IPK 3.20
  });

  testWidgets('Tab Mata Kuliah menampilkan jumlah, total SKS, dan rata-rata',
      (tester) async {
    await pumpApp(tester);

    await tester.tap(find.text('Mata Kuliah'));
    await tester.pumpAndSettle();

    expect(find.text('IF101 - Pemrograman Mobile'), findsOneWidget);
    expect(find.text('Jumlah Matkul'), findsOneWidget);
    expect(find.text('5'), findsOneWidget); // jumlah mata kuliah
    expect(find.text('15 SKS'), findsOneWidget); // total SKS
    expect(find.text('3.0'), findsOneWidget); // rata-rata SKS
  });

  testWidgets('Tab Eksplorasi menampilkan hasil operasi collection',
      (tester) async {
    await pumpApp(tester);

    await tester.tap(find.text('Eksplorasi'));
    await tester.pumpAndSettle();

    expect(find.text('1. Jumlah Data (length)'), findsOneWidget);
    expect(find.text('2. Nilai Tertinggi (reduce max)'), findsOneWidget);
    expect(find.text('[80, 90, 85, 95]'), findsOneWidget); // where >= 80
    expect(find.text('[95, 90, 85, 80, 75, 70, 65]'), findsOneWidget); // sort desc
  });
}
