import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:tugas8_cloud/models/catatan.dart';
import 'package:tugas8_cloud/utils/waktu.dart';

void main() {
  group('validasi formulir', () {
    test('judul kosong ditolak', () {
      expect(Catatan.validasiJudul('   '), 'Judul wajib diisi');
      expect(Catatan.validasiJudul(null), 'Judul wajib diisi');
    });

    test('judul wajar diterima', () {
      expect(Catatan.validasiJudul('Pengantar Cloud'), isNull);
    });

    test('judul lebih dari 80 karakter ditolak', () {
      final hasil = Catatan.validasiJudul('a' * (Catatan.batasJudul + 1));
      expect(hasil, 'Judul maksimal 80 karakter');
    });

    test('isi kosong ditolak', () {
      expect(Catatan.validasiIsi(''), 'Isi catatan wajib diisi');
    });

    test('isi lebih dari 500 karakter ditolak', () {
      final hasil = Catatan.validasiIsi('a' * (Catatan.batasIsi + 1));
      expect(hasil, 'Isi catatan maksimal 500 karakter');
    });

    test('isi wajar diterima', () {
      expect(
        Catatan.validasiIsi('Catatan disimpan di subkoleksi pengguna.'),
        isNull,
      );
    });
  });

  group('pemetaan dokumen Firestore', () {
    test('membaca judul, isi, createdAt, dan updatedAt', () {
      final dibuat = DateTime(2026, 11, 9, 8);
      final diubah = DateTime(2026, 11, 9, 9, 30);
      final catatan = Catatan.dariPeta('abc123', {
        'judul': 'Pengantar Cloud',
        'isi': 'Database cloud diakses melalui jaringan.',
        'createdAt': Timestamp.fromDate(dibuat),
        'updatedAt': Timestamp.fromDate(diubah),
      });

      expect(catatan.id, 'abc123');
      expect(catatan.judul, 'Pengantar Cloud');
      expect(catatan.isi, 'Database cloud diakses melalui jaringan.');
      expect(
        catatan.createdAt?.millisecondsSinceEpoch,
        dibuat.millisecondsSinceEpoch,
      );
      expect(
        catatan.updatedAt?.millisecondsSinceEpoch,
        diubah.millisecondsSinceEpoch,
      );
    });

    test('field yang belum tersedia memakai nilai aman', () {
      final catatan = Catatan.dariPeta('abc123', const {});

      expect(catatan.judul, '(tanpa judul)');
      expect(catatan.isi, isEmpty);
      expect(catatan.createdAt, isNull);
      expect(catatan.updatedAt, isNull);
    });
  });

  group('format waktu', () {
    test('timestamp server yang belum tiba', () {
      expect(formatWaktu(null), 'menunggu server');
    });

    test('tanggal dan jam dua digit', () {
      expect(formatWaktu(DateTime(2026, 11, 9, 8, 5)), '09 Nov 2026 08:05');
    });
  });
}
