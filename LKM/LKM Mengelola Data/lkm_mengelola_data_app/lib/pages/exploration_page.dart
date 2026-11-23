import 'package:flutter/material.dart';

class ExplorationPage extends StatefulWidget {
  const ExplorationPage({super.key});

  @override
  State<ExplorationPage> createState() => _ExplorationPageState();
}

class _ExplorationPageState extends State<ExplorationPage> {
  final List<int> _nilaiInitial = [75, 80, 90, 65, 85, 95, 70];
  final List<int> _nilaiProblemSolving = [80, 65, 90, 70, 95];

  @override
  Widget build(BuildContext context) {
    final count = _nilaiInitial.length;
    final highest = _nilaiInitial.reduce((a, b) => a > b ? a : b);
    final lowest = _nilaiInitial.reduce((a, b) => a < b ? a : b);
    final avg = _nilaiInitial.reduce((a, b) => a + b) / count;
    final ge80 = _nilaiInitial.where((n) => n >= 80).toList();
    final lt80 = _nilaiInitial.where((n) => n < 80).toList();
    final sortAsc = List<int>.from(_nilaiInitial)..sort();
    final sortDesc = List<int>.from(_nilaiInitial)..sort((a, b) => b.compareTo(a));

    // Problem solving N
    final psLulus = _nilaiProblemSolving.where((n) => n >= 80).toList();
    final psCount = psLulus.length;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Latihan Eksplorasi Collection'),
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'I. Latihan Eksplorasi Collection (List<int>)',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.indigo),
            ),
            const SizedBox(height: 4),
            Text('Data List: $_nilaiInitial', style: const TextStyle(fontWeight: FontWeight.w600)),
            const Divider(),
            _buildResultRow('1. Jumlah Data (length)', '$count'),
            _buildResultRow('2. Nilai Tertinggi (reduce max)', '$highest'),
            _buildResultRow('3. Nilai Terendah (reduce min)', '$lowest'),
            _buildResultRow('4. Nilai Rata-rata (sum / count)', avg.toStringAsFixed(2)),
            _buildResultRow('5. Data Nilai ≥ 80 (where)', '$ge80'),
            _buildResultRow('6. Data Nilai < 80 (where)', '$lt80'),
            _buildResultRow('7. Urutan Kecil ke Besar (sort)', '$sortAsc'),
            _buildResultRow('8. Urutan Besar ke Kecil (sort desc)', '$sortDesc'),

            const SizedBox(height: 24),
            const Text(
              'N. Problem Solving',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.deepOrange),
            ),
            const SizedBox(height: 4),
            Text('Data Nilai: $_nilaiProblemSolving', style: const TextStyle(fontWeight: FontWeight.w600)),
            const Divider(),
            _buildResultRow('Filter nilai >= 80', '$psLulus'),
            _buildResultRow('Jumlah data yang memenuhi (length)', '$psCount'),
          ],
        ),
      ),
    );
  }

  Widget _buildResultRow(String label, String value) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4.0),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Expanded(child: Text(label, style: const TextStyle(fontSize: 14))),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
            decoration: BoxDecoration(
              color: Colors.indigo.shade50,
              borderRadius: BorderRadius.circular(8),
            ),
            child: Text(value, style: const TextStyle(fontWeight: FontWeight.bold, color: Colors.indigo)),
          ),
        ],
      ),
    );
  }
}
