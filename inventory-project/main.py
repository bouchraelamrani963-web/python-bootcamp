print("Inventory Management System")
print("Welkom bij mijn vooraadbeheersysteem!")

product1 = "Laptop"
aantal1 = 3
prijs1 = 500

product2 = "Muis"
aantal2 = 5
prijs2 = 15.50

product3 = "toetsenbord"
aantal3 = 2
prijs3 = 35.50

print(product1, aantal1)
print(product2, aantal2)
print(product3, aantal3)


product = input("Wat is de productnaam?").strip()

aantal = int(input("Hoeveel stuks"))

print(f"Je hebt {aantal} stuks van {product}.")



if aantal < 0:
    print("Ongeldig aantal")
elif aantal == 0:
    print("Uitverkocht")
elif aantal < 5:
    print("Bijna op")
else: 
    
    print("Op voorrad")  
