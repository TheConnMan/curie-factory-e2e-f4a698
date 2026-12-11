import unittest

from unitconv.convert import UnknownUnit, convert


class ConvertTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert(100, "c", "f"), 212.0)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(convert(32, "f", "c"), 0.0)

    def test_celsius_to_rankine(self):
        self.assertAlmostEqual(convert(0, "c", "r"), 491.67)
        self.assertAlmostEqual(convert(100, "c", "r"), 671.67)

    def test_rankine_to_celsius(self):
        self.assertAlmostEqual(convert(491.67, "r", "c"), 0.0)
        self.assertAlmostEqual(convert(671.67, "r", "c"), 100.0)

    def test_fahrenheit_to_rankine(self):
        self.assertAlmostEqual(convert(32, "f", "r"), 491.67)
        self.assertAlmostEqual(convert(-459.67, "f", "r"), 0.0)

    def test_rankine_to_fahrenheit(self):
        self.assertAlmostEqual(convert(0, "r", "f"), -459.67)
        self.assertAlmostEqual(convert(491.67, "r", "f"), 32.0)

    def test_rankine_identity(self):
        self.assertEqual(convert(123.4, "r", "r"), 123.4)

    def test_rankine_uppercase(self):
        self.assertAlmostEqual(convert(0, "C", "R"), 491.67)

    def test_existing_identity_conversions(self):
        self.assertEqual(convert(37.5, "c", "c"), 37.5)
        self.assertEqual(convert(98.6, "f", "f"), 98.6)

    def test_km_to_mi(self):
        self.assertAlmostEqual(convert(5, "km", "mi"), 3.10686, places=4)

    def test_unknown_unit(self):
        with self.assertRaises(UnknownUnit):
            convert(1, "parsec", "m")

    def test_mixed_categories_rejected(self):
        with self.assertRaises(ValueError):
            convert(1, "c", "m")


if __name__ == "__main__":
    unittest.main()
