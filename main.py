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

    # Membalik urutan Linked List secara manual
    def nazila_reverse_list(self):
        sebelumnya = None
        sekarang = self.head

        while sekarang is not None:
            berikutnya = sekarang.next

            sekarang.next = sebelumnya

            sebelumnya = sekarang
            sekarang = berikutnya

        self.head = sebelumnya

        print("Urutan katalog berhasil dibalik.")

    # Mengambil data menu ke list sementara untuk Quick Sort
    def nazila_ambil_data_menu(self):
        data = []
        bantu = self.head

        while bantu is not None:
            data.append(bantu)
            bantu = bantu.next

        return data


# ============================================================
# MODUL 3A - NAZILA RAHMI
# STACK MANUAL UNTUK FITUR UNDO ITEM
# ============================================================

class NazilaStackNode:
    def __init__(self, item):
        self.item = item
        self.next = None


class NazilaUndoStack:

    def __init__(self):
        self.top = None

    # Memasukkan item ke Stack
    def nazila_push(self, item):
        node_baru = NazilaStackNode(item)

        node_baru.next = self.top
        self.top = node_baru

    # Mengeluarkan item paling atas dari Stack
    def nazila_pop(self):
        if self.top is None:
            return None

        item = self.top.item
        self.top = self.top.next

        return item

    # Melihat item paling atas
    def nazila_peek(self):
        if self.top is None:
            return None

        return self.top.item

    # Memeriksa Stack kosong
    def nazila_is_empty(self):
        return self.top is None







# MODUL 2 - HIKMA RAMADHANI

class HikmaOrder:
    def __init__(self, nomor, items, total, prioritas):
        self.nomor = nomor
        self.items = items
        self.total = total
        self.prioritas = prioritas

class HikmaQueueNode:
    def __init__(self, order):
        self.order = order
        self.next = None


class HikmaPriorityQueue:

    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah_pesanan = 0

    def hikma_enqueue(self, order):
        node_baru = HikmaQueueNode(order)

        self.jumlah_pesanan += 1

        # Setiap pesanan ketiga mendapatkan prioritas
        if self.jumlah_pesanan % 3 == 0:
            order.prioritas = True

            if self.head is None:
                self.head = node_baru
                self.tail = node_baru
            else:
                node_baru.next = self.head
                self.head = node_baru

            print("Pesanan ke-", self.jumlah_pesanan,
                  "mendapatkan PRIORITAS!")

        else:
            order.prioritas = False

            if self.head is None:
                self.head = node_baru
                self.tail = node_baru
            else:
                self.tail.next = node_baru
                self.tail = node_baru

            print("Pesanan berhasil masuk antrean dapur.")

    def hikma_dequeue(self):
        if self.head is None:
            return None

        order = self.head.order
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        return order

    def hikma_peek(self):
        if self.head is None:
            return None

        return self.head.order

    def hikma_tampilkan_antrean(self):
        print("\n========== ANTREAN DAPUR ==========")

        bantu = self.head

        if bantu is None:
            print("Belum ada antrean.")
            return

        while bantu is not None:
            order = bantu.order

            print("----------------------------------")
            print("Nomor Pesanan :", order.nomor)
            print("Total         : Rp", order.total)

            if order.prioritas:
                print("Status        : PRIORITAS")
            else:
                print("Status        : Reguler")

            bantu = bantu.next



# ============================================================
# MODUL 3B - HIKMA RAMADHANI
# DOUBLY LINKED LIST RIWAYAT STRUK
# ============================================================

class HikmaReceiptNode:

    def __init__(self, order):
        self.order = order
        self.prev = None
        self.next = None


