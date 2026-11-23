import 'package:flutter/material.dart';
import '../models/mahasiswa.dart';

enum FilterIpk { semua, berprestasi, reguler }
enum SortOrder { namaAz, namaZa, ipkHighest, ipkLowest, semester }

class StudentPage extends StatefulWidget {
  const StudentPage({super.key});

  @override
  State<StudentPage> createState() => _StudentPageState();
}

class _StudentPageState extends State<StudentPage> {
  final List<Mahasiswa> _dataMahasiswa = [
    Mahasiswa(nim: '240605110150', nama: 'Ryan Athallah Subekti', prodi: 'Teknik Informatika', semester: 5, ipk: 3.85),
    Mahasiswa(nim: '23010001', nama: 'Ahmad Fauzi', prodi: 'Teknik Informatika', semester: 5, ipk: 3.65),
    Mahasiswa(nim: '23010002', nama: 'Budi Santoso', prodi: 'Teknik Informatika', semester: 3, ipk: 3.20),
    Mahasiswa(nim: '23010003', nama: 'Citra Lestari', prodi: 'Teknik Informatika', semester: 5, ipk: 3.90),
    Mahasiswa(nim: '23010004', nama: 'Dewi Anggraini', prodi: 'Teknik Informatika', semester: 1, ipk: 3.40),
  ];

  String _keyword = '';
  FilterIpk _filterIpk = FilterIpk.semua;
  SortOrder _sortOrder = SortOrder.namaAz;

  // Stat calculations
  int get _totalMahasiswa => _dataMahasiswa.length;
  double get _rataRataIpk => _dataMahasiswa.isEmpty
      ? 0.0
      : _dataMahasiswa.map((m) => m.ipk).reduce((a, b) => a + b) / _dataMahasiswa.length;
  int get _jumlahPrestasi => _dataMahasiswa.where((m) => m.ipk >= 3.5).length;

  List<Mahasiswa> get _dataTampil {
    List<Mahasiswa> temp = List.from(_dataMahasiswa);

    // Search filtering
    if (_keyword.isNotEmpty) {
      final kw = _keyword.toLowerCase();
      temp = temp.where((m) {
        return m.nama.toLowerCase().contains(kw) ||
            m.nim.toLowerCase().contains(kw) ||
            m.prodi.toLowerCase().contains(kw) ||
            m.semester.toString().contains(kw);
      }).toList();
    }

    // IPK Category filtering
    if (_filterIpk == FilterIpk.berprestasi) {
      temp = temp.where((m) => m.ipk >= 3.50).toList();
    } else if (_filterIpk == FilterIpk.reguler) {
      temp = temp.where((m) => m.ipk < 3.50).toList();
    }

    // Sorting
    switch (_sortOrder) {
      case SortOrder.namaAz:
        temp.sort((a, b) => a.nama.compareTo(b.nama));
        break;
      case SortOrder.namaZa:
        temp.sort((a, b) => b.nama.compareTo(a.nama));
        break;
      case SortOrder.ipkHighest:
        temp.sort((a, b) => b.ipk.compareTo(a.ipk));
        break;
      case SortOrder.ipkLowest:
        temp.sort((a, b) => a.ipk.compareTo(b.ipk));
        break;
      case SortOrder.semester:
        temp.sort((a, b) => a.semester.compareTo(b.semester));
        break;
    }

    return temp;
  }

