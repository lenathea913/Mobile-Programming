import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

import '../models/student.dart';
import '../services/event_logger.dart';

/// Home Page (Praktik 1 - Antarmuka Dasar, Praktik 4 - Event & State, Praktik 5 - Intent Eksternal, Challenge D - Dynamic Detail)
class HomePage extends StatefulWidget {
  final Function(int)? onNavigateToTab;

  const HomePage({super.key, this.onNavigateToTab});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int tapCount = 0;
  bool notificationOn = true;
  String selectedRole = 'Mahasiswa';

  // Student list for Challenge D (Dynamic Detail)
  final List<Student> students = const [
    Student(
      nama: 'Ryan Athallah Subekti',
      nim: '240605110150',
      jurusan: 'Teknik Informatika',
    ),
    Student(
      nama: 'Alya Rahma',
      nim: '24650001',
      jurusan: 'Sistem Informasi',
    ),
    Student(
      nama: 'Budi Santoso',
      nim: '24650002',
      jurusan: 'Teknik Komputer',
    ),
  ];

  Future<void> openWebsite() async {
    final uri = Uri.parse('https://flutter.dev');
    EventLogger.log('Membuka website external: flutter.dev');
    final success = await launchUrl(
      uri,
      mode: LaunchMode.externalApplication,
    );
    if (!success && mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Website tidak dapat dibuka.')),
      );
    }
  }

  void _showResultSnackBar(String message) {
    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(message),
          backgroundColor: Colors.green.shade700,
          behavior: SnackBarBehavior.floating,
        ),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Campus Navigator'),
        centerTitle: true,
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          const Text(
            'Navigasi • Intent • Event',
            style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 4),
          Text(
            'Praktikum Mobile Programming - Ryan Athallah Subekti (240605110150)',
            style: TextStyle(color: Colors.grey.shade700, fontSize: 13),
          ),
          const SizedBox(height: 16),

          // 1. Penanganan Event Card
          Card(
            elevation: 2,
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    '1. Penanganan Event',
                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                  ),
                  const SizedBox(height: 12),
                  Text('Tombol ditekan: $tapCount kali'),
                  const SizedBox(height: 8),
                  FilledButton.icon(
                    onPressed: () {
                      setState(() {
                        tapCount++;
                      });
                      EventLogger.log('Tombol ditekan. Total: $tapCount kali');
                    },
                    icon: const Icon(Icons.touch_app),
                    label: const Text('Tekan Saya'),
                  ),
                  const Divider(height: 24),
                  SwitchListTile(
                    contentPadding: EdgeInsets.zero,
                    title: const Text('Notifikasi'),
                    value: notificationOn,
                    onChanged: (value) {
                      setState(() {
                        notificationOn = value;
                      });
                      EventLogger.log('Notifikasi diubah: $value');
                    },
                  ),
                  const Divider(height: 24),
                  const Text(
                    'Pilih Peran Active:',
                    style: TextStyle(fontWeight: FontWeight.w500),
                  ),
                  const SizedBox(height: 4),
                  DropdownButton<String>(
                    value: selectedRole,
                    isExpanded: true,
                    items: const [
                      DropdownMenuItem(
                        value: 'Mahasiswa',
                        child: Text('Mahasiswa'),
                      ),
                      DropdownMenuItem(
                        value: 'Asisten',
                        child: Text('Asisten'),
                      ),
                      DropdownMenuItem(
                        value: 'Dosen',
                        child: Text('Dosen'),
                      ),
                    ],
                    onChanged: (value) {
                      if (value != null) {
                        setState(() {
                          selectedRole = value;
                        });
                        EventLogger.log('Peran diubah ke: $value');
                      }
                    },
                  ),
                  Text('Peran aktif: $selectedRole'),
                  const Divider(height: 24),
                  // Gesture Detector for Tap & Double Tap (Tugas Mini 3)
                  GestureDetector(
                    onTap: () {
                      EventLogger.log('Gesture onTap terdeteksi');
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(content: Text('Area disentuh (onTap)')),
                      );
                    },
                    onDoubleTap: () {
                      EventLogger.log('Gesture onDoubleTap terdeteksi');
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(
                            content: Text('Double tap terdeteksi (onDoubleTap)')),
                      );
                    },
                    child: Container(
                      width: double.infinity,
                      padding: const EdgeInsets.all(16),
                      decoration: BoxDecoration(
                        color: Colors.green.shade50,
                        border: Border.all(color: Colors.green.shade300),
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: Column(
                        children: const [
                          Icon(Icons.gesture, color: Colors.green),
                          SizedBox(height: 4),
                          Text(
                            'Sentuh atau Double Tap area ini!',
                            style: TextStyle(
                              fontWeight: FontWeight.bold,
                              color: Colors.green,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 12),

          // 2. Navigasi & Intent Card
          Card(
            elevation: 2,
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  const Text(
                    '2. Navigasi & Intent',
                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                  ),
                  const SizedBox(height: 12),
                  OutlinedButton.icon(
                    icon: const Icon(Icons.person),
                    onPressed: () async {
                      EventLogger.log('Membuka Profile Page via pushNamed');
                      // Challenge C: Return result from Profile
                      final result = await Navigator.pushNamed(context, '/profile');
                      if (result != null && result is String) {
                        _showResultSnackBar('Kembali ke Home. Hasil: $result');
                        EventLogger.log('Return result dari Profile: $result');
                      }
                    },
                    label: const Text('Buka Profile'),
                  ),
                  OutlinedButton.icon(
                    icon: const Icon(Icons.send),
                    onPressed: () async {
                      EventLogger.log('Mengirim data diri ke Detail Page');
                      // Tugas Mini 2: Custom Student Data (Ryan Athallah Subekti)
                      final result = await Navigator.pushNamed(
                        context,
                        '/detail',
                        arguments: students[0].toMap(selectedRole),
                      );
                      if (result != null && result is String) {
                        _showResultSnackBar('Hasil dari Detail: $result');
                      }
                    },
                    label: const Text('Kirim Data Saya ke Detail'),
                  ),
                  OutlinedButton.icon(
                    icon: const Icon(Icons.edit_note),
                    onPressed: () {
                      EventLogger.log('Membuka Form Registration Page');
                      Navigator.pushNamed(context, '/form');
                    },
                    label: const Text('Buka Form'),
                  ),
                  OutlinedButton.icon(
                    icon: const Icon(Icons.info_outline),
                    onPressed: () {
                      EventLogger.log('Membuka About Page (Tugas Mini 1)');
                      Navigator.pushNamed(context, '/about');
                    },
                    label: const Text('Tentang Aplikasi (About)'),
                  ),
                  const SizedBox(height: 8),
                  FilledButton.tonalIcon(
                    onPressed: openWebsite,
                    icon: const Icon(Icons.open_in_browser),
                    label: const Text('Buka flutter.dev'),
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 12),

          // Challenge D: Dynamic Detail Card (Daftar Mahasiswa)
          Card(
            elevation: 2,
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: const [
                      Text(
                        '3. Dynamic Detail (Mahasiswa)',
                        style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                      ),
                      Chip(
                        label: Text('Challenge D', style: TextStyle(fontSize: 11)),
                        visualDensity: VisualDensity.compact,
                      ),
                    ],
                  ),
                  const SizedBox(height: 4),
                  const Text(
                    'Pilih item mahasiswa untuk mengirim data ke Detail Page:',
                    style: TextStyle(fontSize: 12, color: Colors.grey),
                  ),
                  const SizedBox(height: 8),
                  ...students.map(
                    (student) => Card(
                      color: Colors.green.shade50,
                      margin: const EdgeInsets.only(bottom: 8),
                      child: ListTile(
                        leading: const CircleAvatar(
                          child: Icon(Icons.person, size: 20),
                        ),
                        title: Text(
                          student.nama,
                          style: const TextStyle(fontWeight: FontWeight.w600),
                        ),
                        subtitle: Text(
                          'NIM: ${student.nim} • ${student.jurusan}',
                        ),
                        trailing: const Icon(Icons.arrow_forward_ios, size: 16),
                        onTap: () async {
                          EventLogger.log(
                              'Pilih mahasiswa dynamic detail: ${student.nama}');
                          final result = await Navigator.pushNamed(
                            context,
                            '/detail',
                            arguments: student.toMap(selectedRole),
                          );
                          if (result != null && result is String) {
                            _showResultSnackBar('Return Result: $result');
                          }
                        },
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
