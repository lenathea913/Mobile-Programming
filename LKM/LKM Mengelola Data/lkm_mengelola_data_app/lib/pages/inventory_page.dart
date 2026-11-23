import 'package:flutter/material.dart';
import 'package:intl/intl.dart';
import '../models/barang.dart';

class InventoryPage extends StatefulWidget {
  const InventoryPage({super.key});

  @override
  State<InventoryPage> createState() => _InventoryPageState();
}

class _InventoryPageState extends State<InventoryPage> {
  final List<Barang> _inventory = [
    Barang(kode: 'BRG-001', nama: 'Laptop Asus Zenbook', stok: 10, harga: 14500000),
    Barang(kode: 'BRG-002', nama: 'Mouse Wireless Logi', stok: 25, harga: 250000),
    Barang(kode: 'BRG-003', nama: 'Keyboard Mechanical', stok: 15, harga: 750000),
    Barang(kode: 'BRG-004', nama: 'Monitor 24 Inch IPS', stok: 8, harga: 2100000),
  ];

  String _keyword = '';

  final _currencyFmt = NumberFormat.currency(locale: 'id_ID', symbol: 'Rp ', decimalDigits: 0);

  List<Barang> get _dataTampil {
    if (_keyword.isEmpty) return _inventory;
    final kw = _keyword.toLowerCase();
    return _inventory.where((b) {
      return b.nama.toLowerCase().contains(kw) || b.kode.toLowerCase().contains(kw);
    }).toList();
  }

  int get _totalStok => _dataTampil.fold(0, (sum, b) => sum + b.stok);
  double get _totalNilaiPersediaan => _dataTampil.fold(0.0, (sum, b) => sum + b.nilaiTotal);

  void _showFormDialog({Barang? barang}) {
    final kodeCtrl = TextEditingController(text: barang?.kode ?? '');
    final namaCtrl = TextEditingController(text: barang?.nama ?? '');
    final stokCtrl = TextEditingController(text: barang?.stok.toString() ?? '1');
    final hargaCtrl = TextEditingController(text: barang?.harga.toString() ?? '100000');
    final isEdit = barang != null;

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(isEdit ? 'Edit Barang' : 'Tambah Barang Inventory'),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: kodeCtrl,
                decoration: const InputDecoration(labelText: 'Kode Barang', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: namaCtrl,
                decoration: const InputDecoration(labelText: 'Nama Barang', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: stokCtrl,
                keyboardType: TextInputType.number,
                decoration: const InputDecoration(labelText: 'Jumlah Stok', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: hargaCtrl,
                keyboardType: const TextInputType.numberWithOptions(decimal: true),
                decoration: const InputDecoration(labelText: 'Harga Satuan (Rp)', border: OutlineInputBorder()),
              ),
            ],
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
          FilledButton(
            onPressed: () {
              final kode = kodeCtrl.text.trim();
              final nama = namaCtrl.text.trim();
              final stok = int.tryParse(stokCtrl.text.trim()) ?? 0;
              final harga = double.tryParse(hargaCtrl.text.trim()) ?? 0.0;

              if (kode.isEmpty || nama.isEmpty) return;

              setState(() {
                if (isEdit) {
                  barang.kode = kode;
                  barang.nama = nama;
                  barang.stok = stok;
                  barang.harga = harga;
                } else {
                  _inventory.add(Barang(kode: kode, nama: nama, stok: stok, harga: harga));
                }
              });

              Navigator.pop(ctx);
            },
            child: Text(isEdit ? 'Update' : 'Simpan'),
          ),
        ],
      ),
    );
  }

  Future<void> _konfirmasiHapus(Barang b) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Hapus Barang'),
        content: Text('Hapus "${b.nama}" (${b.kode}) dari inventory?'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: const Text('Batal')),
          FilledButton(
            style: FilledButton.styleFrom(backgroundColor: Colors.red),
            onPressed: () => Navigator.pop(ctx, true),
            child: const Text('Hapus'),
          ),
        ],
      ),
    );

    if (confirmed == true && mounted) {
      setState(() => _inventory.remove(b));
    }
  }

  @override
  Widget build(BuildContext context) {
    final list = _dataTampil;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Inventory Barang (Tugas Pengayaan)'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _showFormDialog(),
        icon: const Icon(Icons.inventory),
        label: const Text('Tambah Barang'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(12.0),
        child: Column(
          children: [
            // Total Inventory Value Panel
            Card(
              color: Colors.amber.shade50,
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                  children: [
                    const Text('TOTAL PERSEDIAAN INVENTORY', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12)),
                    const SizedBox(height: 4),
                    Text(
                      _currencyFmt.format(_totalNilaiPersediaan),
                      style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold, color: Colors.amber),
                    ),
                    Text('Total Stok: $_totalStok unit dari ${list.length} jenis barang'),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 10),

            // Search
            TextField(
              decoration: const InputDecoration(
                labelText: 'Cari Barang',
                hintText: 'Cari kode atau nama barang...',
                prefixIcon: Icon(Icons.search),
                border: OutlineInputBorder(),
              ),
              onChanged: (val) => setState(() => _keyword = val),
            ),
            const SizedBox(height: 10),

            // List
            Expanded(
              child: list.isEmpty
                  ? const Center(child: Text('Barang tidak ditemukan.'))
                  : ListView.builder(
                      itemCount: list.length,
                      itemBuilder: (ctx, index) {
                        final b = list[index];
                        return Card(
                          child: ListTile(
                            leading: CircleAvatar(
                              backgroundColor: Colors.amber.shade100,
                              child: Text(b.stok.toString()),
                            ),
                            title: Text('${b.kode} - ${b.nama}', style: const TextStyle(fontWeight: FontWeight.bold)),
                            subtitle: Text(
                              'Harga: ${_currencyFmt.format(b.harga)} / unit\nNilai Total Barang = Stok × Harga = ${_currencyFmt.format(b.nilaiTotal)}',
                            ),
                            isThreeLine: true,
                            trailing: Row(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                IconButton(
                                  icon: const Icon(Icons.edit, color: Colors.amber),
                                  onPressed: () => _showFormDialog(barang: b),
                                ),
                                IconButton(
                                  icon: const Icon(Icons.delete, color: Colors.red),
                                  onPressed: () => _konfirmasiHapus(b),
                                ),
                              ],
                            ),
                          ),
                        );
                      },
                    ),
            ),
          ],
        ),
      ),
    );
  }
}
