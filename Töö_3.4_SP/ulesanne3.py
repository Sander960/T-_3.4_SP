import random

arv = random.randint(0, 100)

for i in range(1, 11):
    pakkumine = int(input("Arva õige number vahemikus 0-100: "))

    if pakkumine == arv:
        print("Õige! Arvasid arvu ära", i, "katsega.")
        break

    elif pakkumine < arv:
        print("Otsitav arv on suurem.")

    else:
        print("Otsitav arv on väiksem.")

    print("Sul on jäänud", 10 - i, "katset.")

if pakkumine != arv:
    print("Katsed said otsa! Õige arv oli:", arv)