#  20% jika total lebih dari 10000
# 10% diskon untuk total antara 5000 hingga 10000
# diskon 5% jik totalnya antara 1000 hingga 5000
# tidak ada diskon jika jumlahnya kurang dari 1000 (diskon = 0)

# total_harga = float(input("Masukkan total harga : "))

# if total_harga > 10000 : 
#     diskon = total_harga * 20 / 100
# elif ((total_harga >= 1000) and (total_harga < 5000)) : 
#     print(f"Masuk ke elif pertama")
#     diskon = total_harga * 5 / 100
# elif ((total_harga >= 5000) and (total_harga < 10000)) : 
#     print(f"masuk ke elif keddua")
#     diskon = total_harga * 10 / 100
# else : 
#     diskon = 0
    
# print(f"Total akhir yang harus dibayar {total_harga - diskon}")

# membuat program pengkategorian umur
# Bayi (0 - 5)
# anak kecil (6 - 10)
# remaja (10 - 17)
# dewasa (18 ketas)
umur = 11 

if umur >= 18 : 
    print("Kamu masuk golongan dewasa")
elif (umur > 0 and umur <= 5 ) : 
    print("kamu masih bayi")
elif (umur >= 6 and umur <= 10):
    print("Kamu masih anak kecil")
elif (umur >= 11 and umur <= 17):
    print("kamu sudah remaja")
else:
    print("Masukkan umur yang valid!") 