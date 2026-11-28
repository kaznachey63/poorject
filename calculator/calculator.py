"""Simple calculator module with basic arithmetic operations.

Supports integers and decimal numbers (float). Division by zero raises ZeroDivisionError.
"""

__all__ = ("add", "subtract", "multiply", "divide")

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of a and b."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of a and b (a - b)."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of a and b."""
    return a * b


def divide(a: Number, b: Number) -> Number:
    """Return the quotient of a and b (a / b).

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


if __name__ == "__main__":
    # Simple demo / sanity check
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"subtract(10, 4) = {subtract(10, 4)}")
    print(f"multiply(3, 5) = {multiply(3, 5)}")
    print(f"divide(8, 2) = {divide(8, 2)}")
    print(f"divide(5.5, 2) = {divide(5.5, 2)}")
    try:
        divide(1, 0)
    except ZeroDivisionError as e:
        print(f"divide(1, 0) raised ZeroDivisionError: {e}")