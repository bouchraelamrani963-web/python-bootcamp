def toon_menu():
    print("1. Producten tonen")
    print("2. Producten toevoegen")
    print("0. Afsluiten")


def toon_producten(producten):
    for artikel in producten:
        print(artikel["naam"], artikel["aantal"])


def voeg_product_toe(producten):
    naam = input("Wat is de productnaam?").strip()
    aantal = int(input("Hoeveel stuks?"))

    if aantal < 0:
        print("Ongeldig aantal")
        return

    prijs = float(input("Wat is de prijs?"))
    nieuw_id = len(producten) + 1

    producten.append({
        "id": nieuw_id,
        "naam": naam,
        "aantal": aantal,
        "prijs": prijs
    })

    print("Product toegevoegd")

    if aantal == 0:
        print("Uitverkocht")
    elif aantal < 5:
        print("Bijna op")
    else:
        print("Op voorraad")