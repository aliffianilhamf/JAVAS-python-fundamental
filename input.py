# Input
# CARA PERTAMA
# nama_depan = input()

# print(f"Nama depan anda adalah {nama_depan}")

# Cara Kedua
# nama_belakang = input("Nama Belakang: ")

# print(f"Nama belakang anda adalah : {nama_belakang}")

# Menghitung Luas dan Keliling persegi panjang dengan inputan

# L = p x l
# K = 2 (p + l)

# 1. Ambil nilai dari inputan User dan masukkan ke variable panjang
# panjang = float(input("Masukkan panjang : "))
# 2. Ambil nilai dari inputan user dan masukkan ke variable lebar
# lebar = float(input("Masukkan lebar : "))
# 3. hitung Luas persegi panjang, menggunakan rumus diatas
# luas = panjang * lebar
# 4. Hitung Keliling persegi panjang, menggunakan rumus diatas
# keliling = 2 * (panjang + lebar)
# 5. Print menggunakan string literal (fstring) untuk menampilkan luas dan keliling dan juga variable panjang dan lebarnya.
# print(f"Persegi panjang dengan panjang {panjang}, dan lebar {lebar}, memiliki luas {luas}, dan keliling {keliling}")

# Shopping cart sederhana
# 1. ambil nilai inputan dari user dan masukkan ke variable barang
barang = input("Masukkan nama barang: ")
# 2. ambil nilai dari inputan user dan masukkan ke variable harga (jangan lupa untuk melakukan konversi tipe data)
harga = float(input("Masukkan harga barang: "))
# 3. ambil nilai dari inputan user dan masukkan ke variable jumlah (jangan lupa untuk melakukan konversi tipe data)
jumlah = int(input("Masukkan jumlah barang: "))
# 4. hitung totalnya dengan rumus total = harga x jumlah
total = harga * jumlah
# 5. Print menggunakan string literal (fstring) untuk menampilkan nama barang, harga barang, dan total yang harus dibayar.
print(f"Barang anda adalah : {barang}, yang berharga : {harga}, jumlahnya : {jumlah}, dan total harga : {total}")