  void _showFormDialog({Mahasiswa? mahasiswa}) {
    final nimController = TextEditingController(text: mahasiswa?.nim ?? '');
    final namaController = TextEditingController(text: mahasiswa?.nama ?? '');
    final prodiController = TextEditingController(text: mahasiswa?.prodi ?? 'Teknik Informatika');
    final semesterController = TextEditingController(text: mahasiswa?.semester.toString() ?? '5');
    final ipkController = TextEditingController(text: mahasiswa?.ipk.toString() ?? '3.50');
    final bool isEdit = mahasiswa != null;

    showDialog(
      context: context,
      builder: (ctx) {
        return AlertDialog(
          title: Text(isEdit ? 'Edit Data Mahasiswa' : 'Tambah Mahasiswa Baru'),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: nimController,
                  decoration: const InputDecoration(labelText: 'NIM', border: OutlineInputBorder()),
                ),
                const SizedBox(height: 10),
                TextField(
                  controller: namaController,
                  decoration: const InputDecoration(labelText: 'Nama Lengkap', border: OutlineInputBorder()),
                ),
                const SizedBox(height: 10),
                TextField(
                  controller: prodiController,
                  decoration: const InputDecoration(labelText: 'Program Studi', border: OutlineInputBorder()),
                ),
                const SizedBox(height: 10),
                TextField(
                  controller: semesterController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(labelText: 'Semester', border: OutlineInputBorder()),
                ),
                const SizedBox(height: 10),
                TextField(
                  controller: ipkController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  decoration: const InputDecoration(labelText: 'IPK (cth: 3.75)', border: OutlineInputBorder()),
                ),
              ],
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(ctx),
              child: const Text('Batal'),
            ),
            FilledButton(
              onPressed: () {
                final nim = nimController.text.trim();
                final nama = namaController.text.trim();
                final prodi = prodiController.text.trim();
                final semester = int.tryParse(semesterController.text.trim()) ?? 1;
                final ipk = double.tryParse(ipkController.text.trim()) ?? 0.0;

                if (nim.isEmpty || nama.isEmpty) return;

                setState(() {
                  if (isEdit) {
                    mahasiswa.nim = nim;
                    mahasiswa.nama = nama;
                    mahasiswa.prodi = prodi;
                    mahasiswa.semester = semester;
                    mahasiswa.ipk = ipk;
                  } else {
                    _dataMahasiswa.add(
                      Mahasiswa(nim: nim, nama: nama, prodi: prodi, semester: semester, ipk: ipk),
                    );
                  }
                });

                Navigator.pop(ctx);
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text(isEdit ? 'Data $nama diperbarui' : 'Mahasiswa $nama berhasil ditambahkan')),
                );
              },
              child: Text(isEdit ? 'Update' : 'Simpan'),
            ),
          ],
        );
      },
    );
  }

  Future<void> _konfirmasiHapus(Mahasiswa mhs) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Konfirmasi Hapus'),
        content: Text('Apakah Anda yakin ingin menghapus ${mhs.nama} (${mhs.nim})?'),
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
      setState(() => _dataMahasiswa.remove(mhs));
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Data ${mhs.nama} berhasil dihapus')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final list = _dataTampil;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Pengelolaan Data Mahasiswa'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
        actions: [
          PopupMenuButton<SortOrder>(
            icon: const Icon(Icons.sort),
            tooltip: 'Pengurutan',
            onSelected: (val) => setState(() => _sortOrder = val),
            itemBuilder: (ctx) => [
              const PopupMenuItem(value: SortOrder.namaAz, child: Text('Nama (A – Z)')),
              const PopupMenuItem(value: SortOrder.namaZa, child: Text('Nama (Z – A)')),
              const PopupMenuItem(value: SortOrder.ipkHighest, child: Text('IPK Tertinggi')),
              const PopupMenuItem(value: SortOrder.ipkLowest, child: Text('IPK Terendah')),
              const PopupMenuItem(value: SortOrder.semester, child: Text('Semester')),
            ],
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _showFormDialog(),
        icon: const Icon(Icons.add),
        label: const Text('Tambah Mahasiswa'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(12.0),
        child: Column(
          children: [
            // Dashboard minimal
            Card(
              color: Colors.indigo.shade50,
              elevation: 2,
              child: Padding(
                padding: const EdgeInsets.all(12.0),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceAround,
                  children: [
                    _buildStatCard('Total Mahasiswa', '$_totalMahasiswa', Icons.people),
                    _buildStatCard('Rata-rata IPK', _rataRataIpk.toStringAsFixed(2), Icons.grade),
                    _buildStatCard('IPK ≥ 3.50', '$_jumlahPrestasi', Icons.star),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 10),

            // Search input
            TextField(
              decoration: const InputDecoration(
                labelText: 'Cari Mahasiswa',
                hintText: 'Cari berdasarkan NIM, Nama, Prodi, atau Semester...',
                prefixIcon: Icon(Icons.search),
                border: OutlineInputBorder(),
              ),
              onChanged: (val) => setState(() => _keyword = val),
            ),
            const SizedBox(height: 8),

            // Filter Chips
            Row(
              children: [
                const Text('Filter: ', style: TextStyle(fontWeight: FontWeight.bold)),
                const SizedBox(width: 8),
                ChoiceChip(
                  label: const Text('Semua'),
                  selected: _filterIpk == FilterIpk.semua,
                  onSelected: (sel) => setState(() => _filterIpk = FilterIpk.semua),
                ),
                const SizedBox(width: 6),
                ChoiceChip(
                  label: const Text('IPK ≥ 3.50'),
                  selected: _filterIpk == FilterIpk.berprestasi,
                  onSelected: (sel) => setState(() => _filterIpk = FilterIpk.berprestasi),
                ),
                const SizedBox(width: 6),
                ChoiceChip(
                  label: const Text('IPK < 3.50'),
                  selected: _filterIpk == FilterIpk.reguler,
                  onSelected: (sel) => setState(() => _filterIpk = FilterIpk.reguler),
                ),
              ],
            ),
            const SizedBox(height: 8),

            // List View
            Expanded(
              child: list.isEmpty
                  ? const Center(child: Text('Data Mahasiswa tidak ditemukan.'))
                  : ListView.builder(
                      itemCount: list.length,
                      itemBuilder: (ctx, index) {
                        final mhs = list[index];
                        return Card(
                          margin: const EdgeInsets.symmetric(vertical: 4),
                          child: ListTile(
                            leading: CircleAvatar(
                              backgroundColor: mhs.ipk >= 3.5 ? Colors.green.shade100 : Colors.blue.shade100,
                              child: Text(
                                mhs.nama[0],
                                style: const TextStyle(fontWeight: FontWeight.bold),
                              ),
                            ),
                            title: Text(mhs.nama, style: const TextStyle(fontWeight: FontWeight.bold)),
                            subtitle: Text(
                              'NIM: ${mhs.nim} | ${mhs.prodi}\nSmt ${mhs.semester} • IPK: ${mhs.ipk.toStringAsFixed(2)}',
                            ),
                            isThreeLine: true,
                            trailing: Row(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                IconButton(
                                  icon: const Icon(Icons.edit, color: Colors.indigo),
                                  onPressed: () => _showFormDialog(mahasiswa: mhs),
                                ),
                                IconButton(
                                  icon: const Icon(Icons.delete, color: Colors.red),
                                  onPressed: () => _konfirmasiHapus(mhs),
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

  Widget _buildStatCard(String label, String value, IconData icon) {
    return Column(
      children: [
        Icon(icon, color: Colors.indigo),
        const SizedBox(height: 4),
        Text(value, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.indigo)),
        Text(label, style: const TextStyle(fontSize: 11, color: Colors.grey)),
      ],
    );
  }
}
