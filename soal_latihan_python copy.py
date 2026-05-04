

"""
SOAL 1: Menghitung Diskon Pembelian (Operator & Conditional)
============================================================
Buatlah program yang meminta input harga barang dari user.
Kemudian tentukan diskon berdasarkan ketentuan berikut:
- Jika harga >= 100.000: diskon 15%
- Jika harga >= 50.000: diskon 10%
- Jika harga >= 20.000: diskon 5%
- Jika harga < 20.000: tidak ada diskon

Tampilkan:
- Harga asli
- Besar diskon (dalam rupiah)
- Harga setelah diskon
"""


"""
SOAL 2: Angka Ganjil, Genap, atau Negatif (Conditional & Logical)
==================================================================
Buatlah program yang menerima input sebuah angka, kemudian tentukan:
- Apakah angka tersebut genap atau ganjil
- Apakah angka tersebut positif atau negatif
- Apakah angka tersebut adalah angka 0

Gunakan logical operator (and, or) untuk menggabungkan kondisi.

Tampilkan:
- "Angka [angka] adalah genap dan positif"
- "Angka yang anda masukkan adalah 0"
"""


"""
SOAL 3: Grade Nilai Siswa (Nested If)
======================================
Buatlah program yang menerima input nilai siswa (0-100), 
kemudian tentukan grade-nya:
- 85-100: A
- 70-84: B
- 60-69: C
- 50-59: D
- < 50: E

Jika nilai A atau B, tampilkan "Selamat!"
Jika nilai C, tampilkan "Lumayan"
Jika nilai D atau E, tampilkan "Harus belajar lebih keras!"
Jika nilai di luar 0-100, tampilkan "Nilai tidak valid"
"""



"""
SOAL 4: Jumlah Bilangan Genap (For Loop)
=========================================
Buatlah program menggunakan for loop yang:
1. Menampilkan bilangan genap dari 1 sampai 50
2. Menghitung total jumlah bilangan genap
3. Menghitung rata-rata bilangan genap

Gunakan range() untuk membuat loopnya.



Tampilkan : 
- jumlah bilangan genap dari 1 sampai 50 (contoh 1 - 10 = 2, 4, 6, 8, 10 = 5 bilangan genap)
- total jumlah bilangan genap (contoh 2 + 4 + 6 + 8 + 10 = 30)
- rata-rata bilangan genap (contoh 30 / 5 = 6)
"""



"""
SOAL 5: Tabel Perkalian (Nested Loop)
=====================================
Buatlah program yang menampilkan tabel perkalian dengan format:
- Inputan user untuk angka berapa (1-10)
- Tampilkan perkalian dari 1 sampai 10


Contoh input 3:
3 x 1 = 3
3 x 2 = 6
...
3 x 10 = 30
"""
input = int(input("Masukkan angka (1-10): ")) 

if input < 1 or input > 10:
    print("Input tidak valid, masukkan angka antara 1 dan 10.")
else:  
    for i in range(1, 11):
        print(f"{input} x {i} = {input * i}")

"""
SOAL 6: Manipulasi String (String Method)
==========================================
Buatlah program yang:
1. Menerima input nama dan kota dari user
2. Tampilkan nama dengan huruf kapital di awal setiap kata
3. Tampilkan nama dengan semua huruf besar
4. Tampilkan nama dengan semua huruf kecil
5. Tampilkan berapa jumlah karakter dalam nama
6. Buat kalimat: "Nama saya adalah [nama], saya berasal dari [kota]"
   - Gunakan format string (f-string)
   - Gunakan capitalize() atau title()
"""


"""
SOAL 7: List, Dictionary, dan Loop (Data Structures)
====================================================
Buatlah program yang:
1. Membuat list berisi 5 nama siswa
2. Membuat dictionary dengan key nama dan value nilai
3. Tampilkan semua siswa beserta nilainya menggunakan loop
4. Hitung rata-rata nilai
5. Tampilkan siswa dengan nilai tertinggi

Contoh:
nama_siswa = ["Andi", "Budi", "Citra", "Doni", "Eka"]
nilai_siswa = {"Andi": 85, "Budi": 90, "Citra": 78, "Doni": 92, "Eka": 88}
"""
# sum(nilai_siswa.values())



"""
SOAL 8: Fungsi dengan Parameter (Functions)
============================================
Buatlah beberapa fungsi:
1. fungsi untuk menghitung luas persegi panjang (panjang x lebar)
2. fungsi untuk menghitung keliling persegi panjang (2 x (panjang + lebar))
3. fungsi untuk mengecek apakah bilangan prima
4. Gunakan parameter dan return value
5. Panggil fungsi dengan contoh nilai
"""

def jumlah(angka_1 , angka_2):
    hasil = angka_1 + angka_2
    return hasil



hasil = jumlah(5, 10)
print(f"Hasil penjumlahan: {hasil}")

def is_prima(angka):
    # kalau kurang dari 2, dia pasti bukan bilangan prima
    if angka < 2 : 
        return False 
    

# 36 , Akar dari 36 ==> 6 (2, 18), (3, 12),(4, 9), (6, 6)
# angka 5 % i == 0 
# 9 
# cek dasar : 9 < 2? tidak, lanjut..... 
# hitung batas : akar 9 = 3. range nya (batasnya)_ adalah range(2,4)
# iterasi 1 : 9 % 2 = 1 chance bilangan prima 
# iterasi 2 : 9 % 3 = 0 --. bukan prima


# range (2, 5)
# iterasi 17 % 2 = 1
# iterasi 17 % 3 = 1
# iterasi 17 % 4 = 1




# Faktorial 
# fungsi untuk menghitung faktorial dari sebuah angka dan menampilkan dengan format 5! = 5 x 4 x 3 x 2 x 1 = 120
for i in range(1, 6):
    print(f"{i}! = ", end="")
    faktorial = 1
    for j in range(i, 0, -1):
        faktorial *= j
        print(f"{j}", end="")
        if j > 1:
            print(" x ", end="")
    print(f" = {faktorial}")
   
   

"""
SOAL 9: Class dan Object (OOP Dasar)
====================================
Buatlah class Mobil dengan:
1. Atribut: merk, warna, tahun, kecepatan (awalnya 0)
2. Method:
   - __init__ untuk inisialisasi
   - info() untuk menampilkan informasi mobil
   - akselerasi() untuk menambah kecepatan (+10)
   - rem() untuk mengurangi kecepatan (-10, minimal 0)
3. Buat 2 object Mobil dan test semua method
"""


"""
SOAL 10: Kombinasi - Program Toko (ALL CONCEPT)
===============================================
Buatlah program toko yang menggabungkan semua konsep:
1. Data struktur: list produk dan dictionary harga
2. Loop: menampilkan daftar produk
3. Conditional: validasi input dan perhitungan harga
4. Function: untuk berbagai operasi
5. Class: membuat class Pembelian
6. String manipulation: format output yang rapi

Program harus bisa:
- Menampilkan daftar produk
- User memilih produk dan jumlah
- Hitung total dengan diskon (jika >= 3 item: diskon 5%)
- Tampilkan invoice
"""

