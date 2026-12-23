# ============================================================
# PROYEK AKHIR STRUKTUR DATA - KELOMPOK 5
# SISTEM KASIR DAN MANAJEMEN ANTREAN WARKOP WALIKOTA
#
# ANGGOTA 1: NAZILA RAHMI
# Modul 1: Singly Linked List Katalog Menu (reverse_list)
# Modul 3A: Stack Undo Item
#
# ANGGOTA 2: HIKMA RAMADHANI
# Modul 2: Priority Queue Antrean Dapur
# Modul 3B: Doubly Linked List Riwayat Struk
#
# ANGGOTA 3: SITI RAMADHANI
# Modul 4: Quick Sort Menu dan Laporan Omzet
#
# CATATAN:
# Seluruh struktur data dibuat manual.
# Tidak menggunakan import, dict, set, sorted,
# list.sort(), queue.Queue, atau list.pop(0).
# ============================================================


# ============================================================
# MODUL 1 - NAZILA RAHMI
# SINGLY LINKED LIST KATALOG MENU
# ============================================================

class NazilaMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class NazilaMenuLinkedList:

    def __init__(self):
        self.head = None

    # Menambahkan menu ke akhir Linked List
    def nazila_tambah_menu(self, kode, nama, kategori, harga, stok):
        node_baru = NazilaMenuNode(
            kode, nama, kategori, harga, stok
        )

        if self.head is None:
            self.head = node_baru
            return

        bantu = self.head

        while bantu.next is not None:
            bantu = bantu.next

        bantu.next = node_baru

    # Mencari menu berdasarkan kode
    def nazila_cari_menu(self, kode):
        bantu = self.head

        while bantu is not None:
            if bantu.kode == kode:
                return bantu

            bantu = bantu.next

        return None

    # Menampilkan katalog menu
    def nazila_tampilkan_menu(self):
        print("\n========== KATALOG MENU ==========")
        print("KODE | NAMA MENU | KATEGORI | HARGA | STOK")

        bantu = self.head

        if bantu is None:
            print("Katalog masih kosong.")
            return

        while bantu is not None:
            print("----------------------------------")
            print("Kode     :", bantu.kode)
            print("Nama     :", bantu.nama)
            print("Kategori :", bantu.kategori)
            print("Harga    : Rp", bantu.harga)
            print("Stok     :", bantu.stok)

            bantu = bantu.next

    # Mengurangi stok menu
    def nazila_kurangi_stok(self, kode, jumlah):
        menu = self.nazila_cari_menu(kode)

        if menu is None:
            print("Menu tidak ditemukan.")
            return False

        if menu.stok < jumlah:
            print("Stok tidak mencukupi.")
            return False

        menu.stok = menu.stok - jumlah
        return True

    # Mengembalikan stok jika item di-undo
    def nazila_tambah_stok(self, kode, jumlah):
        menu = self.nazila_cari_menu(kode)

        if menu is not None:
            menu.stok = menu.stok + jumlah
