class Product:
    def __init__(self, product_id, naam, aantal, prijs):
        self.id = product_id
        self.naam = naam
        self.aantal = aantal
        self.prijs = prijs
    def naar_dict(self):
        return {
            "id": self.id,
            "naam": self.naam,
            "aantal": self.aantal,
            "prijs": self.prijs
        } 