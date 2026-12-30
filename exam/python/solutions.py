"""Runnable reference solutions for all 18 CST Diploma Python exam problems.

Covers every question listed in `exam/python/python_quetion.md` (Questions 1–17,
including 15(1) and 15(2)) with type hints, input validation, and a CLI demo.
"""

from __future__ import annotations

import argparse
import cmath
import math
from typing import List, Tuple, Union

Number = Union[int, float]
RootType = Union[float, complex]


# 1. তিনটি সংখ্যার মধ্যে বড় সংখ্যা নির্ণয়
def max_of_three(a: Number, b: Number, c: Number) -> Number:
    """Return the largest of three numbers."""
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c


# 2. তিনটি সংখ্যার মধ্যে ছোট সংখ্যা নির্ণয়
def min_of_three(a: Number, b: Number, c: Number) -> Number:
    """Return the smallest of three numbers."""
    if a <= b and a <= c:
        return a
    if b <= c:
        return b
    return c


# 3. দ্বিঘাত সমীকরণের মূল নির্ণয় (ax^2 + bx + c = 0)
def solve_quadratic(a: float, b: float, c: float) -> Tuple[RootType, RootType]:
    """Return the two roots (real or complex) of ax^2 + bx + c = 0."""
    if a == 0:
        raise ValueError("Coefficient 'a' must be non-zero for a quadratic equation.")
    discriminant = b * b - 4.0 * a * c
    if discriminant >= 0:
        sqrt_d = math.sqrt(discriminant)
        return ((-b + sqrt_d) / (2.0 * a), (-b - sqrt_d) / (2.0 * a))
    sqrt_d_c = cmath.sqrt(discriminant)
    return ((-b + sqrt_d_c) / (2.0 * a), (-b - sqrt_d_c) / (2.0 * a))


# 4. সেন্টিগ্রেড/সেলসিয়াস থেকে ফারেনহাইট কনভার্ট
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to Fahrenheit."""
    return (celsius * 9.0 / 5.0) + 32.0


# 5. ফারেনহাইট থেকে সেন্টিগ্রেড/সেলসিয়াস কনভার্ট
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert degrees Fahrenheit to Celsius."""
    return (fahrenheit - 32.0) * 5.0 / 9.0


# 6. অসম বাহুর ক্ষেত্রে ত্রিভুজের ক্ষেত্রফল (Heron's formula)
def triangle_area_heron(a: float, b: float, c: float) -> float:
    """Compute the area of a triangle given three side lengths using Heron's formula."""
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Triangle side lengths must be positive.")
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Sides do not satisfy the triangle inequality.")
    s = (a + b + c) / 2.0
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


# 7. ত্রিভুজের ক্ষেত্রফল (ভূমি ও উচ্চতা)
def triangle_area_base_height(base: float, height: float) -> float:
    """Compute the area of a triangle from base and height."""
    if base <= 0 or height <= 0:
        raise ValueError("Base and height must be positive.")
    return 0.5 * base * height


# 8. বৃত্তের ক্ষেত্রফল নির্ণয়
def circle_area(radius: float) -> float:
    """Compute the area of a circle given its radius."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * radius * radius


# 9. লিপ ইয়ার নির্ণয়
def is_leap_year(year: int) -> bool:
    """Return True if `year` is a Gregorian leap year."""
    if year <= 0:
        raise ValueError("Year must be a positive integer.")
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# 10. ফাংশন ব্যবহার করে ধনাত্মক পূর্ণ সংখ্যার ফ্যাক্টোরিয়াল নির্ণয়
def factorial(n: int) -> int:
    """Compute n! for a non-negative integer n."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# 11. 1 + 2 + 3 + ... + 100 সিরিজের যোগফল
def sum_1_to_100() -> int:
    """Return the sum of integers from 1 to 100."""
    return sum_1_to_n(100)


# 12. 1 + 3 + 5 + ... + 99 (১ থেকে ১০০ পর্যন্ত বিজোড় সংখ্যার যোগফল)
def sum_odd_up_to_100() -> int:
    """Return the sum of odd integers from 1 to 100 (1 + 3 + ... + 99)."""
    return sum(range(1, 101, 2))


