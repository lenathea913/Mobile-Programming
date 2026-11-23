import 'firebase_options.dart';

/// true bila aplikasi dijalankan dengan `--dart-define=USE_EMULATOR=true`.
const bool pakaiEmulator = bool.fromEnvironment('USE_EMULATOR');

/// true bila `firebase_options.dart` masih memakai project demo emulator.
///
/// Dipakai untuk menampilkan petunjuk konfigurasi, bukan error autentikasi,
/// saat aplikasi dijalankan di Chrome tanpa proyek Firebase asli.
bool get memakaiKonfigurasiDemo =>
    DefaultFirebaseOptions.currentPlatform.projectId.startsWith('demo-');
