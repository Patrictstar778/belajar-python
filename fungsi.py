# # membuat fungsi

# def hello_world():
#     # fungsi menampilakan hello world
#     print("hello world")

# hello_world()    
 
# def fungsi():
#     # pemanggilan fungsi harus setelah dibuat
#     print("ini adalah fungsi")


# fungsi() 

# # fungsi dengan argumen
# def hai_dunia(nama):
#     print(f"Selamat datang dunia wahai {nama}")

# hai_dunia("ucup")
# hai_dunia("patrict")

# # program tamba

# def tambah(angka1, angka2):
#     hasil = angka1+angka2
#     print(f"{angka1} + {angka2} = {hasil}")

# tambah(1,5)
# def say_hai(list_peserta):
#     data_peserta = list_peserta.copy()
#     for i in data_peserta:
#         print(f"Yang terhormat {i}")

# anggota_band =["ucup", "otong", " dudung"]
# say_hai(anggota_band)

def kuadrat (input_angka):
    hasil = input_angka**2
    return hasil


y = kuadrat(5)
print(f"hasiln kuadrat dari 5 = {y}")


# menghitung luas segi tiga

def luas_segitiga(a,b,c):
    keliling = a + b + c
    luas = (a * b)/2
    return keliling,luas

x, y = luas_segitiga(3, 4, 5)
print(f"Keliling segitiga = {x}")
print(f"Luas Segitiga = {y}")