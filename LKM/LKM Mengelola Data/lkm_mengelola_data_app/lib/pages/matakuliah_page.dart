import 'package:flutter/material.dart';
import '../models/mata_kuliah.dart';

enum FilterSks { semua, sks2, sks3, sks4 }
enum SortMk { namaAz, sksHighest, sksLowest }

class MataKuliahPage extends StatefulWidget {
  const MataKuliahPage({super.key});

  @override
  State<MataKuliahPage> createState() => _MataKuliahPageState();
}

class _MataKuliahPageState extends State<MataKuliahPage> {
  final List<MataKuliah> _dataMk = [
    MataKuliah(kode: 'IF101', nama: 'Pemrograman Mobile', sks: 3, dosen: 'Dr. Ahmad Subari, M.T.'),
    MataKuliah(kode: 'IF102', nama: 'Struktur Data & Algoritma', sks: 4, dosen: 'Prof. Budi Rahardjo'),
    MataKuliah(kode: 'IF103', nama: 'Basis Data Terdistribusi', sks: 3, dosen: 'Citra Dewi, M.Kom.'),
    MataKuliah(kode: 'IF104', nama: 'Etika Profesi IT', sks: 2, dosen: 'Drs. Eka Santoso'),
    MataKuliah(kode: 'IF105', nama: 'Kecerdasan Buatan', sks: 3, dosen: 'Faisal Akbar, Ph.D.'),
  ];

  String _keyword = '';
  FilterSks _filterSks = FilterSks.semua;
  SortMk _sortMk = SortMk.namaAz;

  List<MataKuliah> get _dataTampil {
    List<MataKuliah> temp = List.from(_dataMk);

    // Search filter
    if (_keyword.isNotEmpty) {
      final kw = _keyword.toLowerCase();
      temp = temp.where((mk) {
        return mk.nama.toLowerCase().contains(kw) ||
            mk.kode.toLowerCase().contains(kw) ||
            mk.dosen.toLowerCase().contains(kw);
      }).toList();
    }

    // Filter SKS
    if (_filterSks == FilterSks.sks2) {
      temp = temp.where((mk) => mk.sks == 2).toList();
    } else if (_filterSks == FilterSks.sks3) {
      temp = temp.where((mk) => mk.sks == 3).toList();
    } else if (_filterSks == FilterSks.sks4) {
      temp = temp.where((mk) => mk.sks == 4).toList();
    }

    // Sorting
    switch (_sortMk) {
      case SortMk.namaAz:
        temp.sort((a, b) => a.nama.compareTo(b.nama));
        break;
      case SortMk.sksHighest:
        temp.sort((a, b) => b.sks.compareTo(a.sks));
        break;
      case SortMk.sksLowest:
        temp.sort((a, b) => a.sks.compareTo(b.sks));
        break;
    }

    return temp;
  }

  // Stats on filtered list
  int get _totalCount => _dataTampil.length;
  int get _totalSks => _dataTampil.fold(0, (sum, item) => sum + item.sks);
  double get _avgSks => _totalCount == 0 ? 0.0 : _totalSks / _totalCount;

