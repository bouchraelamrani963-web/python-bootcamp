import json
from pathlib import Path

BESTAND = Path(__file__).parent / "producten.json"


def laad_producten():
    try:
        with open(BESTAND, "r", encoding="utf-8") as bestand:
            return json.load(bestand)

    except FileNotFoundError:
        return None

    except json.JSONDecodeError:
        print("Het JSON-bestand is beschadigd.")
        return None


def bewaar_producten(producten):
    with open(BESTAND, "w", encoding="utf-8") as bestand:
        json.dump(producten, bestand, indent=2, ensure_ascii=False)