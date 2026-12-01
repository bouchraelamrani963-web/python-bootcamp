import inventory 
print("Inventory Management System")
print("Welkom bij mijn vooraadbeheersysteem!")



voorraad = [
    {"id": 1, "naam": "Laptop", "aantal": 3, "prijs": 500},
    {"id": 2, "naam": "Muis", "aantal": 5, "prijs": 15.50},
    {"id": 3, "naam": "Toetsenbord", "aantal": 2, "prijs": 35.50}
]


while True:
    
    inventory.toon_menu()
    keuze = input("Maak een keuze:")
    
    if keuze == "1":
        inventory.toon_producten(voorraad)   

  
    elif keuze == "2":
        inventory.voeg_product_toe(voorraad)   

    elif keuze == "0":
     break

    else:
    
     print("Ongeldige keuze")
