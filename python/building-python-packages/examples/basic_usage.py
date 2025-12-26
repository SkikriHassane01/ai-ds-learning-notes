"""Example usage of MyLib package."""

from Package.math import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers
)

def main():
    """Demonstrate basic math operations."""
    print("MyLib Math Operations Demo")
    print("-" * 25)

    # Addition
    a, b = 10, 5
    result = add_numbers(a, b)
    print(f"{a} + {b} = {result}")

    # Subtraction
    result = subtract_numbers(a, b)
    print(f"{a} - {b} = {result}")

    # Multiplication
    result = multiply_numbers(a, b)
    print(f"{a} * {b} = {result}")

    # Division
    result = divide_numbers(a, b)
    print(f"{a} / {b} = {result}")

    # Error handling example
    try:
        result = divide_numbers(a, 0)
    except ValueError as e:
        print(f"\nError handling example:")
        print(f"Attempting to divide by zero: {e}")

    # Using with floating point numbers
    x, y = 3.14, 2.0
    print(f"\nFloating point operations:")
    print(f"{x} * {y} = {multiply_numbers(x, y)}")

if __name__ == "__main__":
    main()
