def tambah(data1, data2):
    # data1 = 20
    print(f"Data 1 : {data1}")
    print(f"Data 2 : {data2}")
    hasil = data1 + data1
    return hasil

# def get_diskon(total_belanja):
#     diskon = 0
#     if total_belanja > 50000:
#         diskon = 10000
#     else:
#         diskon = 0
        
#     return diskon
    
# data1=10
# data2=20
# print(f"Data 1 : {data1}")
# print(f"Data 2 : {data2}")
# print(data1 + data2)

# data3=50
# data4=70
# print(f"Data 1 : {data3}")
# print(f"Data 2 : {data4}")
# print(data3 + data4)

# result = tambah(10,20)
print(tambah(10,20))
# tambah(50,70)
# tambah(50,70)
# tambah(50,70)


# print(f"Data 1 di luar function : {data1}")


# DEFAULT VALUE
def tambah(data1 = 10, data2 = 10):
    print(f"Data 1 : {data1}")
    print(f"Data 2 : {data2}")
    print(data1 + data2)
    
def say_hello(nama_depan, asal):
    print(f"Hallo {nama_depan} yang berasal dari {asal}")
    
    
def custom_print(teks)->str:
    # print(f"Custom Print : {teks}")
    return 6
     
tambah(50, 30) # Posistional Argument
# tambah(data2=30, data1=50,) # Keyword Argument
say_hello("Aliffian", "Semarang")
say_hello(asal="Purwodadi", nama_depan="Ilham")

# Buat Fungsi untuk menghitung penjumlahan, perkalian, pengurangan, pembagian, tapi tipe fungsinya (return)

print(custom_print("Nama Saya Aliffian"))

# for i in range (5):
#     custom_print(i)