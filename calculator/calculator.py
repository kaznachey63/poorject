"""Simple calculator module with basic arithmetic operations."""

from typing import Union

Number = Union[int, float]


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
    # Simple demo / sanity checks
    print("add(2, 3)       =", add(2, 3))
    print("subtract(5, 2)  =", subtract(5, 2))
    print("multiply(3, 4)  =", multiply(3, 4))
    print("divide(10, 2)   =", divide(10, 2))
    print("divide(7, 2)    =", divide(7, 2))
    try:
        divide(1, 0)
    except ZeroDivisionError as e:
        print("divide(1, 0)    -> ZeroDivisionError:", e)