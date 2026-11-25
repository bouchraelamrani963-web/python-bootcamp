naam = input("Hoe heet je?")
print(naam)

aantal = int(input("Hoeveel producten?"))
print(aantal)
 # ValueError ontstaat als ik letter invoer bij int()

product = input("Welke product?").strip()
print(product)

print(f"Je hebt {aantal} stuk van {product}.")

print(product.lower())
