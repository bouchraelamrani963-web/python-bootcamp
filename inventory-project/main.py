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

def toon_menu():
    print("1. Producten tonen")
    print("2. Producten toevoegen")
    print("0. Afsluiten")
 
def toon_producten(producten):
     for artikel in producten:
         print(artikel["naam"], artikel["aantal"])

def voeg_product_toe(producten):
    naam = input("Wat is de productnaam").strip()
    aantal = int(input("Hoeveel stuks?"))
    
    
    if aantal <0:  
        print("Ongeldig aantal")  
        return 
    prijs = float(input("Wat is de prijs"))
    nieuw_id =len(producten) + 1
    producten.append({"id": nieuw_id, "naam": naam, "aantal": aantal, "prijs": prijs})
    print("Product toevoegen")

    if aantal == 0:
        print("Uitverkocht")
    elif aantal < 5:
        print("Bijna op")
    else:
        print("Op voorraad")

while True:
    toon_menu() 
    keuze = input("Maak een keuze:")
    
    if keuze == "1":
         toon_producten(voorraad)   

  
    elif keuze == "2":
        voeg_product_toe(voorraad)   

    elif keuze == "0":
     break

    else:
    
     print("Ongeldige keuze")
