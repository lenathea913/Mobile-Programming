import 'package:flutter/material.dart';
import '../services/event_logger.dart';

/// Profile Page (Praktik 2 - Navigation Stack & Challenge C - Return Result)
class ProfilePage extends StatelessWidget {
  const ProfilePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Profile'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const CircleAvatar(
                radius: 48,
                backgroundColor: Colors.green,
                child: Icon(Icons.person, size: 56, color: Colors.white),
              ),
              const SizedBox(height: 16),
              const Text(
                'Ryan Athallah Subekti',
                style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 4),
              const Text(
                'NIM: 240605110150 • Kelas E',
                style: TextStyle(fontSize: 16, color: Colors.grey),
              ),
              const SizedBox(height: 4),
              const Text(
                'Mahasiswa Teknik Informatika',
                style: TextStyle(fontSize: 14, color: Colors.green),
              ),
              const SizedBox(height: 24),
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(16.0),
                  child: Column(
                    children: const [
                      ListTile(
                        leading: Icon(Icons.school),
                        title: Text('Universitas / Prodi'),
                        subtitle: Text('UIN Maulana Malik Ibrahim Malang'),
                      ),
                      ListTile(
                        leading: Icon(Icons.code),
                        title: Text('Matakuliah'),
                        subtitle: Text('Mobile Programming (LKM 04)'),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 24),
              // Challenge C: Return Result using Navigator.pop(context, result)
              FilledButton.icon(
                icon: const Icon(Icons.arrow_back),
                onPressed: () {
                  EventLogger.log('Kembali dari Profile membawa data result');
                  Navigator.pop(
                    context,
                    'Profile selesai dibuka oleh Ryan (NIM: 240605110150)',
                  );
                },
                label: const Text('Kembali (Kirim Result)'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
