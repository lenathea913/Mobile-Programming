import 'package:flutter/material.dart';
import '../services/event_logger.dart';

/// Detail Page (Praktik 3 - Intent Internal & Route Arguments)
class DetailPage extends StatelessWidget {
  const DetailPage({super.key});

  @override
  Widget build(BuildContext context) {
    final args =
        ModalRoute.of(context)!.settings.arguments as Map<String, dynamic>?;
    final nama = args?['nama'] ?? '-';
    final nim = args?['nim'] ?? '-';
    final role = args?['role'] ?? '-';
    final jurusan = args?['jurusan'] ?? 'Teknik Informatika';

    return Scaffold(
      appBar: AppBar(
        title: const Text('Detail Data'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Card(
              elevation: 3,
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                  children: [
                    const CircleAvatar(
                      radius: 36,
                      child: Icon(Icons.badge, size: 40),
                    ),
                    const SizedBox(height: 16),
                    Text(
                      nama,
                      style: const TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 12),
                    const Divider(),
                    ListTile(
                      leading: const Icon(Icons.card_membership),
                      title: const Text('NIM'),
                      subtitle: Text(nim),
                    ),
                    ListTile(
                      leading: const Icon(Icons.work),
                      title: const Text('Peran Active'),
                      subtitle: Text(role),
                    ),
                    ListTile(
                      leading: const Icon(Icons.school),
                      title: const Text('Jurusan / Program Studi'),
                      subtitle: Text(jurusan),
                    ),
                  ],
                ),
              ),
            ),
            const Spacer(),
            FilledButton.icon(
              icon: const Icon(Icons.check),
              onPressed: () {
                EventLogger.log('Tutup Detail Data untuk $nama');
                Navigator.pop(context, 'Data $nama telah ditinjau');
              },
              label: const Text('Tinjau & Kembali'),
            ),
          ],
        ),
      ),
    );
  }
}
