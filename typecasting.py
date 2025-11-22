# Konversi string ke int
angka = "10"
# angka = "abc" # akan menghasilkan error

angka_baru = int(angka)

print(type(angka_baru))
print(angka_baru + 1)

# string ke boolean
nama_depan = ""

nama_depan_bool = bool(nama_depan)

print(nama_depan_bool)

# integer ke string
number = 1

number_string = str(number)
print(f"Nilai dari variable number_string : {number_string}, yang memiliki tipe : {type(number_string)}")

number_bool = bool(number)
print(f"Nilai dari variable number_string : {number_bool}, yang memiliki tipe : {type(number_bool)}")

# bool ke string
is_valid = False

is_valid_string = str(is_valid)
print(f"Nilai dari variable number_string : {is_valid_string}, yang memiliki tipe : {type(is_valid_string)}")

