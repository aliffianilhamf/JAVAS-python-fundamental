nilai_ujian = 75
batas_lulus = 70

# if nilai_ujian >= batas_lulus:
#     status_lulus = "LULUS"
# else:
#     status_lulus = "TIDAK LULUS"

status_lulus = "LULUS" if nilai_ujian >= batas_lulus else "TIDAK LULUS"
    
print(f"Status kelulusan {status_lulus}")