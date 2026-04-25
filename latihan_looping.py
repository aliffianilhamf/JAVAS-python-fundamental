# for bintang in range (1, 3):
#     print("*" * bintang)
    
# tinggi = 5
# for baris in range (1, tinggi+1): 
#     jumlah_spasi = tinggi - baris
    
#     jumlah_bintang = baris
    
#     print(" " * jumlah_spasi + "*" * jumlah_bintang)
    
    
for i in range (1, 6):
    # print(f"baris : {i}")
    for j in range (1,6):
        hasil = i * j 
        print(hasil, end="\t")
        
    print()