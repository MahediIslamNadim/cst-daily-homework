"""Basic arithmetic calculator for CST Day 1 Python homework."""


def calculate(number1: float, number2: float) -> dict[str, float | str]:
    """Return addition, subtraction, multiplication, and safe division results."""
    return {
        "addition": number1 + number2,
        "subtraction": number1 - number2,
        "multiplication": number1 * number2,
        "division": number1 / number2 if number2 != 0 else "Error! Division by zero.",
    }


def _read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main() -> None:
    number1 = _read_float("Enter first number: ")
    number2 = _read_float("Enter second number: ")
    results = calculate(number1, number2)

    print("\n------------------ OUTPUT ------------------")
    print(f"Addition is       : {results['addition']}")
    print(f"Subtraction is    : {results['subtraction']}")
    print(f"Multiplication is : {results['multiplication']}")
    print(f"Division is       : {results['division']}")


if __name__ == "__main__":
    main()
