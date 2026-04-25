# Set mirip mirip dengan dictionarry, namun hanya menyimpan nilai unik dan tidak memiliki urutan tertentu. Set juga tidak dapat diakses menggunakan indeks seperti list atau tuple.
my_set = {1, 2, 3, 4, 5}
print(my_set)

# set digunakan untuk menyimpan data yang unik, jadi jika kita mencoba menambahkan nilai yang sudah ada, maka tidak akan terjadi perubahan pada set.
my_set.add(3) # tidak akan menambahkan karena 3 sudah ada
my_set.add(6) 
print(my_set)


# looping pada set
for item in my_set:
    print(item)
    
    
# Menghapus item dari set
my_set.remove(2) # menghapus item 2 dari set
print(my_set)