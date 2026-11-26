for nummer in range(1, 11):
    print(nummer)
while True:
    keuze = input("Type 0 om te stoppen:")
    if keuze == "0":
        break

while True: 
        keuze = input("Type stop om te stoppen:").lower()
        if keuze == "stop":
            break

while True:
        print("1. Begroeten")
        print("0. Stoppen")
        keuze = input("Type 1 om te Begroeten,")
        if keuze == "1":
            print("Hallo")
        elif keuze == "0":
             break
        else:
             print("Ongeldige keuze")
