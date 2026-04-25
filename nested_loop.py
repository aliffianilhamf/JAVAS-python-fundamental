bulan = ["jan","Feb", "Mar"]
hari = ["Senin", "Selasa", "Rabu"]

for x in bulan:
    # print(f"bulan : {x}")
    for y in hari : 
        print(f"Bulan {x} terdapat hari : {y}")
        
    print("*"*20)

# Looping 1 = Bulan : Januari, hari : Senin
# Looping 2 = Bulan :  Januari, hari : Selasa
# Looping 3 = Bulan :  Januari, hari : Rabu

# Looping 4 = Bulan :  Feb, hari : Senin
# Looping 5 = Bulan :  Feb, hari : Selasa
# Looping 6 = Bulan :  Feb, hari : Rabu

# Looping 7 = Bulan :  Mar, hari : Senin
# Looping 8 = Bulan :  Mar, hari : Selasa
# Looping 9 = Bulan :  Mar, hari : Rabu
    
    
i = 2
while (i < 25):
    j = 2
    while(j <= (i/j)) : 
        if not (i % j):
            break
        j = j + 1
    if (j > i/j): 
        print(f"{i} is prime")
    i = i + 1

# print("Good bye!")