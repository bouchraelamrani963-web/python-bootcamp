import unittest
from decimal import Decimal

from geld_en_datums import lees_bedrag


class TestleesBedrag(unittest.TestCase):
    def test_geldig_bedrag(self):
        resultaat = lees_bedrag("12.50")
        self.assertEqual(resultaat, Decimal("12.50"))

    def test_ongeldig_bedrag(self):
        with self.assertRaises(ValueError):
            lees_bedrag("abc")
            