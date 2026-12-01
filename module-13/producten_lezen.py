import json
try:
   with open("producten.json", encoding="utf-8") as bestand:
    opgeslagen_producten = json.load(bestand)

except FileNotFoundError:
   print("Bestand bestaat niet.")
   opgeslagen_producten =[]

except json.JSONDecodeError:
    print("Het JSON-bestand is beschadigd.")
    opgeslagen_producten = None

if opgeslagen_producten is not None:
   for product in opgeslagen_producten:
      print(product["naam"])
   





