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

# ================= DATA TRANSAKSI (PUPUT) =================
class PuputTransaksi:
    def __init__(self, nomor, pelanggan, total, porsi, ringkasan, bayar):
        self.nomor, self.pelanggan, self.total = nomor, pelanggan, total
        self.porsi, self.ringkasan, self.bayar = porsi, ringkasan, bayar


# ================= MODUL 2 (PUPUT): CIRCULAR QUEUE, KAPASITAS 5 =================
class PuputCircularQueue:
    def __init__(self, kapasitas=5):
        self.kapasitas = kapasitas
        self.data = [None] * kapasitas
        self.front = 0
        self.rear = -1
        self.jumlah = 0

    def puput_enqueue(self, transaksi):
        if self.jumlah == self.kapasitas:
            return False
        self.rear = (self.rear + 1) % self.kapasitas
        self.data[self.rear] = transaksi
        self.jumlah = self.jumlah + 1
        return True

    def puput_dequeue(self):
        if self.jumlah == 0:
            return None
        item = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.kapasitas
        self.jumlah = self.jumlah - 1
        return item

    def puput_peek(self):
        return self.data[self.front] if self.jumlah > 0 else None

    def puput_tampilkan_antrean(self):
        print("\nANTREAN DAPUR " + str(self.jumlah) + "/" + str(self.kapasitas) +
              " | front=" + str(self.front) + " rear=" + str(self.rear))
        for i in range(self.kapasitas):
            t = self.data[i]
            print("  slot[" + str(i) + "] " + ("(kosong)" if t is None else
                  "#" + str(t.nomor) + " " + t.pelanggan + " - " + str(t.porsi) + " porsi"))


# ================= MODUL 3B (PUPUT): DOUBLY LINKED LIST =================
class PuputStrukNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class PuputRiwayatDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.saat_ini = None

    def puput_tambah_struk(self, transaksi):
        baru = PuputStrukNode(transaksi)
        if self.head is None:
            self.head = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
        self.tail = baru
        self.saat_ini = baru

    def puput_geser(self, arah):
        # arah 1 = maju (next), selain itu mundur (prev)
        tujuan = self.saat_ini.next if arah == 1 else self.saat_ini.prev
        if tujuan is None:
            return False
        self.saat_ini = tujuan
        return True


# ================= MODUL 4 (PUPUT): MERGE SORT MANUAL =================
class PuputOmzetNode:
    def __init__(self, transaksi):
        self.transaksi = transaksi
        self.next = None

class PuputMergeSort:
    def puput_kunci(self, node, mode):
        return node.harga if mode == "menu" else node.transaksi.total

    def puput_gabung(self, a, b, mode):
        awal = PuputOmzetNode(None)          # node bantu
        ekor = awal
        while a is not None and b is not None:
            if self.puput_kunci(a, mode) <= self.puput_kunci(b, mode):   # Descending
                ekor.next = a
                a = a.next
            else:
                ekor.next = b
                b = b.next
            ekor = ekor.next
        ekor.next = a if a is not None else b
        return awal.next

    def puput_merge_sort(self, head, mode):
        if head is None or head.next is None:
            return head
        lambat, cepat = head, head.next
        while cepat is not None and cepat.next is not None:   # cari tengah
            lambat = lambat.next
            cepat = cepat.next.next
        kanan = lambat.next
        lambat.next = None                                     # belah list
        return self.puput_gabung(self.puput_merge_sort(head, mode),
                                 self.puput_merge_sort(kanan, mode), mode)


# ================= PANEL DAPUR, RIWAYAT & LAPORAN (PUPUT) =================
class PuputPanel:
    def __init__(self):
        self.antrean = PuputCircularQueue(5)
        self.riwayat = PuputRiwayatDLL()
        self.sorter = PuputMergeSort()

    def puput_cetak_struk(self, t):
        print("\n=== STRUK #" + str(t.nomor) + " | " + t.pelanggan + " ===\n" + t.ringkasan +
              "Total " + syahrir_rp(t.total) + " | Bayar " + syahrir_rp(t.bayar) +
              " | Kembali " + syahrir_rp(t.bayar - t.total))

    def puput_menu_antrean(self):
        pilih = input("[1] Tampilkan [2] Peek [3] Proses/Dequeue: ").strip()
        if pilih == "1":
            self.antrean.puput_tampilkan_antrean()
        elif pilih == "2":
            depan = self.antrean.puput_peek()
            print("Antrean kosong." if depan is None else "Terdepan: #" + str(depan.nomor) + " " + depan.pelanggan)
        elif pilih == "3":
            selesai = self.antrean.puput_dequeue()
            print("Antrean kosong." if selesai is None else "Pesanan #" + str(selesai.nomor) + " selesai.")

    def puput_menu_riwayat(self):
        while self.riwayat.saat_ini is not None:
            self.puput_cetak_struk(self.riwayat.saat_ini.data)
            pilih = input("[P] Mundur  [N] Maju  [K] Kembali: ").strip().upper()
            if pilih == "K":
                return
            if pilih in ("P", "N") and not self.riwayat.puput_geser(1 if pilih == "N" else 0):
                print("Sudah di ujung riwayat.")
        print("Belum ada struk lunas.")

    def puput_simpan_laporan(self):
        awal = None
        akhir = None
        bantu = self.riwayat.head
        while bantu is not None:                 # salin transaksi ke list yang diurutkan
            baru = PuputOmzetNode(bantu.data)
            if awal is None:
                awal = baru
            else:
                akhir.next = baru
            akhir = baru
            bantu = bantu.next
        urut = self.sorter.puput_merge_sort(awal, "omzet")
        teks = "LAPORAN WARKOP WALIKOTA - Omzet Terbesar (Merge Sort)\n" + "=" * 50 + "\n"
        omzet = 0
        rank = 1
        while urut is not None:
            t = urut.transaksi
            teks = teks + str(rank) + ". #" + str(t.nomor) + " " + t.pelanggan + " | " + \
                syahrir_rp(t.total) + " | " + str(t.porsi) + " porsi\n" + t.ringkasan
            omzet = omzet + t.total
            rank = rank + 1
            urut = urut.next
        teks = teks + "=" * 50 + "\nTransaksi: " + str(rank - 1) + " | TOTAL OMZET: " + syahrir_rp(omzet) + "\n"
        with open("laporan_warkop_walikota.txt", "w", encoding="utf-8") as berkas:
            berkas.write(teks)
        print("\n" + teks + ">> Tersimpan di laporan_warkop_walikota.txt")


