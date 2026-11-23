import 'package:cloud_firestore/cloud_firestore.dart';

/// Satu dokumen pada `users/{uid}/catatan/{idCatatan}`.
class Catatan {
  const Catatan({
    required this.id,
    required this.judul,
    required this.isi,
    this.createdAt,
    this.updatedAt,
  });

  static const int batasJudul = 80;
  static const int batasIsi = 500;

  final String id;
  final String judul;
  final String isi;
  final DateTime? createdAt;
  final DateTime? updatedAt;

  factory Catatan.dariDokumen(
    QueryDocumentSnapshot<Map<String, dynamic>> dokumen,
  ) {
    return Catatan.dariPeta(dokumen.id, dokumen.data());
  }

  factory Catatan.dariPeta(String id, Map<String, dynamic> data) {
    return Catatan(
      id: id,
      judul: (data['judul'] as String?) ?? '(tanpa judul)',
      isi: (data['isi'] as String?) ?? '',
      createdAt: _keWaktu(data['createdAt']),
      updatedAt: _keWaktu(data['updatedAt']),
    );
  }

  static DateTime? _keWaktu(Object? nilai) {
    if (nilai is Timestamp) return nilai.toDate();
    if (nilai is DateTime) return nilai;
    return null;
  }

  static String? validasiJudul(String? nilai) {
    final teks = nilai?.trim() ?? '';
    if (teks.isEmpty) return 'Judul wajib diisi';
    if (teks.length > batasJudul) {
      return 'Judul maksimal $batasJudul karakter';
    }
    return null;
  }

  static String? validasiIsi(String? nilai) {
    final teks = nilai?.trim() ?? '';
    if (teks.isEmpty) return 'Isi catatan wajib diisi';
    if (teks.length > batasIsi) {
      return 'Isi catatan maksimal $batasIsi karakter';
    }
    return null;
  }
}
