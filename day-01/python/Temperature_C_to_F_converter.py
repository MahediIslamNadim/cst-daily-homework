"""Convert temperature from Celsius to Fahrenheit."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to degrees Fahrenheit using F = (C * 9/5) + 32."""
    return (celsius * (9 / 5)) + 32


def main() -> None:
    while True:
        try:
            celsius = float(input("Enter your temperature (°C): "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius:g}°C = {fahrenheit:.2f}°F")


if __name__ == "__main__":
    main()
