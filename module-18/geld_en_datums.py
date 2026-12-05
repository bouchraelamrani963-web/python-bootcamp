from datetime import datetime
from decimal import Decimal, InvalidOperation

if __name__ == "__main__":

    prijs = Decimal("0.10")
    extra = Decimal("0.20")
    print(prijs + extra)


def lees_bedrag(tekst:str) -> Decimal:
    try:
        bedrag = Decimal(tekst.strip())
    except InvalidOperation as fout:
        raise ValueError("ongeldig bedrag") from fout    
    if not bedrag.is_finite() or bedrag <= 0:
        raise ValueError("Bedrag moet positief en eindig zijn")
    if bedrag.as_tuple().exponent <-2:
         raise ValueError("Maximaal twee decimalen")
    return bedrag.quantize(Decimal("0.01"))    
    
if __name__ == "__main__":
    try:
        bedrag = lees_bedrag(input("Bedrag (bijv. 12.50): "))
        print(f"Geldig bedrag: {bedrag:.2f}") 
        

    except ValueError:
        print("Geen geldig bedrag.")    
    tekst = input("Datum (JJJJ-MM-DD): ").strip()       

    try:
        datum = datetime.strptime(tekst, "%Y-%m-%d").date()
        print("Geldige datum:", datum.isoformat())

    except ValueError:
        print("Ongeldige kalenderdatum.")



    