while True:
    n = int(input("Mitu jänest soovid kuvada? Saad valida ainult 1-9! "))

    if 1 <= n <= 9:
        for i in range(n):
            print("(\\_/)  ", end="")
        print()

        for i in range(n):
            print("(o o)  ", end="")
        print()

        for i in range(n):
            print("/ | \\* ", end="")
        print()

        break
    else:
        print("Palun sisesta arv vahemikus 1-9.")