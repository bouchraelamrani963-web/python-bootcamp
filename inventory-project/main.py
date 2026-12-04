import inventory
import storage
from product import Product

print("Inventory Management System")
print("Welkom bij mijn vooraadbeheersysteem!")



standaard_voorraad = [
    Product(1, "Laptop", 3, 500),
    Product(2, "Muis", 5, 15.50),
    Product(3, "Toetsenbord", 2, 35.50)
]
voorraad = storage.laad_producten()

if voorraad is None:
    voorraad = standaard_voorraad.copy()
    storage.bewaar_producten(voorraad)

while True:
    
    inventory.toon_menu()
    keuze = input("Maak een keuze:")
    
    if keuze == "1":
        inventory.toon_producten(voorraad)   

  
    elif keuze == "2":
        inventory.voeg_product_toe(voorraad)   
        storage.bewaar_producten(voorraad)
    elif keuze == "3":
        storage.exporteer_producten_csv(voorraad)
        print("Voorraad geëxporteerd naar producten.csv")

    elif keuze == "4":
        inventory.verhoog_product_voorraad(voorraad)
        storage.bewaar_producten(voorraad)       
    elif keuze == "0":
        break


    else:
    
     print("Ongeldige keuze")
 