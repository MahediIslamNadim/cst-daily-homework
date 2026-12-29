"""CST Day 2 Python exercises: number sign, leap year, and largest of three."""


def classify_number(num: int) -> str:
    """Return 'Positive', 'Negative', or 'Zero' for an integer."""
    if num > 0:
        return "Positive"
    if num < 0:
        return "Negative"
    return "Zero"


def is_leap_year(year: int) -> bool:
    """Return True if the Gregorian calendar year is a leap year."""
    if year <= 0:
        raise ValueError("Year must be a positive integer.")
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def find_largest(a: float, b: float, c: float) -> float:
    """Return the largest of three numbers."""
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


def _read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main() -> None:
    # Task 1: Positive, Negative, or Zero
    num = _read_int("Enter a number: ")
    print(classify_number(num))

    # Task 2: Leap Year Checker
    while True:
        year = _read_int("Enter a year: ")
        try:
            print("Leap year" if is_leap_year(year) else "Not leap year")
            break
        except ValueError as err:
            print(err)

    # Task 3: Largest of Three Numbers
    a = _read_int("Enter a: ")
    b = _read_int("Enter b: ")
    c = _read_int("Enter c: ")
    print("Largest:", find_largest(a, b, c))


if __name__ == "__main__":
    main()
