import inventory 
import storage
print("Inventory Management System")
print("Welkom bij mijn vooraadbeheersysteem!")



standaard_voorraad = [
    {"id": 1, "naam": "Laptop", "aantal": 3, "prijs": 500},
    {"id": 2, "naam": "Muis", "aantal": 5, "prijs": 15.50},
    {"id": 3, "naam": "Toetsenbord", "aantal": 2, "prijs": 35.50}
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
    elif keuze == "0":
        break


    else:
    
     print("Ongeldige keuze")
 