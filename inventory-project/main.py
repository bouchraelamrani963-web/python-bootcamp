print("Inventory Management System")
print("Welkom bij mijn vooraadbeheersysteem!")

product = input("Wat is de productnaam?").strip()

aantal = int(input("Hoeveel stuks"))

print(f"Je hebt {aantal} stuks van {product}.")



if aantal < 0:
    print("Ongeldig aantal")
elif aantal == 0:
    print("Uitverkocht")
elif aantal < 5:
    print("Bijna op")
else: 
    
    print("Op voorrad")  

voorraad = [
    {"id": 1, "naam": "Laptop", "aantal": 3, "prijs": 500},
    {"id": 2, "naam": "Muis", "aantal": 5, "prijs": 15.50},
    {"id": 3, "naam": "Toetsenbord", "aantal": 2, "prijs": 35.50}
]


while True:
    print("1. Producten tonen")
    print("2. Producten toevoegen")
    print("0. Afsluiten")

    keuze = input("Maak een keuze:")
    if keuze == "1":
        for artikel in voorraad:
            print(artikel["naam"], artikel["aantal"])
    
    elif keuze == "2":
        
        naam = input("Wat is de productnaam? ").strip()
        aantal = int(input("Hoeveel stuks? "))

        if aantal < 0:
            print("Ongeldig aantal")
            continue

        prijs = float(input("Wat is de prijs? "))
        nieuw_id = len(voorraad) + 1
        voorraad.append({"id": nieuw_id, "naam": naam, "aantal": aantal, "prijs": prijs})
        print("Product toevoegen")
        if aantal == 0:
            print("Uitverkocht")
        elif aantal < 5:
            print("Bijna op")
        else:
            print("Op voorraad")
    
    elif keuze == "0":
        break
    else:
        print("Ongeldige keuze")

