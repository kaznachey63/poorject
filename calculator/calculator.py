"""Simple calculator module with basic arithmetic operations.

Supports integers and decimal numbers (floats).
Raises ZeroDivisionError when dividing by zero.
"""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b (a - b)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b.

    Args:
        a: Dividend (numerator).
        b: Divisor (denominator).

    Returns:
        The result of a / b as a float.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


if __name__ == "__main__":
    # Quick manual test
    print("Calculator module loaded.")
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"subtract(10, 4) = {subtract(10, 4)}")
    print(f"multiply(3, 5) = {multiply(3, 5)}")
    print(f"divide(10, 2) = {divide(10, 2)}")
    print(f"divide(7, 2) = {divide(7, 2)}")
    try:
        divide(5, 0)
    except ZeroDivisionError as e:
        print(f"divide(5, 0) raised ZeroDivisionError: {e}")