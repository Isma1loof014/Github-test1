son = int(input("Butun son kiriting: "))

if son > 0:
    print("Kiritilgan son musbat.")
elif son < 0:
    print("Kiritilgan son manfiy.")
else:
    print("Kiritilgan son nolga teng.")



a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
c = int(input("3-sonni kiriting: "))

katta = max(a, b, c)
print("Eng katta son:",katta)



matn = input("matn kiriting: ")

if len(matn) > 10:
     print("matn uzunligi 10 dan katta.",len(matn) )
else:
     print("matn uzunligi 10 dan kichik yoki teng.", len(matn) )



yigindi = 0

while True:
     son = float(input("Son kiriting  "))
     if son == 0:
         break
     yigindi += son

print("Kiritilgan sonlar yig'indisi",yigindi)