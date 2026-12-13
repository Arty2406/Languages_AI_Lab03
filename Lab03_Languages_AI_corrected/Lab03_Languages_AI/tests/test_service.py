import unittest
from services.prediction_service import PredictionService


class InputValidationTests(unittest.TestCase):
    def test_valid_input(self):
        data = PredictionService.parse_input("28, 35.5, female, S, 2")
        self.assertEqual(data["pclass"], 2)
        self.assertEqual(data["sex"], "female")

    def test_empty(self):
        with self.assertRaises(ValueError):
            PredictionService.parse_input("")

    def test_wrong_count(self):
        with self.assertRaises(ValueError):
            PredictionService.parse_input("28, 35.5")

    def test_non_numeric(self):
        with self.assertRaises(ValueError):
            PredictionService.parse_input("abc, 35.5, female, S, 2")

    def test_bad_categories(self):
        with self.assertRaises(ValueError):
            PredictionService.parse_input("28, 35.5, unknown, S, 2")


if __name__ == "__main__":
    unittest.main()
