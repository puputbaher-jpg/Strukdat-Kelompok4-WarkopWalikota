# =====================================================================
# PROYEK AKHIR STRUKTUR DATA - WARKOP WALIKOTA | KELOMPOK 4 (Syahrir & Puput)
# PEMBAGIAN MODUL (2 ORANG):
#  SYAHRIR (Front-Office & Input)
#    Modul 1  : Katalog Menu & Stok - Singly Linked List (+ syahrir_restock_menu)
#    Modul 3A : Fitur Undo Item - Stack manual (push/pop) + program utama kasir
#  PUPUT (Dapur, Riwayat & Laporan)
#    Modul 2  : Antrean Dapur - Circular Queue array/list manual, kapasitas 5
#    Modul 3B : Riwayat Struk - Doubly Linked List (prev & next)
#    Modul 4  : Merge Sort manual (menu Harga Termahal & laporan Omzet
#               Terbesar) + File I/O laporan_warkop_walikota.txt
# Aturan: tanpa baris impor, tanpa fungsi urut bawaan, tanpa kamus/himpunan.
# Catatan: __init__ adalah nama khusus Python sehingga tidak diberi awalan.
# =====================================================================

def syahrir_rp(angka):
    s = str(angka)
    hasil = ""
    for i in range(len(s)):
        if i > 0 and i % 3 == 0:
            hasil = "." + hasil
        hasil = s[len(s) - 1 - i] + hasil
    return "Rp " + hasil

def syahrir_pad(teks, lebar):
    teks = str(teks)
    return teks + " " * (lebar - len(teks))

def syahrir_angka(pesan):
    teks = input(pesan).strip()
    return int(teks) if teks.isdigit() else -1


# ================= MODUL 1 (SYAHRIR): SINGLY LINKED LIST =================
class SyahrirMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode, self.nama, self.kategori, self.harga, self.stok = kode, nama, kategori, harga, stok
        self.next = None

class SyahrirMenuLinkedList:
    def __init__(self):
        self.head = None

    def syahrir_tambah_menu(self, kode, nama, kategori, harga, stok):
        baru = SyahrirMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = baru
            return
        bantu = self.head
        while bantu.next is not None:
            bantu = bantu.next
        bantu.next = baru

    def syahrir_cari_menu(self, kode):
        bantu = self.head
        while bantu is not None and bantu.kode != kode:
            bantu = bantu.next
        return bantu

    def syahrir_kurangi_stok(self, kode, qty):
        node = self.syahrir_cari_menu(kode)
        if node is None or node.stok < qty:
            return False
        node.stok = node.stok - qty
        return True

    def syahrir_restock_menu(self, kode, jumlah):
        node = self.syahrir_cari_menu(kode)
        if node is None:
            return False
        node.stok = node.stok + jumlah
        return True

    def syahrir_tampilkan_katalog(self):
        print("\n" + "=" * 68)
        print(syahrir_pad("KODE", 7) + syahrir_pad("NAMA MENU", 27) + syahrir_pad("KATEGORI", 11) +
              syahrir_pad("HARGA", 13) + "STOK")
        print("-" * 68)
        bantu = self.head
        while bantu is not None:
            print(syahrir_pad(bantu.kode, 7) + syahrir_pad(bantu.nama, 27) + syahrir_pad(bantu.kategori, 11) +
                  syahrir_pad(syahrir_rp(bantu.harga), 13) + str(bantu.stok) + " porsi")
            bantu = bantu.next
        print("=" * 68)


# ================= MODUL 3A (SYAHRIR): STACK UNDO / KERANJANG =================
class SyahrirItemNode:
    def __init__(self, kode, nama, harga, qty):
        self.kode, self.nama, self.harga, self.qty = kode, nama, harga, qty
        self.next = None

class SyahrirUndoStack:
    def __init__(self):
        self.top = None

    def syahrir_push(self, kode, nama, harga, qty):
        baru = SyahrirItemNode(kode, nama, harga, qty)
        baru.next = self.top
        self.top = baru

    def syahrir_pop(self):
        node = self.top
        if node is not None:
            self.top = node.next
            node.next = None
        return node

    def syahrir_hitung(self, jenis):
        # jenis "porsi" = jumlah porsi, selain itu = total harga
        hasil = 0
        bantu = self.top
        while bantu is not None:
            hasil = hasil + (bantu.qty if jenis == "porsi" else bantu.harga * bantu.qty)
            bantu = bantu.next
        return hasil

    def syahrir_teks_item(self):
        hasil = ""
        bantu = self.top
        while bantu is not None:     # top = terbaru, jadi disisipkan di depan
            hasil = ("  - " + str(bantu.qty) + "x " + bantu.nama + " = " +
                     syahrir_rp(bantu.harga * bantu.qty) + "\n") + hasil
            bantu = bantu.next
        return hasil

