nama = "Aliaffian"
nilai_pi = 3.14159265
harga_barang = 1250000
persetase_diskon = 0.15

# mengatur presisi jumlah angka di belakng koma
print(f"Nilai pi (2 angka dibelakgn koma): {nilai_pi:.2f}")

# koma sebagai pemisah ribuan
print(f"Harga barang : Rp {harga_barang:,.2f}")

# presentasi
print(f"diskon : {persetase_diskon:.0%}")

# perataan kolom
print(f"nama siswa (rata kiri) : '{nama:<10}'")
print(f"nama siswa (rata kiri) : '{nama:>10}'")