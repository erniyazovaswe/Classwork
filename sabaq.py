#classwork-1
duris_parol = "admin123"
urinis = 0
maks_urinis = 3

while urinis < maks_urinis:
    parol = input("Parol: ")
    urinis += 1

    if parol == duris_parol:
        print("Tizimga xush kelibsiz!")
        break
    else:
        print("Qate parol!")
        if urinis == maks_urinis:
            print("Hisob bloklandi!")
