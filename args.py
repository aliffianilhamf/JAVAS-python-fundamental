# def hasil_args(*args):
#     print(args)
#     for x in args:
#         print(x)
    
# hasil_args('Aliffian','Python', 'Semarang')

# def hasil_tambah(*angka):
#     hasil = 0
#     for x in angka:
#         hasil = hasil + x
    
#     print(f'Hasil dari dalam function : {hasil}')
    
#     return 90

# hasil_dari_function = hasil_tambah(10,9,2,34,5,3)
# # hasil_dari_fucntion = 63
# print(f'Hasil Penjumlahan (di luar function): {hasil_dari_function}')
# import math

# def luas_lingkaran(jari_jari):
#     phi = math.pi
#     hasil = phi * jari_jari * jari_jari
#     # print(f'hasil dari dalam function : {hasil}')
#     return hasil

# def volume_kerucut(r,t):
#     sepertiga = 1/3
#     hasil = sepertiga * luas_lingkaran(r) * t 
    
#     return hasil


# jari_jari = 30
# tinggi = 10
# # hasil_luas_lingkaran = luas_lingkaran(jari_jari)
# print(f"Lingkaran dengan jari jari {jari_jari} memiliki luas {luas_lingkaran(jari_jari)}")
# print(f"Kerucut dengan jari jari {jari_jari} dan tinggi {tinggi} memiliki volume {volume_kerucut(jari_jari, tinggi)}")

# Latihan
# Buatkan fungsi yang mereturn nilai maksimal dari 10 items menggunakan *args



print(f'Nilai maksimal adalah {max(1,2,3,4,5,3,0,1,200,17)}')
