keuze = ""

while keuze != "0":
    print("1. Begroeten")
    print("2. producten tonen")
    print("0. Stoppen")
    keuze = input("Maak een keuze:")
    if keuze == "1":
        print("Hallo")
    
    elif keuze == "2":
        print("Laptop", "Monitor", "Printer")
    
    elif keuze == "0":
        break

print("Programma gestopt")        

producten = ["Laptop", "Monitor", "Printer"]
for nummer, product in enumerate(producten,start=1):
    print(nummer, product)

for nummer in range(1,6):
    if nummer == 3:
        break
    if nummer == 5:
         break
    print(nummer)

vraag = input("Welk product zoek je?").strip().lower()
for product in producten:
    if vraag == product.lower():
        print("product gevonden!")
        break
else:
    print("Product niet gevonden")



for nummer in range(1, 21):
    if nummer % 3 == 0:
        print(nummer)


for nummer in range(1, 21):
    if nummer % 5==0:
        print(nummer)
