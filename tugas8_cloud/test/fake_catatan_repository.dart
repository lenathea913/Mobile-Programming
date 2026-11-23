import 'dart:async';

import 'package:tugas8_cloud/models/catatan.dart';
import 'package:tugas8_cloud/services/catatan_repository.dart';

/// Repository palsu untuk menguji UI tanpa Firebase.
class FakeCatatanRepository implements CatatanRepository {
  FakeCatatanRepository([List<Catatan> awal = const []]) : daftar = [...awal];

  final List<Catatan> daftar;
  final StreamController<List<Catatan>> _kendali =
      StreamController<List<Catatan>>.broadcast();
  int _nomor = 0;

  @override
  Stream<List<Catatan>> pantauCatatan() async* {
    yield List.of(daftar);
    yield* _kendali.stream;
  }

  void _umumkan() => _kendali.add(List.of(daftar));

  @override
  Future<void> tambah({required String judul, required String isi}) async {
    daftar.insert(
      0,
      Catatan(
        id: 'uji-${++_nomor}',
        judul: judul,
        isi: isi,
        createdAt: DateTime(2026, 11, 9, 8),
        updatedAt: DateTime(2026, 11, 9, 8),
      ),
    );
    _umumkan();
  }

  @override
  Future<void> ubah({
    required String id,
    required String judul,
    required String isi,
  }) async {
    final indeks = daftar.indexWhere((catatan) => catatan.id == id);
    if (indeks == -1) return;
    final lama = daftar[indeks];
    daftar[indeks] = Catatan(
      id: id,
      judul: judul,
      isi: isi,
      createdAt: lama.createdAt,
      updatedAt: DateTime(2026, 11, 9, 9),
    );
    _umumkan();
  }

  @override
  Future<void> hapus(String id) async {
    daftar.removeWhere((catatan) => catatan.id == id);
    _umumkan();
  }
}
