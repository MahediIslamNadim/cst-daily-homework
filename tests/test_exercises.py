"""Unit tests for CST Daily Homework Python exercises."""

import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


calculator = _load_module("calculator", "day-01/python/Calculator.py")
temp_conv = _load_module("temp_conv", "day-01/python/Temperature_C_to_F_converter.py")
personal_info = _load_module("personal_info", "day-01/python/Personal_Info_Program.py")
day2 = _load_module("day2", "day-02/PYTHON/python_code.py")


class TestDay01Exercises(unittest.TestCase):
    def test_calculator_operations(self) -> None:
        res = calculator.calculate(10, 4)
        self.assertEqual(res["addition"], 14)
        self.assertEqual(res["subtraction"], 6)
        self.assertEqual(res["multiplication"], 40)
        self.assertAlmostEqual(res["division"], 2.5)

    def test_calculator_division_by_zero(self) -> None:
        res = calculator.calculate(10, 0)
        self.assertEqual(res["division"], "Error! Division by zero.")

    def test_celsius_to_fahrenheit(self) -> None:
        self.assertAlmostEqual(temp_conv.celsius_to_fahrenheit(0), 32.0)
        self.assertAlmostEqual(temp_conv.celsius_to_fahrenheit(100), 212.0)
        self.assertAlmostEqual(temp_conv.celsius_to_fahrenheit(-40), -40.0)

    def test_format_personal_info(self) -> None:
        output = personal_info.format_personal_info(" Nadim ", " 18 ", " Sylhet ")
        self.assertIn("Nadim", output)
        self.assertIn("18", output)
        self.assertIn("Sylhet", output)


class TestDay02Exercises(unittest.TestCase):
    def test_classify_number(self) -> None:
        self.assertEqual(day2.classify_number(5), "Positive")
        self.assertEqual(day2.classify_number(-3), "Negative")
        self.assertEqual(day2.classify_number(0), "Zero")

    def test_is_leap_year(self) -> None:
        self.assertTrue(day2.is_leap_year(2000))
        self.assertTrue(day2.is_leap_year(2024))
        self.assertFalse(day2.is_leap_year(1900))
        self.assertFalse(day2.is_leap_year(2026))
        with self.assertRaises(ValueError):
            day2.is_leap_year(0)

    def test_find_largest(self) -> None:
        self.assertEqual(day2.find_largest(10, 20, 15), 20)
        self.assertEqual(day2.find_largest(5, 5, 2), 5)
        self.assertEqual(day2.find_largest(-1, -5, -3), -1)


if __name__ == "__main__":
    unittest.main()
