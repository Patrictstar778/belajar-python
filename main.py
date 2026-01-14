# Latihan membuat segitiga siku siku

sisi = int(input("masukkan banyak sisi yang diinginkan : "))
#1.menggunakan for
count = 1
print("awalan for")
for i in range(sisi):
     print("*"*count)
     count += 1

print("akhir for")
#2.menggunakan while  
count = 1
print("awalan while")
while True: 
     print('*'*count)
     count += 1

     if count > sisi:
          break
print("awalan while")

#3. hanya ganjil saja
count = 1
spasi = int(sisi/2)
print("awalan while")
while True: 
     if (count %2):
          print(' '*spasi,'+'*count)
          spasi -= 1
          count += 1
          
         
     else:
           count += 1
           continue

     if count > sisi:
          break
print("akhiran")

    