nama_depan = "aliffian"
def say_hello(name):
    print(f"hello {name}")
    jumlah_looping = 0
    for i in range(5):
        jumlah_looping += 1
        print(f'perulangan ke : {i} dari : {name}')
    
    print(f"jumlah looping : {jumlah_looping}")
    
    def inner_say_hello(alamat):
        print(f"hai {name}, {alamat}")
        
    inner_say_hello("Purwodadi")

say_hello(nama_depan)