class HikmaReceiptHistory:

    def __init__(self):
        self.head = None
        self.tail = None

    # Menambahkan struk ke riwayat
    def hikma_tambah_struk(self, order):
        node_baru = HikmaReceiptNode(order)

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            node_baru.prev = self.tail
            self.tail = node_baru

    # Menampilkan riwayat maju
    def hikma_riwayat_maju(self):
        print("\n========== RIWAYAT STRUK MAJU ==========")
        bantu = self.head

        if bantu is None:
            print("Belum ada riwayat struk.")
            return

        while bantu is not None:
            print("Pesanan:", bantu.order.nomor)
            print("Total : Rp", bantu.order.total)
            bantu = bantu.next

    # Menampilkan riwayat mundur
    def hikma_riwayat_mundur(self):
        print("\n========== RIWAYAT STRUK MUNDUR ==========")
        bantu = self.tail

        if bantu is None:
            print("Belum ada riwayat struk.")
            return

        while bantu is not None:
            print("Pesanan:", bantu.order.nomor)
            print("Total : Rp", bantu.order.total)
            bantu = bantu.prev

    # Mengambil seluruh transaksi untuk laporan
    def hikma_ambil_transaksi(self):
        data = []
        bantu = self.head

        while bantu is not None:
            data.append(bantu.order)
            bantu = bantu.next

        return data































# ============================================================
# MODUL 4 - SITI RAMADHANI
# QUICK SORT MANUAL
# ============================================================

class SitiQuickSort:

    # QUICK SORT BERDASARKAN KODE MENU ASCENDING
    def siti_quick_sort_menu(self, data, rendah, tinggi):

        if rendah < tinggi:

            posisi = self.siti_partition_menu(
                data, rendah, tinggi
            )

            self.siti_quick_sort_menu(
                data, rendah, posisi - 1
            )

            self.siti_quick_sort_menu(
                data, posisi + 1, tinggi
            )

    # PARTITION MENU
    def siti_partition_menu(self, data, rendah, tinggi):

        pivot = data[tinggi].kode
        i = rendah - 1

        for j in range(rendah, tinggi):

            if data[j].kode <= pivot:

                i = i + 1

                sementara = data[i]
                data[i] = data[j]
                data[j] = sementara

        sementara = data[i + 1]
        data[i + 1] = data[tinggi]
        data[tinggi] = sementara

        return i + 1

    # QUICK SORT OMZET TERBESAR
    def siti_quick_sort_omzet(self, data, rendah, tinggi):

        if rendah < tinggi:

            posisi = self.siti_partition_omzet(
                data, rendah, tinggi
            )

            self.siti_quick_sort_omzet(
                data, rendah, posisi - 1
            )

            self.siti_quick_sort_omzet(
                data, posisi + 1, tinggi
            )

    # PARTITION OMZET DESCENDING
    def siti_partition_omzet(self, data, rendah, tinggi):

        pivot = data[tinggi].total
        i = rendah - 1

        for j in range(rendah, tinggi):

            if data[j].total >= pivot:

                i = i + 1

                sementara = data[i]
                data[i] = data[j]
                data[j] = sementara

        sementara = data[i + 1]
        data[i + 1] = data[tinggi]
        data[tinggi] = sementara

        return i + 1

    # Menampilkan menu yang sudah diurutkan
    def siti_tampilkan_menu_urut(self, data):

        print("\n========== MENU BERDASARKAN KODE ==========")

        for menu in data:

            print(
                menu.kode,
                "-",
                menu.nama,
                "- Rp",
                menu.harga
            )

    # Membuat laporan omzet ke file TXT
    def siti_buat_laporan(self, data):

        self.siti_quick_sort_omzet(
            data, 0, len(data) - 1
        )

        total_seluruh = 0

        file = open(
            "laporan_warkop_walikota.txt",
            "w"
        )

        file.write("====================================\n")
        file.write("       LAPORAN WARKOP WALIKOTA\n")
        file.write("====================================\n\n")

        file.write("DAFTAR TRANSAKSI OMZET TERBESAR\n\n")

        for order in data:

            file.write(
                "Nomor Pesanan: "
                + str(order.nomor)
                + "\n"
            )

            file.write(
                "Total Omzet: Rp "
                + str(order.total)
                + "\n"
            )

            file.write("------------------------------------\n")

            total_seluruh = total_seluruh + order.total

        file.write("\nTOTAL OMZET: Rp " + str(total_seluruh))

        file.close()

        print("\n========== REKAP OMZET ==========")

        for order in data:

            print(
                "Pesanan",
                order.nomor,
                ": Rp",
                order.total
            )

        print("----------------------------------")
        print("TOTAL OMZET: Rp", total_seluruh)

        print("\nLaporan berhasil disimpan ke:")
        print("laporan_warkop_walikota.txt")






































































































































































