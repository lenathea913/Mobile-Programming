import 'package:flutter/material.dart';

/// About Page (Tugas Mini 1 - Navigation & Information)
class AboutPage extends StatelessWidget {
  const AboutPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Tentang Aplikasi'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      body: Padding(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            const Icon(Icons.school, size: 80, color: Colors.green),
            const SizedBox(height: 16),
            const Text(
              'Campus Navigator App',
              style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            const Text(
              'Versi 1.0.0 • Modul LKM 04',
              style: TextStyle(fontSize: 14, color: Colors.grey),
            ),
            const SizedBox(height: 16),
            const Text(
              'Aplikasi ini dibuat untuk memenuhi tugas LKM 04 Praktikum Mobile Programming mengenai Navigasi, Intent, Transfer Data, Penanganan Event, dan Launch External URL.',
              textAlign: TextAlign.center,
              style: TextStyle(fontSize: 15),
            ),
            const SizedBox(height: 24),
            const Chip(
              avatar: CircleAvatar(child: Text('R')),
              label: Text('Pengembang: Ryan Athallah Subekti (240605110150)'),
            ),
            const Spacer(),
            FilledButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Kembali ke Home'),
            ),
          ],
        ),
      ),
    );
  }
}
