class Product:
    def __init__(self, naam, aantal):
        self.naam = naam
        self.aantal = aantal

    def beschrijving(self):
        return f"{self.naam}: {self.aantal} stuks"

    def voeg_voorraad_toe(self, aantal):
        if aantal > 0:
            self.aantal += aantal


pen = Product("Pen", 5)
print(pen.beschrijving())

potlood = Product("Potlood", 10)

print(potlood.beschrijving())


pen.voeg_voorraad_toe(3)
print(pen.beschrijving())

pen.voeg_voorraad_toe(-2)
print(pen.beschrijving())