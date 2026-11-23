// File ini meniru bentuk keluaran `flutterfire configure`.
// Nilai di bawah hanya untuk proyek demo Firebase Emulator (project id demo-lkm12).
// Untuk proyek Firebase asli, jalankan `flutterfire configure` agar file ini
// dibuat ulang otomatis dengan kredensial proyek Anda.
import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart'
    show defaultTargetPlatform, kIsWeb, TargetPlatform;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) return web;
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      default:
        return web;
    }
  }

  static const FirebaseOptions web = FirebaseOptions(
    apiKey: 'AIzaSyBixhm58fR9R69ebRkxdSpehqO0YATkkOA',
    appId: '1:615053586171:web:5c38b71960f7baff1a4a5e',
    messagingSenderId: '615053586171',
    projectId: 'lkm12-20799',
    authDomain: 'lkm12-20799.firebaseapp.com',
    storageBucket: 'lkm12-20799.firebasestorage.app',
    measurementId: 'G-9GPL0SMSEG',
  );
  static const FirebaseOptions android = FirebaseOptions(
    apiKey: 'demo-api-key-lkm12',
    appId: '1:123456789012:android:demo0lkm12',
    messagingSenderId: '123456789012',
    projectId: 'demo-lkm12',
    storageBucket: 'demo-lkm12.appspot.com',
  );
}
