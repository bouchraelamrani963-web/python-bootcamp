import unittest

from inventory import maak_product, verhoog_voorraad


class TestInventory(unittest.TestCase):

    def test_ongeldig_aantal_afwijzen(self):
        product = maak_product([], "USB-kabel", 5, 4.99)

        with self.assertRaises(ValueError):
            verhoog_voorraad(product, -1)

        with self.assertRaises(ValueError):
            verhoog_voorraad(product, 0)

        self.assertEqual(product.aantal, 5)
    
    def test_voorraad_verhogen(self):
         product = maak_product([], "USB-kabel", 5, 4.99)

         nieuwe_voorraad = verhoog_voorraad(product, 3)

         self.assertEqual(nieuwe_voorraad, 8)
         self.assertEqual(product.aantal, 8)

    def test_product_toevoegen(self):
        producten =[]

        nieuw_product = maak_product(
            producten, "USB-kabel", 5, 4.99
        )

        self.assertEqual(len(producten), 1)
        self.assertEqual(nieuw_product.naam, "USB-kabel")
        self.assertEqual(nieuw_product.aantal, 5)
        self.assertEqual(nieuw_product.prijs, 4.99)

if __name__ == "__main__":
    unittest.main()
