"""Starter template for your Computer Programming (FOCP) portfolio project.

Replace this module docstring and the placeholder code with your own project.
"""


def greet_user(name: str) -> str:
    """Return a formatted greeting message for the given name."""
    cleaned_name = name.strip() or "Student"
    return f"Hello, {cleaned_name}! Welcome to your FOCP project."


def main() -> None:
    """Entry point for the portfolio project."""
    user_name = input("Enter your name: ")
    print(greet_user(user_name))


if __name__ == "__main__":
    main()
