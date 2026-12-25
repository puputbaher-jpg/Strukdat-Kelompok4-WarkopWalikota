# Strukdat-Kelompok4-WarkopWalikota

# Warkop Walikota: Sistem Kasir dan Antrean Dapur (CLI)

Proyek Akhir Mata Kuliah Struktur Data (Python), *Kelompok 4*.

Aplikasi kasir dan manajemen antrean dapur berbasis terminal, dibangun dengan Python OOP (class dan Node) tanpa import, dict, set, sort(), atau sorted().

## Pembagian Tugas (2 Anggota)

| Anggota | Peran | Modul | Awalan class/method |
|---|---|---|---|
| Moh. Syahrir | Front-Office & Input | Modul 1 (Singly Linked List), Modul 3A (Stack Undo), dan Program Utama Kasir | Syahrir / syahrir_ |
| Puput Aprianti | Dapur, Riwayat & Laporan | Modul 2 (Circular Queue), Modul 3B (Doubly Linked List), dan Modul 4 (Merge Sort & File I/O) | Puput / puput_ |

## Spesifikasi & Struktur Data

| Modul | Implementasi | Fitur Utama |
|---|---|---|
| 1. Katalog Menu & Stok | Singly Linked List | Tambah menu, cari menu, kurangi stok, syahrir_restock_menu(), tampilkan katalog |
| 2. Antrean Dapur | Circular Queue (list manual, kapasitas 5) | Enqueue pesanan, dequeue (proses), peek antrean terdepan, tampilkan slot antrean |
| 3A. Keranjang & Undo | Stack manual (LIFO) | Push item ke keranjang, pop untuk undo item (stok otomatis kembali), hitung total & porsi |
| 3B. Riwayat Struk | Doubly Linked List (prev & next) | Simpan struk lunas, navigasi mundur (P) dan maju (N) antar struk |
| 4. Sorting & Laporan | Merge Sort manual & File I/O | Urutkan menu harga termahal, laporan omzet terbesar ke laporan_warkop_walikota.txt |

## Data Menu Awal

| Kode | Nama Menu | Kategori | Harga | Stok |
|---|---|---|---|---|
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 2 |

## Fitur Menu Program

1. *Katalog* — Menampilkan daftar menu, harga, dan sisa stok.
2. *Menu termahal (Merge Sort)* — Mengurutkan katalog menu berdasarkan harga tertinggi.
3. *Tambah item* — Menambahkan pesanan ke keranjang dan mengurangi stok.
4. *Undo* — Membatalkan item terakhir di keranjang dan mengembalikan stok.
5. *Keranjang* — Melihat daftar pesanan saat ini dan total harga.
6. *Bayar* — Memproses pembayaran, mencetak struk, dan memasukkan pesanan ke antrean dapur.
7. *Antrean dapur* — Menampilkan slot antrean, melihat pesanan terdepan (peek), atau memproses pesanan (dequeue).
8. *Riwayat struk* — Menelusuri struk transaksi yang sudah lunas maju/mundur.
9. *Restock* — Menambah stok menu berdasarkan kode.
10. *TUTUP KASIR* — Membatalkan keranjang yang belum dibayar dan menyimpan rekap transaksi ke file laporan.

## Cara Menjalankan

```bash
python Warkop_walikota.py
