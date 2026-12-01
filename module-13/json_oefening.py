import json

producten = [
    {"naam": "pen", "aantal": 5},
    {"naam": "Laptop", "aantal": 3}
]

with open("producten.json", "w", encoding="utf-8") as bestand:
    json.dump(producten, bestand, indent=2, ensure_ascii=False)

with open("producten.json", "r", encoding="utf-8") as bestand:
        opgeslagen_product = json.load(bestand)
for product in opgeslagen_product:
      print(f"{product['naam']}: {product['aantal']} stuks")
