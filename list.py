# List adalah salah satu tipe data yang digunakan untuk menyimpan beberapa item dalam satu variabel. 
# List dibuat dengan menggunakan tanda kurung siku [] dan setiap item dipisahkan dengan koma. 
# List dapat menyimpan berbagai jenis data, termasuk angka, string, dan bahkan list lainnya.
# List itu mutable, artinya kita dapat mengubah isi dari list setelah
# Untuk mendapatkan nilai dari list, kita dapat menggunakan indeks. 
# Indeks dimulai dari 0 untuk item pertama, 1 untuk item kedua, dan seterusnya. 
# Kita juga dapat menggunakan indeks negatif untuk mengakses item dari akhir list.

# Contoh penggunaan list
my_list = [1, 2, 3, "Hello", True]

print(my_list)
    # Mendapatkan value dengan index
print(f"Isi dari my_list[0] : {my_list[0]}") # Output: 1
print(f"Isi dari my_list[3] : {my_list[3]}") # Output: Hello
print(f"Isi dari my_list[4] : {my_list[4]}") # Output: True
print(f"Isi dari my_list[-1] : {my_list[-1]} ") # Output: True
print(f"Isi dari my_list[-2] : {my_list[-2]}") # Output: Hello


# Latihan list ke dua
my_list2 = [1, 2, 3, "Hello", True,[10, 11]]
print(f"\n{my_list2}")
    # Mendapatkan value dengan index
print(f"Isi dari my_list2[0] : {my_list2[0]}")
print(f"Isi dari my_list2[3] : {my_list2[3]}") # Output: Hello
print(f"Isi dari my_list2[4] : {my_list2[4]}") # Output: True
print(f"Isi dari my_list2[-1][0] : {my_list2[-1][0]} ") # Output: 10
print(f"Isi dari my_list2[-2] : {my_list2[-2]}") # Output: True

# Akses index melebihi batas, akan error
# print(f"Isi dari my_list2[6] ; {my_list2[6]}")

# Latihan list ketiga
my_list3 = ["Ratna", 0, 2, 3, False, [8, 9], True]
    # Mendapatkan value dengan index
print(f"Isi dari my_list3[2] : {my_list3[2]}") # Dapatkan nilai 2
print(f"Isi dari my_list3[4] : {my_list3[4]}") # dapatkan nilai False
print(f"Isi dari my_list3[5] : {my_list3[5]}") # dapatkan nilai [8,9]
print(f"Isi dari my_list3[6] : {my_list3[6]}") # dapatkan nilai True

    # Mendapatkan value dengan slice
# [Start : Stop]
# Misal ingin mendapatkan data dari 0 sampai False
print(f"Isi dari my_list3[1:5] : {my_list3[1:5]}")
# print(f"Isi dari my_list3[-1:-4] : {my_list3[-1:4]}")

# MENGUBAH VALUE/ISI DARI LIST
print("\n","="*10, "MENGUBAH ISI DARI LIST", "="*10)
nama_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

print(nama_hari)

# Ubah senin jadi monday
nama_hari[0] = "Monday"
# Ubah Minggu jadi Sunday
nama_hari[-1] = "Sunday"

# Ubah jumat jadi Friday, dan Sabtu jadi Saturday sekaligus
nama_hari[4:6] = ["Friday", "Saturday"]

# Ubah Senin jadi Senin, Jumat kembali lagi ke jumat
nama_hari[0:5:4] = ["Senin", "Jumat"]

print("List Setelah Di Ubah")
print(nama_hari)

# Latihan Mengubah List
my_list4 = [10, 20, 30, True, False, "Hello"]
# Ubah False menjadi True
# Ubah 20, 30, True -> 200, 300, False Menggunalan slice



# MENAMBAH VALUE/ISI DARI LIST
print("\n","="*10, "MENAMBAH ISI DARI LIST", "="*10)
# 1. menggunakan method append -> Menambah data / item ke index terbaru (selanjutnya)
numbers = [1,2,3,4,5]
print(numbers)
numbers.append(6)
numbers.append(7)
numbers.append(8)
numbers.append(9)
numbers.append(10)
print("List Setelah di tambah dengan apend()")
print(numbers)

# 2. Insert() -> bisa sesuai denghan index yang kita tentukan 
numbers.insert(3, "Senin")
numbers.insert(6, "Sabtu")
print("List Setelah di tambah dengan insert()")
print(numbers)

# 3. Menggabungkan list dengan extend()
my_list5 = [1,2,3,4,5]
my_list6 = ['Senin', 'Selasa', 'Rabu', 'Kamis' ]
print(my_list5)
print(my_list6)
my_list5.extend(my_list6)
print("List Setelah di extend dengan extend()")
print(my_list5)
print(my_list6)


