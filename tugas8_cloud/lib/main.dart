import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';

import 'firebase_options.dart';
import 'konfigurasi.dart';
import 'screens/gerbang_autentikasi.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  if (pakaiEmulator) {
    await _sambungkanEmulator();
  }
  runApp(const AplikasiCatatan());
}

/// Hanya dipanggil saat aplikasi dijalankan dengan
/// `--dart-define=USE_EMULATOR=true` untuk demo memakai Firebase Emulator.
Future<void> _sambungkanEmulator() async {
  const host = String.fromEnvironment('EMULATOR_HOST', defaultValue: '');
  final alamat = host.isNotEmpty
      ? host
      : defaultTargetPlatform == TargetPlatform.android
      ? '10.0.2.2'
      : '127.0.0.1';
  await FirebaseAuth.instance.useAuthEmulator(alamat, 9099);
  FirebaseFirestore.instance.useFirestoreEmulator(alamat, 8080);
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
