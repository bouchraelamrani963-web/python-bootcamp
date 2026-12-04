import csv
import json
from pathlib import Path

from product import Product

BESTAND = Path(__file__).parent / "producten.json"
CSV_BESTAND = Path(__file__).parent / "producten.csv"

def bewaar_producten(producten):
    gegevens = []
    for product in producten:
        gegevens.append(product.naar_dict())
    with open(BESTAND, "w", encoding="utf-8") as bestand:
        json.dump(gegevens, bestand, indent=2, ensure_ascii=False)


def exporteer_producten_csv(producten):
    gegevens = []

    for product in producten:
        gegevens.append(product.naar_dict())

    with open(CSV_BESTAND, "w", newline="", encoding="utf-8") as bestand:
        schrijver = csv.DictWriter(
            bestand,
            fieldnames=["id", "naam", "aantal", "prijs"]
        )
        schrijver.writeheader()
        schrijver.writerows(gegevens)

def laad_producten():
    try:
        with open(BESTAND, "r", encoding="utf-8") as bestand:
            producten = json.load(bestand)
        objecten = []

        for item in producten:
         product = Product(
             item["id"],
             item["naam"],
             item["aantal"],
             item["prijs"]
     )
         objecten.append(product)

        return objecten

    except FileNotFoundError:
     return None

    except json.JSONDecodeError:
        raise SystemExit("Het JSON-bestand is beschadigd.")  


