/// Format tanggal dan jam yang mudah dibaca, mis. `09 Nov 2026 08:05`.
String formatWaktu(DateTime? waktu) {
  if (waktu == null) return 'menunggu server';
  const namaBulan = [
    'Jan',
    'Feb',
    'Mar',
    'Apr',
    'Mei',
    'Jun',
    'Jul',
    'Agu',
    'Sep',
    'Okt',
    'Nov',
    'Des',
  ];
  final lokal = waktu.toLocal();
  return '${duaDigit(lokal.day)} ${namaBulan[lokal.month - 1]} ${lokal.year} '
      '${duaDigit(lokal.hour)}:${duaDigit(lokal.minute)}';
}

String duaDigit(int nilai) => nilai.toString().padLeft(2, '0');
