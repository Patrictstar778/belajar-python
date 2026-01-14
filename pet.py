#Membuat Program List sederhana

list_buku = []

while True:
    print("\nMasukkan data buku")
    judul = input("Judul Buku : ")
    penulis = input("Nama Penulis : ")

    buku_baru = [judul, penulis]
    print(buku_baru)
    list_buku.append (buku_baru)

    print("="*10, "data buku", "="*10)
    for index,buku in enumerate(list_buku):
        print(f"{index + 1}. | {buku[0]}. | {buku[1]}")
    print("\n\n","="*20)    
    ulang = input("Apakah mau ditambahkan lagi (y/t): ")
    if ulang =="t":
        break
print("Program Selesai")    