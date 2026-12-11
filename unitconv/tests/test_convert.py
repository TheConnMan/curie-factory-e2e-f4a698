import unittest

from unitconv.convert import UnknownUnit, convert


class ConvertTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert(100, "c", "f"), 212.0)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(convert(32, "f", "c"), 0.0)

    def test_kelvin_conversions(self):
        rows = [
            (0, "c", "k", 273.15),
            (273.15, "k", "c", 0.0),
            (32, "f", "k", 273.15),
            (273.15, "k", "f", 32.0),
            (300, "k", "k", 300),
            (25, "c", "c", 25),
            (77, "f", "f", 77),
        ]
        for value, src, dst, expected in rows:
            with self.subTest(value=value, src=src, dst=dst):
                self.assertAlmostEqual(convert(value, src, dst), expected)

    def test_kelvin_mixed_with_length_rejected(self):
        with self.assertRaises(ValueError):
            convert(1, "k", "m")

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
