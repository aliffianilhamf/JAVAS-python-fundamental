# # Person 1
# name = "Jessica"
# sex = "female"
# profession = "programmer"

# print(name)
# print(sex)
# print(profession)

# # Person 2
# person_2 = "Jon"
# sex_2 = "male"
# profession_2 = "designer"

# print(person_2)
# print(sex_2)
# print(profession_2)

# person_3 = "Jon"
# sex_3 = "male"
# profession_3 = "designer"
def init(name, sex, profession):
    name_person = name
    sex_person = sex
    profession_person = profession
    
    print(name_person)
    print(sex_person)
    print(profession_person)
    

init("aliffian", "male", "Programmer")

# Menggunakan class untuk membuat objek
class Person:
    # Constructor : method khusus yang akan dipanggil saat membuat objek dari class
    def __init__(self, name, sex, profession):
        self.name_person = name    
        self.sex_person = sex
        self.profession_person = profession
    
class Human:
    name_person = ""
    sex_person = ""
    profession_person = ""
        


# Membuat objek dari class Person
person_1 = Person("Jessica", "female", "programmer")
print(person_1.name_person)
print(person_1.sex_person)
print(person_1.profession_person)



# TASK :buat object lain dengan class Person

print("\nHuman Object")
# Membuat objek dari class Human
human_1 = Human()
# Mengakses name_person dari human_1
human_1.name_person = "Amalia"
human_1.sex_person =  "Female"

print(human_1.name_person) 
print(human_1.sex_person)

class Mobil: 
    def __init__(self, tipe_transmisi, warna, merk):
        self.tipe_transmisi = tipe_transmisi
        self.warna = warna
        self.merk = merk
    
    # def nyalakan_mesin(self, merk):
    #     print(f"Mobil {merk}, Mesin dinyalakan")
    def nyalakan_mesin(self):
        print(f"Mobil {self.merk}, Mesin dinyalakan")
        
# Mobil Toyota
mobil_toyota = Mobil("Manual", "Hitam", "Toyota")
# mobil_toyota.nyalakan_mesin("Toyota") # cara 1
# mobil_toyota.nyalakan_mesin(mobil_toyota.merk) # cara 2
mobil_toyota.nyalakan_mesin() # cara 3, dengan menggunakan self.merk di dalam method nyalakan_mesin() sehingga kita tidak perlu lagi mengirimkan parameter merk saat memanggil method tersebut.

# mobil Honda
mobil_honda = Mobil("Matic", "Putih", "Honda")
mobil_honda.nyalakan_mesin()