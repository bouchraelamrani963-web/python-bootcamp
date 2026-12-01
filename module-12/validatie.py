def vraag_aantal():
    while True:
        try:
            aantal = int(input("Aantal: "))
            if aantal < 0:
                print("Aantal mag niet negatief zijn")
                continue
            return aantal
        except ValueError:
            print("Voer een geheel getal in.")

resultaat =vraag_aantal()
print(f"Het ingevoerde aantal is: {resultaat}")

def vraag_productnaam():
    while True:
        naam =input("Productnaam:").strip()

        if naam =="":
            print("Productnaam mag niet leeg zijn.")
            continue

        return naam
productnaam = vraag_productnaam()
print(f"Productnaam: {productnaam}")