# ================= PROGRAM UTAMA (SYAHRIR) =================
class SyahrirKasirApp:
    def __init__(self):
        self.katalog = SyahrirMenuLinkedList()
        self.keranjang = SyahrirUndoStack()
        self.puput = PuputPanel()
        self.nomor = 1
        self.katalog.syahrir_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
        self.katalog.syahrir_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
        self.katalog.syahrir_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
        self.katalog.syahrir_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 2)

    def syahrir_tambah_item(self):
        self.katalog.syahrir_tampilkan_katalog()
        node = self.katalog.syahrir_cari_menu(syahrir_angka("Kode menu : "))
        qty = syahrir_angka("Jumlah    : ")
        if node is None or qty <= 0:
            print("Kode/jumlah tidak valid.")
        elif not self.katalog.syahrir_kurangi_stok(node.kode, qty):
            print("Stok tidak cukup. Sisa: " + str(node.stok))
        else:
            self.keranjang.syahrir_push(node.kode, node.nama, node.harga, qty)
            print("Ditambahkan: " + str(qty) + "x " + node.nama)

    def syahrir_undo(self):
        item = self.keranjang.syahrir_pop()
        if item is None:
            print("Keranjang kosong.")
        else:
            self.katalog.syahrir_restock_menu(item.kode, item.qty)
            print("UNDO: " + str(item.qty) + "x " + item.nama + " dibatalkan, stok kembali.")

    def syahrir_bayar(self):
        antrean = self.puput.antrean
        total = self.keranjang.syahrir_hitung("total")
        if total == 0:
            print("Keranjang kosong.")
            return
        if antrean.jumlah == antrean.kapasitas:
            print("Antrean dapur PENUH (maks 5). Proses dulu lewat menu 7.")
            return
        print("\n" + self.keranjang.syahrir_teks_item() + "Total: " + syahrir_rp(total))
        nama = input("Nama pelanggan: ").strip()
        bayar = syahrir_angka("Uang dibayar: ")
        if bayar < total:
            print("Uang kurang. Pembayaran dibatalkan.")
            return
        t = PuputTransaksi(self.nomor, nama if nama != "" else "Pelanggan " + str(self.nomor), total,
                           self.keranjang.syahrir_hitung("porsi"), self.keranjang.syahrir_teks_item(), bayar)
        antrean.puput_enqueue(t)
        self.puput.riwayat.puput_tambah_struk(t)
        self.syahrir_kosongkan(False)
        self.nomor = self.nomor + 1
        self.puput.puput_cetak_struk(t)

    def syahrir_kosongkan(self, kembalikan_stok):
        while self.keranjang.top is not None:
            item = self.keranjang.syahrir_pop()
            if kembalikan_stok:
                self.katalog.syahrir_restock_menu(item.kode, item.qty)

    def syahrir_jalankan(self):
        while True:
            print("\n=== KASIR WARKOP WALIKOTA (KELOMPOK 4) ===")
            print("1.Katalog 2.Menu termahal(Merge Sort) 3.Tambah item 4.Undo 5.Keranjang")
            print("6.Bayar 7.Antrean dapur 8.Riwayat struk 9.Restock 0.TUTUP KASIR")
            pilih = input("Pilih: ").strip()
            if pilih == "1":
                self.katalog.syahrir_tampilkan_katalog()
            elif pilih == "2":     # urut langsung pada node katalog (relink pointer)
                self.katalog.head = self.puput.sorter.puput_merge_sort(self.katalog.head, "menu")
                self.katalog.syahrir_tampilkan_katalog()
            elif pilih == "3":
                self.syahrir_tambah_item()
            elif pilih == "4":
                self.syahrir_undo()
            elif pilih == "5":
                print("\n" + self.keranjang.syahrir_teks_item() + "Total: " + syahrir_rp(self.keranjang.syahrir_hitung("total")))
            elif pilih == "6":
                self.syahrir_bayar()
            elif pilih == "7":
                self.puput.puput_menu_antrean()
            elif pilih == "8":
                self.puput.puput_menu_riwayat()
            elif pilih == "9":
                ok = self.katalog.syahrir_restock_menu(syahrir_angka("Kode menu : "), syahrir_angka("Tambah stok: "))
                print("Restock berhasil." if ok else "Kode tidak ditemukan.")
            elif pilih == "0":
                self.syahrir_kosongkan(True)       # keranjang belum dibayar dibatalkan
                self.puput.puput_simpan_laporan()
                return


def syahrir_main():
    SyahrirKasirApp().syahrir_jalankan()

if __name__ == "__main__":
    syahrir_main()
