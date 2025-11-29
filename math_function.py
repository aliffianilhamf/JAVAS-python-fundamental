# a = 10
# b = 11.1442324234423
# c = -5 

# # round() jika parameter ndigits tidak diberikan, maka akan membulatkan ke bilangan bulat terdekat
# # jika parameter ndigits diberikan, maka akan membulatkan ke jumlah digit desimal yang diinginkan
# result = round(b,3)
# print(result)

# # abs() mengembalikan nilai absolut(positif) dari sebuah bilangan
# result = abs(c)
# print(result)

# # pow() / pangkat 
# result = pow(10, 10)
# print(f"Nilai dari 3 pangkat 2 adalah : {result}")

# # max 
# result = max(a, b, c)
# print(f"dari 3 variable ini, a = {a}, b = {b}, dan c = {c}, nilai maksimumnya adalah : {result}")

# result = min(a, b, c)
# print(f"dari 3 variable ini, a = {a}, b = {b}, dan c = {c}, nilai minimumnya adalah : {result}")

# import library / package
import math 

# # phi (pi) biasanya digunakan untuk menghitung nilai laus lingkaran
# print(math.pi)

# # kontanta e, yang biasanya kita temukan pada fisika
# print(math.e)

# # menghitung akar kuadrat dari sebuah angka
# print(math.sqrt(9))


# # Pembulatan keatas
# print(math.ceil(9.1))

# # pembulatan kebawah
# print(math.floor(9.9))

# number = 5
# print(math.isnan(number))


# Latihan Soal

# 1. Tangkap inputan dari user berupa float, dan masukkan ke variabel r
r = input("Masukkan Jari - Jari lingkaran : ")
r = float(r)
# 2. Hitung rumus Luas lingkaran (phi * r * r)
luas = math.pi * pow(r, 2)
# 3. Hitung rumus keliling lingkatan (2 * phi * r)
keliling = 2 * math.pi * r
# 4. Tampilkan hasil
print(f"Lingkaran dengan jari - jari {r}, memiliki luas {round(luas, 1)}, dan keliling {round(keliling, 1)}")