# Dictionary adalah struktur data yang menyimpan pasangan key-value. Setiap key unik dan digunakan untuk mengakses nilai yang terkait dengannya.

# Membuat dictionary
my_dict = {
    # key : value 
    "nama" : "Aliffian",
    "umur" : 25,
    "pekerjaan" : "Programmer",
}
my_dict_2 = {
    10 : "sepuluh",
    20 : "dua puluh",
    30 : "tiga puluh"
}
my_dict_3 = {
    "sepuluh" : 10,
    "dua puluh" : 20,  
    "tiga puluh" : 30
}

my_dict_4 = {
    (1, 2) : "pasangan angka", # tuple sebagai key pada dictionary
}

# list()
# set()
# tuple()
my_dict_5 = dict(nama="Aliffian", umur=25, pekerjaan="Programmer") # membuat dictionary dengan fungsi dict()
#  dict ini digunakan untuk membuat dictionary dengan cara yang lebih sederhana, terutama ketika key adalah string yang valid sebagai identifier Python. Kita bisa langsung memberikan key dan value sebagai argumen dalam fungsi dict().
# misal menggunkana zip untuk membuat dictionary dari dua list
keys = ["nama", "umur", "pekerjaan"]
values = ["Aliffian", 25, "Programmer"]
my_dict_6 = dict(zip(keys, values))

# Mengakses nilai dalam dictionary
print(my_dict)
print(my_dict["nama"]) # mengakses nilai dengan key "nama"
print(my_dict.get("umur")) # mengakses nilai dengan method get()
print(my_dict.get("alamat", "Alamat tidak ada")) # jika key tidak ada, akan mengembalikan nilai default. jika tidak diberikan, maka akan mengembalikan None

print(my_dict_2[20]) # mengakses nilai dengan key 20
print(my_dict_3["dua puluh"]) # mengakses nilai dengan key "dua puluh"
print(my_dict_4[(1, 2)]) # mengakses nilai dengan key (1, 2)

print(my_dict_6)

# Mengupdate nilai dalam dictionary
my_dict["umur"] = 26 # mengupdate nilai dengan key "umur"
my_dict["alamat"] = "Jakarta" # menambahkan key baru "alamat" dengan nilai "Jakarta"
# update() untuk mengupdate beberapa key-value sekaligus
my_dict.update({"pekerjaan" : "Senior Programmer", "hobi" : "Coding"}) # mengupdate nilai dengan key "pekerjaan" dan menambahkan key baru "hobi"
print(my_dict)

# Menghapus item dari dictionary
del my_dict["pekerjaan"] # menghapus item dengan key "pekerjaan"
print(my_dict)
nilai_yang_di_pop = my_dict.pop("alamat") # menghapus item dengan key "alamat" dan mengembalikan nilainya
print(my_dict)
print(f"Nilai yang di pop : {nilai_yang_di_pop}")

# Looping pada dictionary
studets = {
    "Alice" : 85,
    "Bob" : 90,
    "Charlie" : 78
}

print(studets.items())
print(studets.keys())
print(studets.values())
for nama, nilai in studets.items(): # looping dengan items() untuk mendapatkan nama dan nilai
    print(f"{nama} : {nilai}")
    

# method pada dictionary
print()
print(f"Jumlah item dalam dictionary students : {len(studets)}") # menghitung jumlah item dalam dictionary
print(f"Apakah 'Alice' ada dalam dictionary students? {'Alice' in studets}") # memeriksa apakah key 'Alice' ada dalam dictionary
print(f"Apakah 'David' ada dalam dictionary students? {'David' in studets}") # memeriksa apakah key 'David' ada dalam dictionary    
print(f"Nilai Bob : {studets.get('Bob', 'Bob tidak ditemukan')}") # mendapatkan nilai dengan key 'Bob', jika tidak ditemukan, mengembalikan 'Bob tidak ditemukan'   
print(f"Nilai David : {studets.get('David', 'David tidak ditemukan')}") # mendapatkan nilai dengan key 'David', jika tidak ditemukan, mengembalikan 'David tidak ditemukan'
#  clear() untuk menghapus semua item dalam dictionary
studets.clear()
print(studets)

# copy() untuk membuat salinan dictionary
my_dict_copy = my_dict.copy()
print(my_dict_copy)

# fromkeys() untuk membuat dictionary baru dengan key dari iterable dan nilai default None
keys = ["nama", "umur", "pekerjaan"]
new_dict = dict.fromkeys(keys)
print(new_dict)

# has_key() untuk memeriksa apakah key ada dalam dictionary (tidak ada di Python 3, gunakan 'in' sebagai gantinya)


# Latihan : 
# Buatlah sebuah dictionary yang menyimpan informasi tentang sebuah buku, seperti judul, penulis, tahun terbit, dan genre. Kemudian, lakukan operasi berikut:
# 1. Tambahkan informasi tentang penerbit buku tersebut.
# 2. Perbarui tahun terbit buku tersebut.
# 3. Hapus informasi tentang genre buku tersebut.
# 4. Tampilkan semua informasi tentang buku tersebut.