  void _showFormDialog({MataKuliah? mk}) {
    final kodeCtrl = TextEditingController(text: mk?.kode ?? '');
    final namaCtrl = TextEditingController(text: mk?.nama ?? '');
    final sksCtrl = TextEditingController(text: mk?.sks.toString() ?? '3');
    final dosenCtrl = TextEditingController(text: mk?.dosen ?? '');
    final isEdit = mk != null;

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(isEdit ? 'Edit Mata Kuliah' : 'Tambah Mata Kuliah Baru'),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: kodeCtrl,
                decoration: const InputDecoration(labelText: 'Kode Matkul', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: namaCtrl,
                decoration: const InputDecoration(labelText: 'Nama Mata Kuliah', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: sksCtrl,
                keyboardType: TextInputType.number,
                decoration: const InputDecoration(labelText: 'Jumlah SKS (2-4)', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: dosenCtrl,
                decoration: const InputDecoration(labelText: 'Dosen Pengampu', border: OutlineInputBorder()),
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
              final sks = int.tryParse(sksCtrl.text.trim()) ?? 3;
              final dosen = dosenCtrl.text.trim();

              if (kode.isEmpty || nama.isEmpty) return;

              setState(() {
                if (isEdit) {
                  mk.kode = kode;
                  mk.nama = nama;
                  mk.sks = sks;
                  mk.dosen = dosen;
                } else {
                  _dataMk.add(MataKuliah(kode: kode, nama: nama, sks: sks, dosen: dosen));
                }
              });

              Navigator.pop(ctx);
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(content: Text(isEdit ? 'Mata kuliah diperbarui' : 'Mata kuliah $nama ditambahkan')),
              );
            },
            child: Text(isEdit ? 'Update' : 'Simpan'),
          ),
        ],
      ),
    );
  }

  Future<void> _konfirmasiHapus(MataKuliah mk) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Konfirmasi Hapus'),
        content: Text('Hapus mata kuliah "${mk.nama}" (${mk.kode})?'),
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
      setState(() => _dataMk.remove(mk));
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Mata kuliah "${mk.nama}" dihapus')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final list = _dataTampil;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Daftar Mata Kuliah'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
        actions: [
          PopupMenuButton<SortMk>(
            icon: const Icon(Icons.sort),
            onSelected: (val) => setState(() => _sortMk = val),
            itemBuilder: (ctx) => [
              const PopupMenuItem(value: SortMk.namaAz, child: Text('Nama (A – Z)')),
              const PopupMenuItem(value: SortMk.sksHighest, child: Text('SKS Tertinggi')),
              const PopupMenuItem(value: SortMk.sksLowest, child: Text('SKS Terendah')),
            ],
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _showFormDialog(),
        icon: const Icon(Icons.menu_book),
        label: const Text('Tambah Matkul'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(12.0),
        child: Column(
          children: [
            // Stats Panel
            Card(
              color: Colors.teal.shade50,
              child: Padding(
                padding: const EdgeInsets.all(12.0),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceAround,
                  children: [
                    _buildStatItem('Jumlah Matkul', '$_totalCount', Icons.book),
                    _buildStatItem('Total SKS', '$_totalSks SKS', Icons.calculate),
                    _buildStatItem('Rata-rata SKS', _avgSks.toStringAsFixed(1), Icons.functions),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 10),

            // Search
            TextField(
              decoration: const InputDecoration(
                labelText: 'Cari Mata Kuliah',
                hintText: 'Cari kode, nama, atau dosen...',
                prefixIcon: Icon(Icons.search),
                border: OutlineInputBorder(),
              ),
              onChanged: (val) => setState(() => _keyword = val),
            ),
            const SizedBox(height: 8),

            // SKS Filter Chips (Challenge Requirement)
            SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: Row(
                children: [
                  const Text('Filter SKS: ', style: TextStyle(fontWeight: FontWeight.bold)),
                  const SizedBox(width: 8),
                  ChoiceChip(
                    label: const Text('Semua'),
                    selected: _filterSks == FilterSks.semua,
                    onSelected: (sel) => setState(() => _filterSks = FilterSks.semua),
                  ),
                  const SizedBox(width: 6),
                  ChoiceChip(
                    label: const Text('2 SKS'),
                    selected: _filterSks == FilterSks.sks2,
                    onSelected: (sel) => setState(() => _filterSks = FilterSks.sks2),
                  ),
                  const SizedBox(width: 6),
                  ChoiceChip(
                    label: const Text('3 SKS'),
                    selected: _filterSks == FilterSks.sks3,
                    onSelected: (sel) => setState(() => _filterSks = FilterSks.sks3),
                  ),
                  const SizedBox(width: 6),
                  ChoiceChip(
                    label: const Text('4 SKS'),
                    selected: _filterSks == FilterSks.sks4,
                    onSelected: (sel) => setState(() => _filterSks = FilterSks.sks4),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 8),

            // ListView
            Expanded(
              child: list.isEmpty
                  ? const Center(child: Text('Tidak ada mata kuliah.'))
                  : ListView.builder(
                      itemCount: list.length,
                      itemBuilder: (ctx, index) {
                        final mk = list[index];
                        return Card(
                          child: ListTile(
                            leading: CircleAvatar(
                              backgroundColor: Colors.teal.shade100,
                              child: Text('${mk.sks}K', style: const TextStyle(fontWeight: FontWeight.bold)),
                            ),
                            title: Text('${mk.kode} - ${mk.nama}', style: const TextStyle(fontWeight: FontWeight.bold)),
                            subtitle: Text('Dosen: ${mk.dosen}\nBeban: ${mk.sks} SKS'),
                            isThreeLine: true,
                            trailing: Row(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                IconButton(
                                  icon: const Icon(Icons.edit, color: Colors.teal),
                                  onPressed: () => _showFormDialog(mk: mk),
                                ),
                                IconButton(
                                  icon: const Icon(Icons.delete, color: Colors.red),
                                  onPressed: () => _konfirmasiHapus(mk),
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

  Widget _buildStatItem(String title, String val, IconData icon) {
    return Column(
      children: [
        Icon(icon, color: Colors.teal),
        const SizedBox(height: 4),
        Text(val, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.teal)),
        Text(title, style: const TextStyle(fontSize: 11, color: Colors.grey)),
      ],
    );
  }
}
