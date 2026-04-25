# Tuple itu hampir sama seperti list, tapi dia immutable (Tidak bisa diubah setekah di deklarasikan)

tup_1 = (1, 2, 3)
print(tup_1)

#Mengakses tuple 
print(f"Item yang ada pada indeks 0 : {tup_1[0]}")
print(f"Item yang ada pada indeks 0 : {tup_1[-1]}")

# Update taple
# tup_1[0] = 10
tup_2 = tup_1[:2]
print(tup_2)
list_tup_1 = list(tup_1)
updated_list = [value ** 2 for value in list_tup_1]
updated_tuple = tuple(updated_list)
print(updated_tuple)

# Unpack tupple 
tup_hari = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")
*a,c,d,f,g = tup_hari
print(a)

# Looping pada tuple 
for item in tup_hari:
    print(item)

print("\nLooping dengan While")
indeks = 0
while indeks < len(tup_hari):
    print(tup_hari[indeks])
    indeks += 1
    
print("\nJebakan")
bukan_tuple = ("Hallo")
tuple_benar = ("Hallo",) # ada komanya

print(f"Tanpa koma : {type(bukan_tuple)}") # string
print(f"Dengan koma : {type(tuple_benar)}") # tuple

# Method pada tuple
print()
tup_3 = (1, 2, 3, 4, 5, 1, 2)
print(f"Jumlah angka 1 pada tup_3 : {tup_3.count(1)}")
print(f"Indeks angka 4 pada tup_3 : {tup_3.index(4)}")

lokasi_toko = {
    (-6.200000, 106.816666): "Jakarta", # tuple sebagai key pada dictionary
    (-6.914744, 107.609810): "Bandung",
    (-7.250445, 112.768845): "Surabaya"
}

koordinat = (-6.200000, 106.816666)
print(f"Lokasi toko pada koordinat {koordinat} : {lokasi_toko[koordinat]}")


# FUngsi ZIP (Menggabungkan data dari beberapa iterable menjadi satu iterable yang berisi tuple)
print()
nama_produk = ["Laptop", "Smartphone", "Tablet"]
harga_produk = [1000, 500 ,300]

# 1. Gabungkan dulu dengan zip()
# Hasilnya adalah iterator, jadi harus diubah ke list atau tuple
produk_tergabung = zip(nama_produk, harga_produk)
produk = dict(produk_tergabung) # bisa juga langsung diubah ke dict untuk membuat dictionary dari dua list  
print(produk_tergabung)
print(list(produk_tergabung))

# looping dengan zip
for produk, harga in zip(nama_produk, harga_produk):
    print(f"Produk: {produk}, Harga: {harga}")