# ============================================================
# PROGRAM UTAMA - INTEGRASI SELURUH MODUL
# ============================================================

def program_utama():

    # Membuat objek struktur data
    katalog = NazilaMenuLinkedList()

    undo_stack = NazilaUndoStack()

    antrean = HikmaPriorityQueue()
    riwayat = HikmaReceiptHistory()
    sorting = SitiQuickSort()

    nomor_pesanan = 1







    # Inisialisasi data master menu dari dosen
    katalog.nazila_tambah_menu(
        104, "Kopi Susu Gula Aren", "Minuman", 15000, 10
    )

    katalog.nazila_tambah_menu(
        102, "Es Teh Tarik", "Minuman", 12000, 8
    )

    katalog.nazila_tambah_menu(
        107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5
    )

    katalog.nazila_tambah_menu(
        101, "Jalangkote (isi 3)", "Makanan", 10000, 12
    )

    keranjang = []

    
    while True:

        print("\n========================================")
        print("           WARKOP WALIKOTA")
        print("       SISTEM KASIR DAN DAPUR")
        print("========================================")

        print("1. Tampilkan Katalog Menu")
        print("2. Tambah Item ke Pesanan")
        print("3. Undo Item Pesanan")
        print("4. Lihat Keranjang")
        print("5. Kirim Pesanan ke Antrean Dapur")
        print("6. Lihat Antrean Dapur")
        print("7. Proses Pesanan Dapur")
        print("8. Lihat Riwayat Struk")
        print("9. Urutkan Menu (Quick Sort)")
        print("10. Balik Urutan Katalog")
        print("11. Tutup Kasir dan Buat Laporan")
        print("0. Keluar")

        pilihan = input("\nPilih menu: ")

        # ==========================================
        # 1. TAMPILKAN KATALOG
        # ==========================================

        if pilihan == "1":

            katalog.nazila_tampilkan_menu()

        # ==========================================
        # 2. TAMBAH ITEM PESANAN
        # ==========================================

        elif pilihan == "2":

            katalog.nazila_tampilkan_menu()

            try:

                kode = int(input("\nMasukkan kode menu: "))
                jumlah = int(input("Masukkan jumlah: "))

                if jumlah <= 0:
                    print("Jumlah harus lebih dari nol.")

                else:

                    menu = katalog.nazila_cari_menu(kode)

                    if menu is None:

                        print("Menu tidak ditemukan.")

                    elif menu.stok < jumlah:

                        print("Stok tidak mencukupi.")

                    else:

                        berhasil = katalog.nazila_kurangi_stok(
                            kode, jumlah
                        )

                        if berhasil:

                            item = [
                                kode,
                                menu.nama,
                                jumlah,
                                menu.harga,
                                menu.harga * jumlah
                            ]

                            keranjang.append(item)


                            undo_stack.nazila_push(item)

                            print("Item berhasil ditambahkan.")
                            print("Subtotal: Rp", item[4])

            except ValueError:

                print("Input harus berupa angka.")

     # ==========================================
        # 3. UNDO ITEM
        # ==========================================

        elif pilihan == "3":

            item = undo_stack.nazila_pop()

            if item is None:

                print("Tidak ada item yang bisa di-undo.")

            else:

                del keranjang[len(keranjang) - 1]

                katalog.nazila_tambah_stok(
                    item[0], item[2]
                )

                print("Item berhasil dibatalkan:")
                print(item[1])
   
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # ==========================================
        # 4. LIHAT KERANJANG
        # ==========================================

        elif pilihan == "4":

            print("\n========== KERANJANG ==========")

            if len(keranjang) == 0:

                print("Keranjang kosong.")

            else:

                total = 0

                for item in keranjang:

                    print("----------------------------")
                    print("Nama   :", item[1])
                    print("Jumlah :", item[2])
                    print("Harga  : Rp", item[3])
                    print("Subtotal: Rp", item[4])

                    total = total + item[4]

                print("----------------------------")
                print("TOTAL: Rp", total)


        # ==========================================
        # 5. KIRIM PESANAN KE DAPUR
        # ==========================================

        elif pilihan == "5":



            if len(keranjang) == 0:
                print("Keranjang masih kosong.")

            else:
                total = 0

                for item in keranjang:
                    total = total + item[4]

                items_pesanan = []

                for item in keranjang:
                    items_pesanan.append(item)

                order = HikmaOrder(
                    nomor_pesanan,
                    items_pesanan,
                    total,
                    False
                )

                antrean.hikma_enqueue(order)

                print("Nomor pesanan:", nomor_pesanan)
                print("Total pembayaran: Rp", total)

                nomor_pesanan = nomor_pesanan + 1

                keranjang = []
                undo_stack = NazilaUndoStack()


        # ==========================================
        # 6. LIHAT ANTREAN
        # ==========================================

        elif pilihan == "6":

            antrean.hikma_tampilkan_antrean()

        # ==========================================
        # 7. PROSES PESANAN DAPUR
        # ==========================================

        elif pilihan == "7":

            order = antrean.hikma_dequeue()

            if order is None:
                print("Tidak ada pesanan dalam antrean.")

            else:
                print("\n========== PESANAN DIPROSES ==========")
                print("Nomor Pesanan:", order.nomor)

                for item in order.items:
                    print(item[1], "x", item[2])

                print("Total: Rp", order.total)
                print("Pesanan selesai diproses.")

                # Menyimpan struk lunas ke DLL
                riwayat.hikma_tambah_struk(order)

        # ==========================================
        # 8. RIWAYAT STRUK
        # ==========================================

        elif pilihan == "8":

            print("\n1. Riwayat Maju")
            print("2. Riwayat Mundur")

            arah = input("Pilih arah: ")

            if arah == "1":
                riwayat.hikma_riwayat_maju()

            elif arah == "2":
                riwayat.hikma_riwayat_mundur()

            else:
                print("Pilihan tidak tersedia.")

        
        # ==========================================
        # 9. QUICK SORT MENU ASCENDING
        # ==========================================

        elif pilihan == "9":

            data_menu = katalog.nazila_ambil_data_menu()

            sorting.siti_quick_sort_menu(
                data_menu,
                0,
                len(data_menu) - 1
            )

            sorting.siti_tampilkan_menu_urut(data_menu)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
             # ==========================================
        # 10. REVERSE LINKED LIST
        # ==========================================

        elif pilihan == "10":

            katalog.nazila_reverse_list()

            katalog.nazila_tampilkan_menu()
   
        
        # ==========================================
        # 11. TUTUP KASIR DAN LAPORAN
        # ==========================================

        elif pilihan == "11":

            print("\n========== TUTUP KASIR ==========")

            if len(keranjang) > 0:

                print(
                    "Masih ada item dalam keranjang."
                )

                print(
                    "Selesaikan atau batalkan item "
                    "sebelum menutup kasir."
                )

            else:

                if antrean.head is not None:

                    print(
                        "Masih ada pesanan yang belum "
                        "diproses dapur."
                    )

                    print(
                        "Proses seluruh pesanan terlebih "
                        "dahulu sebelum membuat laporan."
                    )

                else:

                    transaksi = riwayat.hikma_ambil_transaksi()

                    sorting.siti_buat_laporan(transaksi)

                    print("\nKasir berhasil ditutup.")

                    break
        # ==========================================
        # 0. KELUAR
        # ==========================================

        elif pilihan == "0":

            print("Terima kasih telah menggunakan Warkop Walikota.")

            break

        else:

            print("Pilihan tidak valid.")


# ============================================================
# MENJALANKAN PROGRAM
# ============================================================

if __name__ == "__main__":

    program_utama()










































































































































