import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart';

import 'firebase_options.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  // Opsional: hanya aktif bila dijalankan dengan
  // --dart-define=USE_EMULATOR=true untuk uji lokal memakai Firebase Emulator.
  if (const bool.fromEnvironment('USE_EMULATOR')) {
    await _hubungkanEmulator();
  }
  runApp(const AplikasiCatatan());
}

Future<void> _hubungkanEmulator() async {
  const host = String.fromEnvironment('EMULATOR_HOST', defaultValue: '');
  final emulatorHost = host.isNotEmpty
      ? host
      : defaultTargetPlatform == TargetPlatform.android
      ? '10.0.2.2'
      : '127.0.0.1';
  await FirebaseAuth.instance.useAuthEmulator(emulatorHost, 9099);
  FirebaseFirestore.instance.useFirestoreEmulator(emulatorHost, 8080);
}

class AplikasiCatatan extends StatelessWidget {
  const AplikasiCatatan({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Catatan Kuliah Cloud',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: const GerbangAutentikasi(),
    );
  }
}

class GerbangAutentikasi extends StatefulWidget {
  const GerbangAutentikasi({super.key});

  @override
  State<GerbangAutentikasi> createState() => _GerbangAutentikasiState();
}

class _GerbangAutentikasiState extends State<GerbangAutentikasi> {
  late final Future<User> _prosesMasuk = _masuk();

  Future<User> _masuk() async {
    final auth = FirebaseAuth.instance;
    if (auth.currentUser != null) return auth.currentUser!;
    final credential = await auth.signInAnonymously();
    return credential.user!;
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<User>(
      future: _prosesMasuk,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Scaffold(
            appBar: AppBar(title: const Text('Autentikasi gagal')),
            body: Center(
              child: Padding(
                padding: const EdgeInsets.all(24),
                child: Text(
                  'Periksa koneksi dan Anonymous Auth.\n${snapshot.error}',
                ),
              ),
            ),
          );
        }
        if (!snapshot.hasData) {
          return const Scaffold(
            body: Center(child: CircularProgressIndicator()),
          );
        }
        return HalamanCatatan(uid: snapshot.data!.uid);
      },
    );
  }
}

class HalamanCatatan extends StatefulWidget {
  const HalamanCatatan({super.key, required this.uid});
  final String uid;

  @override
  State<HalamanCatatan> createState() => _HalamanCatatanState();
}

class _HalamanCatatanState extends State<HalamanCatatan> {
  CollectionReference<Map<String, dynamic>> get _catatan => FirebaseFirestore
      .instance
      .collection('users')
      .doc(widget.uid)
      .collection('catatan');

  void _pesan(String teks) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(teks)));
  }

  Future<void> _formCatatan({
    QueryDocumentSnapshot<Map<String, dynamic>>? dokumen,
  }) async {
    final data = dokumen?.data();
    var judul = (data?['judul'] as String?) ?? '';
    var isi = (data?['isi'] as String?) ?? '';
    final kunciForm = GlobalKey<FormState>();
    final simpan = await showDialog<bool>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: Text(dokumen == null ? 'Tambah Catatan' : 'Ubah Catatan'),
        content: Form(
          key: kunciForm,
          child: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextFormField(
                  initialValue: judul,
                  decoration: const InputDecoration(labelText: 'Judul'),
                  maxLength: 80,
                  validator: (nilai) => (nilai == null || nilai.trim().isEmpty)
                      ? 'Judul wajib diisi'
                      : null,
                  onSaved: (nilai) => judul = nilai!.trim(),
                ),
                TextFormField(
                  initialValue: isi,
                  decoration: const InputDecoration(labelText: 'Isi catatan'),
                  maxLines: 3,
                  maxLength: 500,
                  validator: (nilai) => (nilai == null || nilai.trim().isEmpty)
                      ? 'Isi catatan wajib diisi'
                      : null,
                  onSaved: (nilai) => isi = nilai!.trim(),
                ),
              ],
            ),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text('Batal'),
          ),
          FilledButton(
            onPressed: () {
              if (kunciForm.currentState!.validate()) {
                kunciForm.currentState!.save();
                Navigator.of(dialogContext).pop(true);
              }
            },
            child: const Text('Simpan'),
          ),
        ],
      ),
    );
    if (!mounted || simpan != true) return;
    try {
      if (dokumen == null) {
        await _catatan.add({
          'judul': judul,
          'isi': isi,
          'createdAt': FieldValue.serverTimestamp(),
          'updatedAt': FieldValue.serverTimestamp(),
        });
        _pesan('Catatan berhasil ditambahkan');
      } else {
        await dokumen.reference.update({
          'judul': judul,
          'isi': isi,
          'updatedAt': FieldValue.serverTimestamp(),
        });
        _pesan('Catatan berhasil diubah');
      }
    } on FirebaseException catch (e) {
      _pesan('Gagal menyimpan: ${e.message ?? e.code}');
    }
  }

  Future<void> _hapusCatatan(
    QueryDocumentSnapshot<Map<String, dynamic>> dokumen,
  ) async {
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
      await dokumen.reference.delete();
      _pesan('Catatan berhasil dihapus');
    } on FirebaseException catch (e) {
      _pesan('Gagal menghapus: ${e.message ?? e.code}');
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Catatan Kuliah Cloud')),
      body: StreamBuilder<QuerySnapshot<Map<String, dynamic>>>(
        stream: _catatan.orderBy('createdAt', descending: true).snapshots(),
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return Center(child: Text('Gagal membaca: ${snapshot.error}'));
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final daftar = snapshot.data!.docs;
          if (daftar.isEmpty) {
            return const Center(
              child: Text('Belum ada catatan. Tekan Tambah.'),
            );
          }
          return ListView.builder(
            itemCount: daftar.length,
            itemBuilder: (context, index) {
              final dokumen = daftar[index];
              final data = dokumen.data();
              return Card(
                child: ListTile(
                  title: Text((data['judul'] as String?) ?? '(tanpa judul)'),
                  subtitle: Text((data['isi'] as String?) ?? ''),
                  trailing: Wrap(
                    spacing: 0,
                    children: [
                      IconButton(
                        tooltip: 'Ubah',
                        icon: const Icon(Icons.edit),
                        onPressed: () => _formCatatan(dokumen: dokumen),
                      ),
                      IconButton(
                        tooltip: 'Hapus',
                        icon: const Icon(Icons.delete),
                        onPressed: () => _hapusCatatan(dokumen),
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
        onPressed: () => _formCatatan(),
        icon: const Icon(Icons.add),
        label: const Text('Tambah'),
      ),
    );
  }
}
