leeftijd = int(input("leeftijd:"))
toegangsbewijs = input("Heb je een toegangsbewijs?")
if leeftijd >= 18 and toegangsbewijs == "ja":
    print("Welkom:") 
else:
    print("Geen toegang")

    
    
kleur = "groen"

if kleur == "rood" or kleur == "blauw":
    print("Juiste kleur")
else:
    print("Verkeerde kleur")
        