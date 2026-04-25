judul = "pemrograman python adalah dasar yang penting"
nama_produk = "     Laptop Gaming     "
kode_barang = "123-ABC-887"

print("-" * 30)
print(f"judul : {judul}")
print(f"nama produk : {nama_produk}")
print(f"kode : {kode_barang}")

# mengubah menjadi kapital (UPPERCASE)
print(f"UPPERCASE : {judul.upper()}")
# mengubah menjadi huruf kecil (lower case)
print(f"UPPERCASE : {judul.lower()}")
#mengubah huruf pertama setiap kata menjadi kapital (Title Case)
print(f"UPPERCASE : {judul.title()}")

print(f"strip : {nama_produk}")

judul_baru = judul.split(" ")
print(f"split {judul_baru}")

cek_mulai = judul.startswith("pemrograman")
print(f"cek Mulai : {cek_mulai}")

cek_hanya_huruf =nama_produk.isalpha()
print(f" IS ALPA : {cek_hanya_huruf}")


cek_hanya_angk= kode_barang.replace("ABC", "ZYX")
print(cek_hanya_angk)