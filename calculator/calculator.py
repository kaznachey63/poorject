"""Simple calculator module with basic arithmetic operations."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a and b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed")
    return a / b


if __name__ == "__main__":
    # Simple demo / sanity check
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"subtract(5.5, 2.2) = {subtract(5.5, 2.2)}")
    print(f"multiply(4, 3) = {multiply(4, 3)}")
    print(f"divide(10, 2) = {divide(10, 2)}")
    try:
        divide(1, 0)
    except ZeroDivisionError as e:
        print(f"divide(1, 0) raised ZeroDivisionError: {e}")