import random
import string
# Latihan 2 :
# Buat dictionarry dengan from_keys() yang memiliki key nama_siswa, nis, kelas, beasiswa, tanggal_lahir.
dict_siswa = dict.fromkeys(["nama_siswa", "nis", "kelas", "beasiswa", "tanggal_lahir"])
# buat dicytionary yang menyimpan informasi tentang beberapa siswa, dengan key sebagai nama siswa dan value sebagai dictionary yang berisi informasi tentang nis, kelas, beasiswa, dan tanggal lahir siswa tersebut. 
dict_data_siswa = {}
#  looping dengan while untuk menginput informasi tentang siswa baru, dan tambahkan informasi tersebut ke dalam dictionary siswa. Looping akan berhenti ketika user memasukkan "n" sebagai nama siswa. Setelah itu, tampilkan semua informasi tentang siswa yang telah dimasukkan.
while True:
    # didalam looping, input nama siswa, nis, kelas, beasiswa, dan tanggal lahir. Beasiswa bisa diinput dengan "y" untuk True dan "n" untuk False. Setelah itu, buat dictionary untuk siswa tersebut dan tambahkan ke dalam dictionary siswa dengan key unik dari karakter ascii uppercase random untuk setiap siswa baru yang dimasukkan. Gunakan modul random untuk menghasilkan key unik tersebut.
    nama_siswa = input("Masukkan nama siswa (atau 'n' untuk berhenti) : ")
    if nama_siswa.lower() == 'n':
        print("Terima kasih.")
        break
    nis = input("Masukkan NIS siswa : ")
    kelas = input("Masukkan kelas siswa : ")
    beasiswa_input = input("Apakah siswa mendapatkan beasiswa? (y/n) : ")
    beasiswa = True if beasiswa_input.lower() == 'y' else False
    tanggal_lahir = input("Masukkan tanggal lahir siswa (dd-mm-yyyy) : ")
    dict_siswa = {
        "nama_siswa" : nama_siswa,
        "nis" : nis,
        "kelas" : kelas,
        "beasiswa" : beasiswa,
        "tanggal_lahir" : tanggal_lahir
    }
    
    random = random.choice(string.ascii_uppercase) # menghasilkan karakter ascii uppercase random
    key = ''.join((random for _ in range(5))) # menghasilkan string random dengan panjang 5 karakter
    dict_data_siswa.update({key : dict_siswa})
    print(f"{'KEY':<6} {'Nama':<15} {'NIS':<10} {'Kelas':<10} {'Beasiswa':<10} {'Tanggal Lahir':<15}")
    print("=" * 70)
    for key in dict_data_siswa:
        nama = dict_data_siswa[key]['nama_siswa']
        nis = dict_data_siswa[key]['nis']
        kelas = dict_data_siswa[key]['kelas']
        beasiswa = dict_data_siswa[key]['beasiswa']
        tanggal_lahir = dict_data_siswa[key]['tanggal_lahir']
        
    print(f"{key:<6} {nama:<15} {nis:<10} {kelas:<10} {beasiswa!s:<10} {tanggal_lahir:<15}")
    
    is_lanjut = input("Apakah Anda ingin menambahkan siswa baru? (y/n) : ")
    if is_lanjut.lower() != 'y':
        print("Terima kasih.")
        break
    # tampilkan semua informasi tentang siswa yang telah dimasukkan dengan looping for, dan gunakan method items() untuk mendapatkan nama siswa dan informasi tentang siswa tersebut. Tampilkan informasi tentang siswa dengan format yang rapi, misalnya:
    # Nama Siswa : Aliffian , NIS : 12345 , Kelas : 12A , Beasiswa : True , Tanggal Lahir : 01-01-2000
    
# jika n, Tampilan "Terima kasih".
siswa = [
    {
        "nama_siswa" : "Aliffian",
        "nis" : 12345,
        "kelas" : "12A",
        "beasiswa" : True,
        "tanggal_lahir" : "01-01-2000"
    },
    {
        "nama_siswa" : "Budi",
        "nis" : 67890,
        "kelas" : "12B",
        "beasiswa" : False,
        "tanggal_lahir" : "02-02-2001"
    }
]
siswa = {
    "UUIKY" : {
        "nama_siswa" : "Aliffian",
        "nis" : 12345,
        "kelas" : "12A",
        "beasiswa" : True,
        "tanggal_lahir" : "01-01-2000"
    },
    "SSDDF" : {
        "nama_siswa" : "Budi",
        "nis" : 67890,
        "kelas" : "12B",
        "beasiswa" : False,
        "tanggal_lahir" : "02-02-2001"
    }
    
}
