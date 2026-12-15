arv = int(input("Sisesta täisarv: "))
summa = 0
korrutis = 1

for i in str(abs(arv)):
    number = int(i)
    summa += number
    korrutis *= number

print("Numbrite summa on:", summa)
print("Numbrite korrutis on:", korrutis)