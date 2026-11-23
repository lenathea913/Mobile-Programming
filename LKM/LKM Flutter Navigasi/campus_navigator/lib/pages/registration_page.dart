import 'package:flutter/material.dart';
import '../services/event_logger.dart';

/// Registration / Form Page (Praktik 6 - Form & Validasi & Challenge B - Konfirmasi Keluar)
class RegistrationPage extends StatefulWidget {
  const RegistrationPage({super.key});

  @override
  State<RegistrationPage> createState() => _RegistrationPageState();
}

class _RegistrationPageState extends State<RegistrationPage> {
  final formKey = GlobalKey<FormState>();
  final nameController = TextEditingController();
  String liveText = '';

  @override
  void dispose() {
    nameController.dispose();
    super.dispose();
  }

  void submitForm() {
    if (formKey.currentState!.validate()) {
      EventLogger.log('Form disubmit berhasil: ${nameController.text}');
      showDialog(
        context: context,
        builder: (context) => AlertDialog(
          title: const Text('Data Diterima'),
          content: Text('Selamat datang, ${nameController.text}!'),
          actions: [
            TextButton(
              onPressed: () {
                Navigator.pop(context); // close dialog
                Navigator.pop(context); // return to previous screen
              },
              child: const Text('OK'),
            ),
          ],
        ),
      );
    } else {
      EventLogger.log('Form disubmit tetapi gagal validasi');
    }
  }

  // Challenge B: Confirmation Dialog before exiting if form has text
  Future<bool> _onWillPop() async {
    if (nameController.text.trim().isEmpty) {
      return true; // allow exit directly
    }

    final shouldPop = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Konfirmasi Keluar'),
        content: const Text(
          'Anda telah mengetik data di form. Yakin ingin keluar tanpa menyimpan?',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Batal'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Keluar'),
          ),
        ],
      ),
    );

    return shouldPop ?? false;
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, result) async {
        if (didPop) return;
        final shouldPop = await _onWillPop();
        if (shouldPop && context.mounted) {
          Navigator.pop(context);
        }
      },
      child: Scaffold(
        appBar: AppBar(
          title: const Text('Form Event & Validasi'),
          backgroundColor: Theme.of(context).colorScheme.inversePrimary,
        ),
        body: Padding(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TextFormField(
                  controller: nameController,
                  decoration: const InputDecoration(
                    labelText: 'Nama mahasiswa',
                    hintText: 'Ketik minimal 3 karakter...',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.person_add),
                  ),
                  onChanged: (value) {
                    setState(() {
                      liveText = value;
                    });
                    EventLogger.log('Typing name: $value');
                  },
                  validator: (value) {
                    if (value == null || value.trim().length < 3) {
                      return 'Nama minimal 3 karakter.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.grey.shade100,
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Text(
                    'Preview input: $liveText',
                    style: const TextStyle(fontWeight: FontWeight.w500),
                  ),
                ),
                const SizedBox(height: 16),
                FilledButton.icon(
                  onPressed: submitForm,
                  icon: const Icon(Icons.save),
                  label: const Text('Simpan'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
