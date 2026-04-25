class Buku:
    def __init__(self, judul):
        self.judul = judul
        self.status = "Tersedia"
#
class Perpustakaan:
    def __init__(self):
        self.koleksi = []

    def tambah_buku(self, judul):
        buku_baru = Buku(judul)
        self.koleksi.append(buku_baru)
        print(f"Buku '{judul}' berhasil ditambahkan.")

    def cari_buku(self, judul_dicari):
        for buku in self.koleksi:
            if buku.judul.lower() == judul_dicari.lower():
                print(f"Buku '{judul_dicari}' ditemukan. Status: {buku.status}")
                return buku
        return None

    def pinjam_buku(self, judul):
        buku = self.cari_buku(judul)

        if buku is None:
            print(f"Buku '{judul}' tidak ditemukan di perpustakaan.")
        elif buku.status == "Dipinjam":
            print(f"Buku '{judul}' sedang dipinjam orang lain.")
        else:
            buku.status = "Dipinjam"
            print(f"Berhasil meminjam buku '{buku.judul}'.")

    def kembalikan_buku(self, judul):
        buku = self.cari_buku(judul)

        if buku is None:
            print(f"Buku '{judul}' bukan milik perpustakaan ini.")
        elif buku.status == "Tersedia":
            print(f"Buku '{judul}' sudah ada di rak (tidak sedang dipinjam).")
        else:
            buku.status = "Tersedia"
            print(f"Terima kasih, buku '{buku.judul}' berhasil dikembalikan.")


perpus = Perpustakaan()

perpus.tambah_buku("Harry Potter")
perpus.tambah_buku("Laskar Pelangi")
print("-" * 30)

print(perpus.cari_buku("Harry Potter"))
print(perpus.cari_buku("Naruto"))
print("-" * 30)

perpus.pinjam_buku("Harry Potter")
perpus.pinjam_buku("Harry Potter")
perpus.pinjam_buku("Naruto")

# print("-" * 30)


# perpus.kembalikan_buku("Harry Potter")
# perpus.kembalikan_buku("Harry Potter")