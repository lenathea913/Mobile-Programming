class Student {
  final String nama;
  final String nim;
  final String jurusan;

  const Student({
    required this.nama,
    required this.nim,
    required this.jurusan,
  });

  Map<String, String> toMap(String role) {
    return {
      'nama': nama,
      'nim': nim,
      'role': role,
      'jurusan': jurusan,
    };
  }
}
