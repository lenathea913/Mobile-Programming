import 'package:cloud_firestore/cloud_firestore.dart';

import '../models/catatan.dart';
import 'catatan_repository.dart';

/// Implementasi [CatatanRepository] pada Cloud Firestore.
///
/// Struktur data: `users/{uid}/catatan/{idCatatan}`.
class FirestoreCatatanRepository implements CatatanRepository {
  FirestoreCatatanRepository({required this.uid, FirebaseFirestore? firestore})
    : _firestore = firestore ?? FirebaseFirestore.instance;

  final String uid;
  final FirebaseFirestore _firestore;

  CollectionReference<Map<String, dynamic>> get _catatan =>
      _firestore.collection('users').doc(uid).collection('catatan');

  @override
  Stream<List<Catatan>> pantauCatatan() {
    return _catatan
        .orderBy('createdAt', descending: true)
        .snapshots()
        .map((snapshot) => snapshot.docs.map(Catatan.dariDokumen).toList());
  }

  @override
  Future<void> tambah({required String judul, required String isi}) {
    return _catatan.add({
      'judul': judul,
      'isi': isi,
      'createdAt': FieldValue.serverTimestamp(),
      'updatedAt': FieldValue.serverTimestamp(),
    });
  }

  @override
  Future<void> ubah({
    required String id,
    required String judul,
    required String isi,
  }) {
    return _catatan.doc(id).update({
      'judul': judul,
      'isi': isi,
      'updatedAt': FieldValue.serverTimestamp(),
    });
  }

  @override
  Future<void> hapus(String id) => _catatan.doc(id).delete();
}
