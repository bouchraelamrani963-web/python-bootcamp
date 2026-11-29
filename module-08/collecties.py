producten = ["laptop", "Monitor", "Printer"]
print(producten)

producten. append("Toetsenbord")
print(producten)

print(len(producten))

for product in producten:
    print(product)

artikel = {"naam": "Laptop", "aantal": 3, "prijs": 500}
print(artikel["naam"])

artikel["aantal"] = 10
print(artikel)

voorraad = [
    {"naam": "Laptop", "aantal": 20},
    {"naam": "Monitor", "aantal": 5},
    {"naam": "Printer", "aantal": 2}
]
print(voorraad)

def toon_producten(producten):
    for artikel in producten:
        print(artikel["naam"], artikel["aantal"])
toon_producten(voorraad)




voorraad.append({"naam": "Muis", "aantal": 8})
toon_producten(voorraad)





totaal = 0

for artikel in voorraad:
    totaal = totaal + artikel["aantal"]
print(totaal)


categorieen = ("Computers", "Accessoires", "Printers")
print(categorieen)


kleuren = {"rood", "blauw", "rood", "groen"}
print(kleuren)
