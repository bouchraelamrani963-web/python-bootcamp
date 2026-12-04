from product import Product


def maak_product(producten, naam, aantal, prijs):
    if not naam.strip():
        raise ValueError("Productnaam mag niet leeg zijn.")

    if not isinstance(aantal, int) or aantal < 0:
        raise ValueError("Ongeldig aantal.")

    nieuw_id = len(producten) + 1
    nieuw_product = Product(nieuw_id, naam, aantal, prijs)
    producten.append(nieuw_product)

    return nieuw_product

def verhoog_voorraad(product, aantal):
    return product.verhoog_voorraad(aantal)

def toon_menu():
    print("1. Producten tonen")
    print("2. Producten toevoegen")
    print("3. Voorraad exporteren naar CSV")
    print("4. Voorraad verhogen")
    print("0. Afsluiten")


def toon_producten(producten):
    for artikel in producten:
        print(f"ID: {artikel.id} | {artikel.naam} | Aantal: {artikel.aantal}")


def verhoog_product_voorraad(producten):
    if not producten:
        print("Er zijn geen producten.")
        return

    toon_producten(producten)

    try:
        product_id = int(input("Welk product-ID wil je aanpassen? "))
        aantal = int(input("Hoeveel stuks wil je toevoegen? "))

        for product in producten:
            if product.id == product_id:
                nieuw_aantal = verhoog_voorraad(product, aantal)
                print(f"Nieuwe voorraad: {nieuw_aantal}")
                return

        print("Product niet gevonden.")

    except ValueError as fout:
        print(f"Ongeldige invoer: {fout}")

def voeg_product_toe(producten):
    while True:
        naam = input("Wat is de productnaam? ").strip()

        if naam == "":
         print("Productnaam mag niet leeg zijn.")
         continue

        break
    while True:
        try:
            aantal = int(input("Hoeveel stuks?"))
            if aantal < 0:
                print("Ongeldig aantal")
                continue
            break
        except ValueError:
            print("Voer een geheel getal in.")
            

    prijs = float(input("Wat is de prijs?"))
    maak_product(producten, naam, aantal, prijs)

    print("Product toegevoegd")

    if aantal == 0:
        print("Uitverkocht")
    elif aantal < 5:
        print("Bijna op")
    else:
        print("Op voorraad")