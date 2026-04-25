def data(**kwargs):
    print(kwargs)
    nama = kwargs["nama"]
    print(nama)
    
    print(kwargs.items())
    for key, value in kwargs.items():
        print(f"key :{key}, value :{value}")
    

data(nama="Alip", tinggi=167, berat=165)