"""Automated unit tests for CST Diploma Python exam solutions and exam study assets."""

from pathlib import Path
import importlib.util
import math
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_PATH = REPO_ROOT / "exam" / "python" / "solutions.py"

spec = importlib.util.spec_from_file_location("exam_python_solutions", SOLUTIONS_PATH)
assert spec is not None and spec.loader is not None
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)


class TestBasicComparisonAndMath(unittest.TestCase):
    def test_max_and_min_of_three(self) -> None:
        self.assertEqual(sol.max_of_three(10, 25, 17), 25)
        self.assertEqual(sol.max_of_three(-5, -2, -9), -2)
        self.assertEqual(sol.min_of_three(10, 25, 17), 10)
        self.assertEqual(sol.min_of_three(-5, -2, -9), -9)

    def test_quadratic_real_and_complex_roots(self) -> None:
        r1, r2 = sol.solve_quadratic(1, -5, 6)
        self.assertAlmostEqual(r1, 3.0)
        self.assertAlmostEqual(r2, 2.0)

        c1, c2 = sol.solve_quadratic(1, 0, 1)
        self.assertEqual(c1, 1j)
        self.assertEqual(c2, -1j)

        with self.assertRaises(ValueError):
            sol.solve_quadratic(0, 2, 1)

    def test_temperature_conversions(self) -> None:
        self.assertAlmostEqual(sol.celsius_to_fahrenheit(0.0), 32.0)
        self.assertAlmostEqual(sol.celsius_to_fahrenheit(100.0), 212.0)
        self.assertAlmostEqual(sol.fahrenheit_to_celsius(32.0), 0.0)
        self.assertAlmostEqual(sol.fahrenheit_to_celsius(212.0), 100.0)


class TestGeometryAndCalendar(unittest.TestCase):
    def test_triangle_area_heron(self) -> None:
        self.assertAlmostEqual(sol.triangle_area_heron(3, 4, 5), 6.0)
        with self.assertRaises(ValueError):
            sol.triangle_area_heron(1, 2, 10)
        with self.assertRaises(ValueError):
            sol.triangle_area_heron(-3, 4, 5)

    def test_triangle_base_height_and_circle_area(self) -> None:
        self.assertAlmostEqual(sol.triangle_area_base_height(10, 5), 25.0)
        self.assertAlmostEqual(sol.circle_area(2.0), 4.0 * math.pi)
        with self.assertRaises(ValueError):
            sol.circle_area(-1.0)

    def test_leap_year_gregorian_rules(self) -> None:
        self.assertTrue(sol.is_leap_year(2024))
        self.assertTrue(sol.is_leap_year(2000))
        self.assertFalse(sol.is_leap_year(1900))
        self.assertFalse(sol.is_leap_year(2026))
        with self.assertRaises(ValueError):
            sol.is_leap_year(0)


class TestSeriesPrimesAndFibonacci(unittest.TestCase):
    def test_factorial(self) -> None:
        self.assertEqual(sol.factorial(0), 1)
        self.assertEqual(sol.factorial(5), 120)
        with self.assertRaises(ValueError):
            sol.factorial(-3)

    def test_series_sums(self) -> None:
        self.assertEqual(sol.sum_1_to_100(), 5050)
        self.assertEqual(sol.sum_odd_up_to_100(), 2500)
        self.assertEqual(sol.sum_1_to_n(10), 55)
        self.assertEqual(sol.sum_squares_1_to_100(), 338350)
        # 3^2 * (1^2 + 2^2 + ... + 33^2) = 9 * (33 * 34 * 67 / 6) = 112761
        self.assertEqual(sol.sum_squares_multiples_of_3_to_99(), 112761)
        # 7 * (1 + 2 + ... + 14) = 7 * 105 = 735
        self.assertEqual(sol.sum_divisible_by_7_to_100(), 735)

    def test_primes_up_to_100(self) -> None:
        primes = sol.primes_up_to(100)
        self.assertEqual(len(primes), 25)
        self.assertEqual(primes[0], 2)
        self.assertEqual(primes[-1], 97)

    def test_fibonacci_sequence(self) -> None:
        self.assertEqual(sol.fibonacci_sequence(0), [])
        self.assertEqual(sol.fibonacci_sequence(1), [0])
        self.assertEqual(
            sol.fibonacci_sequence(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        )


class TestExamStudyAssets(unittest.TestCase):
    def test_basic_electronics_questions_present(self) -> None:
        elec_dir = REPO_ROOT / "exam" / "Basic_Electronic"
        self.assertTrue((elec_dir / "suggestion.md").is_file())
        for idx in range(1, 13):
            q_file = elec_dir / f"question_{idx:02d}.md"
            self.assertTrue(q_file.is_file(), f"Missing {q_file.name}")
            self.assertGreater(len(q_file.read_text(encoding="utf-8").strip()), 0)

    def test_exam_index_exists(self) -> None:
        index_md = (REPO_ROOT / "exam" / "EXAM_STUDY_INDEX.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("solutions.py", index_md)
        self.assertIn("question_01.md", index_md)


if __name__ == "__main__":
    unittest.main()
