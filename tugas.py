# print("KONVERSI NILAI")
# print(" ")

# uts = float(input("UTS = "))
# uas = float(input("UAS = "))
# quiz = float(input("QUIZ = "))

# rata = (uts + uas + quiz)/3
# print(f"RATA-RATA : {rata}")

# if rata >=81 :
#     ket = 'A'
# elif rata >=70 :
#     ket = 'B'
# elif rata >= 60:
#     ket = 'C'
# elif rata >=40:
#     ket = 'D'
# else :
#     ket = 'E'

# print(f"NILAI HURUF : {ket}")  

print("\t SATUAN WAKTU")
detik = int(input("Input Jumalah detik : "))
print("setara dengan : ")
jam = (detik //3600)
menit = (detik%3600)//60
detik = detik %60

print(jam,"jam")
print(menit,"menit")
print(detik,"detik")