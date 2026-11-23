import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/material.dart';

import '../models/catatan.dart';
import '../services/catatan_repository.dart';
import '../services/firestore_catatan_repository.dart';
import '../utils/waktu.dart';
import '../widgets/form_catatan_dialog.dart';

class HalamanCatatan extends StatefulWidget {
  const HalamanCatatan({super.key, required this.uid, this.repository});

  final String uid;
  final CatatanRepository? repository;

  @override
  State<HalamanCatatan> createState() => _HalamanCatatanState();
}

class _HalamanCatatanState extends State<HalamanCatatan> {
  late final CatatanRepository _repository;
  late final Stream<List<Catatan>> _aliran;

  @override
  void initState() {
    super.initState();
    _repository =
        widget.repository ?? FirestoreCatatanRepository(uid: widget.uid);
    _aliran = _repository.pantauCatatan();
  }

  void _pesan(String teks) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(teks)));
  }

  Future<void> _tambahAtauUbah(Catatan? catatan) async {
    final hasil = await showDialog<HasilFormCatatan>(
      context: context,
      builder: (_) => FormCatatanDialog(catatan: catatan),
    );
    if (!mounted || hasil == null) return;
    try {
      if (catatan == null) {
        await _repository.tambah(judul: hasil.judul, isi: hasil.isi);
        _pesan('Catatan berhasil ditambahkan');
      } else {
        await _repository.ubah(
          id: catatan.id,
          judul: hasil.judul,
          isi: hasil.isi,
        );
        _pesan('Catatan berhasil diubah');
      }
    } on FirebaseException catch (e) {
      _pesan('Gagal menyimpan: ${e.message ?? e.code}');
    }
  }

  Future<void> _hapus(Catatan catatan) async {
    final setuju = await showDialog<bool>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text('Hapus Catatan'),
        content: const Text('Yakin ingin menghapus catatan ini?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text('Batal'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(dialogContext).pop(true),
            child: const Text('Hapus'),
          ),
        ],
      ),
    );
    if (!mounted || setuju != true) return;
    try {
      await _repository.hapus(catatan.id);
      _pesan('Catatan berhasil dihapus');
    } on FirebaseException catch (e) {
      _pesan('Gagal menghapus: ${e.message ?? e.code}');
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Catatan Kuliah Cloud')),
      body: StreamBuilder<List<Catatan>>(
        stream: _aliran,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return Center(child: Text('Gagal membaca: ${snapshot.error}'));
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final daftar = snapshot.data!;
          if (daftar.isEmpty) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.all(24),
                child: Text(
                  'Belum ada catatan. Tekan Tambah.',
                  textAlign: TextAlign.center,
                ),
              ),
            );
          }
          return ListView.builder(
            padding: const EdgeInsets.only(bottom: 88),
            itemCount: daftar.length,
            itemBuilder: (context, index) {
              final catatan = daftar[index];
              return Card(
                child: ListTile(
                  isThreeLine: true,
                  title: Text(catatan.judul),
                  subtitle: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(catatan.isi),
                      const SizedBox(height: 4),
                      Text(
                        'Diperbarui: ${formatWaktu(catatan.updatedAt)}',
                        style: Theme.of(context).textTheme.bodySmall?.copyWith(
                          color: Theme.of(context).colorScheme.outline,
                        ),
                      ),
                    ],
                  ),
                  trailing: Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      IconButton(
                        tooltip: 'Ubah',
                        icon: const Icon(Icons.edit),
                        onPressed: () => _tambahAtauUbah(catatan),
                      ),
                      IconButton(
                        tooltip: 'Hapus',
                        icon: const Icon(Icons.delete),
                        onPressed: () => _hapus(catatan),
                      ),
                    ],
                  ),
                ),
              );
            },
          );
        },
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _tambahAtauUbah(null),
        icon: const Icon(Icons.add),
        label: const Text('Tambah'),
      ),
    );
  }
}
