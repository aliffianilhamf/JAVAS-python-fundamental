# Mengecek kelayakan suatu siswa, apakah berhak mendapatkan penghargaan atau tidak
nilai_akademik = 92
penghasilan_orangtua = 6000000
kehadiran = 95

# syarat mendapatkan penghargaan:
# nilai akademik minimal 90
syarat_akademik = nilai_akademik >= 90
# penghasilan orangtua maksimal 7 juta
syarat_penghasilan = penghasilan_orangtua <= 7000000
# kehadiran minimal 90%
syarat_kehadiran = kehadiran >= 90

# print("Syarat Akademik Terpenuhi:", syarat_akademik)
# print("Syarat Penghasilan Terpenuhi:", syarat_penghasilan)
# print("Syarat Kehadiran Terpenuhi:", syarat_kehadiran)


# menggunakan operator logika AND untuk mengecek semua syarat terpenuhi
# if syarat_akademik and syarat_penghasilan and syarat_kehadiran:
#     print("Siswa berhak mendapatkan penghargaan.")
# else:
#     print("Siswa tidak berhak mendapatkan penghargaan.")
    
# print("program selesai")

# Siswa mendapat penghargaan jika Nilainya tinggi atau kehadiran sempurna
syarat_akademik = nilai_akademik >= 95
syarat_kehadiran = kehadiran == 100

# print("Syarat Akademik Terpenuhi:", syarat_akademik)
# print("Syarat Kehadiran Terpenuhi:", syarat_kehadiran)

# if syarat_akademik or syarat_kehadiran:
#     print("Siswa berhak mendapatkan penghargaan.")
# else : 
#     print("Siswa tidak berhak mendapatkan penghargaan.")

# Siswa dianggap tidak bermasalah, jika tidak penghasilan tinggi or kehadiran rendah
masalah_penghasilan = penghasilan_orangtua > 7000000 # false
masalah_kehadiran = kehadiran < 80 # false

bermasalah = masalah_penghasilan or masalah_kehadiran # false

if not bermasalah : 
    print("Siswa diprioritaskan tidak bermasalah")
else:
    print("Siswa perlu ditinjau lagi.")