import '../models/catatan.dart';

/// Operasi Create, Read, Update, dan Delete pada koleksi catatan.
abstract class CatatanRepository {
  /// Read real time: stream daftar catatan milik pengguna.
  Stream<List<Catatan>> pantauCatatan();

  /// Create.
  Future<void> tambah({required String judul, required String isi});

  /// Update.
  Future<void> ubah({
    required String id,
    required String judul,
    required String isi,
  });

  /// Delete.
  Future<void> hapus(String id);
}