# 13. 1 + 2 + 3 + ... + n সংখ্যার যোগফল
def sum_1_to_n(n: int) -> int:
    """Return the sum of integers from 1 to n (0 if n == 0)."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer.")
    return n * (n + 1) // 2


# 14. 1^2 + 2^2 + 3^2 + ... + 100^2 সিরিজের যোগফল
def sum_squares_1_to_100() -> int:
    """Return 1^2 + 2^2 + ... + 100^2."""
    return sum(i * i for i in range(1, 101))


# 15 (1). 3^2 + 6^2 + 9^2 + ... + 99^2 সিরিজের যোগফল
def sum_squares_multiples_of_3_to_99() -> int:
    """Return 3^2 + 6^2 + 9^2 + ... + 99^2."""
    return sum(i * i for i in range(3, 100, 3))


# 15 (2). ১ থেকে ১০০ পর্যন্ত মৌলিক সংখ্যা বের করা
def primes_up_to(limit: int = 100) -> List[int]:
    """Return all prime numbers in [2, limit] using trial division."""
    if limit < 2:
        return []
    primes: List[int] = []
    for num in range(2, limit + 1):
        is_prime = True
        for d in range(2, math.isqrt(num) + 1):
            if num % d == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes


# 16. ১ থেকে ১০০ পর্যন্ত ৭ দ্বারা বিভাজ্য সংখ্যার যোগফল
def sum_divisible_by_7_to_100() -> int:
    """Return the sum of integers in [1, 100] divisible by 7."""
    return sum(i for i in range(1, 101) if i % 7 == 0)


# 17. প্রথম n টি ফিবোনাচ্চি সংখ্যা বের করা
def fibonacci_sequence(n: int) -> List[int]:
    """Return the first `n` Fibonacci numbers starting from 0, 1, 1, 2, ..."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer.")
    if n == 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq


def run_demo() -> None:
    """Print sample outputs for all 18 CST Python exam programs."""
    print("=== CST Diploma Python Exam Reference Solutions ===")
    print(f"01. max_of_three(12, 45, 29)      = {max_of_three(12, 45, 29)}")
    print(f"02. min_of_three(12, 45, 29)      = {min_of_three(12, 45, 29)}")
    print(f"03. solve_quadratic(1, -5, 6)     = {solve_quadratic(1, -5, 6)}")
    print(f"04. celsius_to_fahrenheit(37)     = {celsius_to_fahrenheit(37):.2f} F")
    print(f"05. fahrenheit_to_celsius(98.6)   = {fahrenheit_to_celsius(98.6):.2f} C")
    print(f"06. triangle_area_heron(3, 4, 5)  = {triangle_area_heron(3, 4, 5):.2f}")
    print(f"07. triangle_area_base_height(6,4)= {triangle_area_base_height(6, 4):.2f}")
    print(f"08. circle_area(5)                = {circle_area(5):.4f}")
    print(f"09. is_leap_year(2024)            = {is_leap_year(2024)}")
    print(f"10. factorial(6)                  = {factorial(6)}")
    print(f"11. sum_1_to_100()                = {sum_1_to_100()}")
    print(f"12. sum_odd_up_to_100()           = {sum_odd_up_to_100()}")
    print(f"13. sum_1_to_n(50)                = {sum_1_to_n(50)}")
    print(f"14. sum_squares_1_to_100()        = {sum_squares_1_to_100()}")
    print(f"15a. sum_squares_multiples_of_3() = {sum_squares_multiples_of_3_to_99()}")
    print(f"15b. primes_up_to(100) count      = {len(primes_up_to(100))} primes")
    print(f"16. sum_divisible_by_7_to_100()   = {sum_divisible_by_7_to_100()}")
    print(f"17. fibonacci_sequence(10)        = {fibonacci_sequence(10)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="CST Diploma Python Exam Reference Solutions CLI"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run sample evaluations for all 18 exam questions.",
    )
    args = parser.parse_args()
    if args.demo:
        run_demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
