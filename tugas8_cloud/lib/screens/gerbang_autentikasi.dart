import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';

import '../konfigurasi.dart';
import 'halaman_catatan.dart';

class GerbangAutentikasi extends StatefulWidget {
  const GerbangAutentikasi({super.key});

  @override
  State<GerbangAutentikasi> createState() => _GerbangAutentikasiState();
}

class _GerbangAutentikasiState extends State<GerbangAutentikasi> {
  late Future<User> _prosesMasuk;

  @override
  void initState() {
    super.initState();
    _prosesMasuk = _masuk();
  }

  Future<User> _masuk() async {
    final auth = FirebaseAuth.instance;
    if (auth.currentUser != null) return auth.currentUser!;
    final credential = await auth.signInAnonymously();
    return credential.user!;
  }

  void _ulangi() {
    setState(() {
      _prosesMasuk = _masuk();
    });
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<User>(
      future: _prosesMasuk,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          final perluKonfigurasi = memakaiKonfigurasiDemo && !pakaiEmulator;
          return Scaffold(
            appBar: AppBar(
              title: Text(
                perluKonfigurasi
                    ? 'Konfigurasi Firebase belum diisi'
                    : 'Autentikasi gagal',
              ),
            ),
            body: Center(
              child: SingleChildScrollView(
                padding: const EdgeInsets.all(24),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    if (perluKonfigurasi) ...[
                      const Text(
                        'Aplikasi masih memakai konfigurasi demo emulator. '
                        'Hubungkan proyek Firebase Anda agar dapat berjalan '
                        'di Chrome:',
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 12),
                      const Text(
                        '1. Daftarkan aplikasi Web di Firebase Console.\n'
                        '2. Jalankan: flutterfire configure --platforms=web\n'
                        '   atau berikan FIREBASE_API_KEY, FIREBASE_APP_ID, '
                        'FIREBASE_PROJECT_ID, dan '
                        'FIREBASE_MESSAGING_SENDER_ID lewat --dart-define.\n'
                        '3. Aktifkan Anonymous pada Authentication.\n'
                        '4. Publish isi firestore.rules pada Firestore → Rules.',
                        textAlign: TextAlign.left,
                      ),
                      const SizedBox(height: 12),
                    ] else
                      const Text(
                        'Periksa koneksi dan Anonymous Auth.',
                        textAlign: TextAlign.center,
                      ),
                    Text(
                      '${snapshot.error}',
                      textAlign: TextAlign.center,
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                    const SizedBox(height: 16),
                    FilledButton.icon(
                      onPressed: _ulangi,
                      icon: const Icon(Icons.refresh),
                      label: const Text('Coba lagi'),
                    ),
                  ],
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
