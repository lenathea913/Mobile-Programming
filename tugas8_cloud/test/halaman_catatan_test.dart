import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:tugas8_cloud/models/catatan.dart';
import 'package:tugas8_cloud/screens/halaman_catatan.dart';
import 'package:tugas8_cloud/services/catatan_repository.dart';

import 'fake_catatan_repository.dart';

Widget _aplikasiUji(CatatanRepository repository) {
  return MaterialApp(
    home: HalamanCatatan(uid: 'uid-uji', repository: repository),
  );
}

Catatan _contoh() {
  return Catatan(
    id: 'a1',
    judul: 'Pengantar Cloud',
    isi: 'Database cloud diakses melalui jaringan.',
    createdAt: DateTime(2026, 11, 9, 8),
    updatedAt: DateTime(2026, 11, 9, 8),
  );
}

void main() {
  testWidgets('keadaan kosong tampil saat belum ada catatan', (tester) async {
    await tester.pumpWidget(_aplikasiUji(FakeCatatanRepository()));
    await tester.pumpAndSettle();

    expect(find.text('Belum ada catatan. Tekan Tambah.'), findsOneWidget);
  });

  testWidgets('form menolak judul dan isi kosong', (tester) async {
    final repository = FakeCatatanRepository();
    await tester.pumpWidget(_aplikasiUji(repository));
    await tester.pumpAndSettle();

    await tester.tap(find.text('Tambah'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Simpan'));
    await tester.pumpAndSettle();

    expect(find.text('Judul wajib diisi'), findsOneWidget);
    expect(find.text('Isi catatan wajib diisi'), findsOneWidget);
    expect(repository.daftar, isEmpty);
  });

  testWidgets('menambah catatan menyimpan dan menampilkannya', (tester) async {
    final repository = FakeCatatanRepository();
    await tester.pumpWidget(_aplikasiUji(repository));
    await tester.pumpAndSettle();

    await tester.tap(find.text('Tambah'));
    await tester.pumpAndSettle();
    await tester.enterText(find.byType(TextFormField).at(0), 'Pengantar Cloud');
    await tester.enterText(
      find.byType(TextFormField).at(1),
      'Database cloud diakses melalui jaringan.',
    );
    await tester.tap(find.text('Simpan'));
    await tester.pumpAndSettle();

    expect(repository.daftar, hasLength(1));
    expect(repository.daftar.single.judul, 'Pengantar Cloud');
    expect(find.text('Pengantar Cloud'), findsOneWidget);
    expect(find.text('Catatan berhasil ditambahkan'), findsOneWidget);
  });

  testWidgets('mengubah catatan memperbarui judul dan isi', (tester) async {
    final repository = FakeCatatanRepository([_contoh()]);
    await tester.pumpWidget(_aplikasiUji(repository));
    await tester.pumpAndSettle();

    await tester.tap(find.byTooltip('Ubah'));
    await tester.pumpAndSettle();

    expect(find.text('Ubah Catatan'), findsOneWidget);
    await tester.enterText(find.byType(TextFormField).at(0), 'Cloud Dasar');
    await tester.enterText(
      find.byType(TextFormField).at(1),
      'Isi catatan yang sudah diperbarui.',
    );
    await tester.tap(find.text('Simpan'));
    await tester.pumpAndSettle();

    expect(repository.daftar.single.judul, 'Cloud Dasar');
    expect(repository.daftar.single.isi, 'Isi catatan yang sudah diperbarui.');
    expect(find.text('Cloud Dasar'), findsOneWidget);
    expect(find.text('Catatan berhasil diubah'), findsOneWidget);
  });

  testWidgets('hapus dibatalkan tidak mengubah data', (tester) async {
    final repository = FakeCatatanRepository([_contoh()]);
    await tester.pumpWidget(_aplikasiUji(repository));
    await tester.pumpAndSettle();

    await tester.tap(find.byTooltip('Hapus'));
    await tester.pumpAndSettle();
    expect(find.text('Hapus Catatan'), findsOneWidget);

    await tester.tap(find.text('Batal'));
    await tester.pumpAndSettle();

    expect(repository.daftar, hasLength(1));
    expect(find.text('Pengantar Cloud'), findsOneWidget);
  });

  testWidgets('hapus setelah konfirmasi menghilangkan catatan', (tester) async {
    final repository = FakeCatatanRepository([_contoh()]);
    await tester.pumpWidget(_aplikasiUji(repository));
    await tester.pumpAndSettle();

    await tester.tap(find.byTooltip('Hapus'));
    await tester.pumpAndSettle();
    await tester.tap(find.widgetWithText(FilledButton, 'Hapus'));
    await tester.pumpAndSettle();

    expect(repository.daftar, isEmpty);
    expect(find.text('Belum ada catatan. Tekan Tambah.'), findsOneWidget);
    expect(find.text('Catatan berhasil dihapus'), findsOneWidget);
  });
}