# Latihan Menambahkan List
months = ['Januari', 'Februari', 'April']
# Tambahkan dengan append, bulan Juni

# Tambahkan dengan insert bulan Maret

# Tambahkan dengan insert bulan Mei

# MENGHAPUS VALUE/ISI DARI LIST
print("\n","="*10, "MENGHAPUS ISI DARI LIST", "="*10)
my_list7 = [1, 3, 5, True, False]
print(my_list7)
# 1. Menggunakan method pop -> dia akan menghapus item terakhir (kalau tidak ada indeksnya), kalau ada, dia akan menghapus sesuai indeks
my_list7.pop()

# kalau ada indeksnya
my_list7.pop(1)
print("List Setelah di hapus dengan pop()")
print(my_list7)

# 2. Menggunakan remove ()-> itemnya yang mana yang akan di hapus
my_list7.remove(1)
print("List Setelah di hapus dengan remove()")
print(my_list7)


# LOPPING LIST
print("\n","="*10, "LOOPING LIST", "="*10)
items = ["Buku", "Pensil", "Penghapus", "Spidol", "Penggaris"]
# Looping dengan for
print("\nLooping dengan for")
indeks = 0
for item in items:
    print(f"Index ke {indeks} : {item}")
    indeks += 1

print("\nLooping dengan for dan range")
for indeks in range(len(items)):
    print(f"Index ke {indeks} : {items[indeks]}")

print("\nLooping dengan for dan enumerate") 
for indeks, item in enumerate(items):
    print(f"Index ke {indeks} : {item}")
    
# Looping dengan while
print("\nLooping dengan while")
indeks = 0
panjang_list = len(items)
while indeks < panjang_list:
    print(items[indeks], end=" ")
    indeks += 1

# List Comprehension
print("\nList Comprehension")
numbers = [ 1, 2, 3, 4]
# Kalau pakai for biasa
# pangkat_numbers = []
# for item in numbers:
#     result = item ** 2
#     pangkat_numbers.append(result)
    
pangkat_numbers = [item ** 2 for item in numbers]
print(pangkat_numbers)


# Latihan Looping & List Comprehension
angka = [45,22, 34, 76, 89, 43]
# Looping dengan for, dapatkan indeks dan juga valuenya
for i, value in enumerate(angka):
    print(f"indeks : {i}, Value : {value}")
# looping dengan while, dapatkan total penjumalhan dari nilai yang ada pada list
indeks = 0
total = 0 
while indeks < len(angka):
    total += angka[indeks]
    indeks += 1
# Buat dengan list comprehension dengan pangkat dari value, jika data % 2 == 0
angka_pangkat = [value ** 2 for value in angka if value % 2 == 0]


# SORTING LIST
# Menggunakan sort() -> dia akan merubah list asli secara langusng
print("\n","="*10, "SORTING LIST", "="*10)
list_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
print("List Hari before sorting", list_hari)
list_hari.sort(reverse=True) # Membalik urutan jadi descending
print("List Hari after sorting", list_hari)

# Menggunakan sorted() -> dia tidak akan mengubah bentuk asli
print("\n","="*10, "SORTING LIST", "="*10)
list_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
print("List Hari before sorting", list_hari)
list_hari_sorted = sorted(list_hari)
print(f"list sorted() {list_hari_sorted}")
print("List Hari after sorting", list_hari)


# COPY LIST
print("\n","="*10, "COPY LIST", "="*10)
list_a = [1, 2, 3, 4, 5]
list_b = list_a 
list_b[0] = 10
print("List A", list_a)
print("List B", list_b)

# menggunakn copy()
list_c = [7, 8,9, 10]
list_d = list_c.copy()
list_d[0] = 20
print(f"list C : {list_c}")
print(f"list D : {list_d}")


# Membership list
if 7 in list_c : 
    print("Taraaaaa")
else : 
    print("tidak ada")
    
if 11 not in list_c:
    print("tidak ada")
else : 
    "Ada"
    
# Latihan copy list dan membrship list
buah_original = ['Apel', 'Pisang', 'Ceri']

# Menggunakan method copy, buat variabel baru untuk menyalin list buah_original
# dengan variable baru yang sudah dibuat, ubah value Pisang, menjadi Anggur
# print kedua list, apakah hanya list baru yang berubah, atau list buah_original juga ikut berubah?


#Latihan membership
daftar_belanja = ["Susu", "Roti", "Telur", "Keju", "Kopi"]

# Cek apakah telur ada di dalam dafatr_belanja
# cek apakahgula tidak ada dalam daftar_belanja
# cek apakah jekuk ada dalam daftar belanja dan air tidak ada dalam daftar_belanja