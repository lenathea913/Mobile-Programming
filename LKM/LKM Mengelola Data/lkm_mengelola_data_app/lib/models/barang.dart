class Barang {
  String kode;
  String nama;
  int stok;
  double harga;

  Barang({
    required this.kode,
    required this.nama,
    required this.stok,
    required this.harga,
  });

  double get nilaiTotal => stok * harga;
}
