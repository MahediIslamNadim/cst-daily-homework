"""Collect and display basic personal information."""


def format_personal_info(name: str, age: str, address: str) -> str:
    """Return a formatted summary of personal details."""
    return (
        "------------------ PERSONAL INFO ------------------\n"
        f"Your Name    : {name.strip()}\n"
        f"Your Age     : {age.strip()}\n"
        f"Your Address : {address.strip()}"
    )


def main() -> None:
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    address = input("Enter your address: ")
    print(format_personal_info(name, age, address))


if __name__ == "__main__":
    main()
