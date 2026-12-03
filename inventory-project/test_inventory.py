import unittest

from inventory import maak_product


class TstInventory(unittest.TestCase):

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
