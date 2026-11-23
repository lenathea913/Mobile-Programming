import 'package:flutter/material.dart';

import '../models/catatan.dart';

class HasilFormCatatan {
  const HasilFormCatatan({required this.judul, required this.isi});

  final String judul;
  final String isi;
}

/// Formulir tambah (catatan == null) atau ubah catatan.
class FormCatatanDialog extends StatefulWidget {
  const FormCatatanDialog({super.key, this.catatan});

  final Catatan? catatan;

  @override
  State<FormCatatanDialog> createState() => _FormCatatanDialogState();
}

class _FormCatatanDialogState extends State<FormCatatanDialog> {
  final _kunciForm = GlobalKey<FormState>();
  late final TextEditingController _judul = TextEditingController(
    text: widget.catatan?.judul ?? '',
  );
  late final TextEditingController _isi = TextEditingController(
    text: widget.catatan?.isi ?? '',
  );

  @override
  void dispose() {
    _judul.dispose();
    _isi.dispose();
    super.dispose();
  }

  void _simpan() {
    if (_kunciForm.currentState!.validate()) {
      Navigator.of(
        context,
      ).pop(HasilFormCatatan(judul: _judul.text.trim(), isi: _isi.text.trim()));
    }
  }

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      title: Text(widget.catatan == null ? 'Tambah Catatan' : 'Ubah Catatan'),
      content: Form(
        key: _kunciForm,
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextFormField(
                controller: _judul,
                autofocus: true,
                maxLength: Catatan.batasJudul,
                decoration: const InputDecoration(labelText: 'Judul'),
                validator: Catatan.validasiJudul,
              ),
              TextFormField(
                controller: _isi,
                maxLines: 3,
                maxLength: Catatan.batasIsi,
                decoration: const InputDecoration(labelText: 'Isi catatan'),
                validator: Catatan.validasiIsi,
              ),
            ],
          ),
        ),
      ),
      actions: [
        TextButton(
          onPressed: () => Navigator.of(context).pop(),
          child: const Text('Batal'),
        ),
        FilledButton(onPressed: _simpan, child: const Text('Simpan')),
      ],
    );
  }
}
