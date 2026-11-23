// Konfigurasi Firebase untuk aplikasi.
//
// Ada dua cara mengisi berkas ini:
//
// 1. Disarankan (sesuai LKM): jalankan `flutterfire configure --platforms=web,android`.
//    Perintah itu menimpa berkas ini dengan konfigurasi proyek Firebase Anda.
//
// 2. Tanpa CLI: berikan nilai lewat `--dart-define` saat menjalankan aplikasi, mis.
//      flutter run -d chrome \
//        --dart-define=FIREBASE_API_KEY=... \
//        --dart-define=FIREBASE_APP_ID=... \
//        --dart-define=FIREBASE_PROJECT_ID=... \
//        --dart-define=FIREBASE_MESSAGING_SENDER_ID=...
//    authDomain dan storageBucket diturunkan dari projectId bila tidak diisi.
//
// Nilai bawaan di bawah sudah diisi untuk proyek Firebase lkm12-20799
// (Web app "tugas8-cloud-web"). Nilai lewat --dart-define tetap menimpa bawaan.
import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart'
    show TargetPlatform, defaultTargetPlatform, kIsWeb;

class DefaultFirebaseOptions {
  static const String _apiKey = String.fromEnvironment(
    'FIREBASE_API_KEY',
    defaultValue: 'AIzaSyBixhm58fR9R69ebRkxdSpehqO0YATkkOA',
  );
  static const String _appId = String.fromEnvironment(
    'FIREBASE_APP_ID',
    defaultValue: '1:615053586171:web:5c38b71960f7baff1a4a5e',
  );
  static const String _projectId = String.fromEnvironment(
    'FIREBASE_PROJECT_ID',
    defaultValue: 'lkm12-20799',
  );
  static const String _senderId = String.fromEnvironment(
    'FIREBASE_MESSAGING_SENDER_ID',
    defaultValue: '615053586171',
  );
  static const String _authDomain = String.fromEnvironment(
    'FIREBASE_AUTH_DOMAIN',
  );
  static const String _storageBucket = String.fromEnvironment(
    'FIREBASE_STORAGE_BUCKET',
    defaultValue: 'lkm12-20799.firebasestorage.app',
  );

  static FirebaseOptions get currentPlatform {
    if (kIsWeb) return web;
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      default:
        return web;
    }
  }

  static FirebaseOptions get web => FirebaseOptions(
    apiKey: _apiKey,
    appId: _appId,
    messagingSenderId: _senderId,
    projectId: _projectId,
    authDomain: _authDomain.isNotEmpty
        ? _authDomain
        : '$_projectId.firebaseapp.com',
    storageBucket: _storageBucket.isNotEmpty
        ? _storageBucket
        : '$_projectId.appspot.com',
  );

  static FirebaseOptions get android => FirebaseOptions(
    apiKey: _apiKey,
    appId: String.fromEnvironment(
      'FIREBASE_ANDROID_APP_ID',
      defaultValue: _appId,
    ),
    messagingSenderId: _senderId,
    projectId: _projectId,
    storageBucket: _storageBucket.isNotEmpty
        ? _storageBucket
        : '$_projectId.appspot.com',
  );
}
