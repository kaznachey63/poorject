def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return the quotient of a divided by b.

    Raises:
        ZeroDivisionError: if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


if __name__ == "__main__":
    # Testing with integers
    print("Integer operations:")
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"subtract(5, 3) = {subtract(5, 3)}")
    print(f"multiply(2, 3) = {multiply(2, 3)}")
    print(f"divide(6, 3) = {divide(6, 3)}")

    # Testing with decimals
    print("\nDecimal operations:")
    print(f"add(2.5, 3.5) = {add(2.5, 3.5)}")
    print(f"subtract(5.5, 3.5) = {subtract(5.5, 3.5)}")
    print(f"multiply(2.5, 3.5) = {multiply(2.5, 3.5)}")
    print(f"divide(6.5, 3.5) = {divide(6.5, 3.5)}")

    # Testing division by zero
    print("\nDivision by zero test:")
    try:
        divide(1, 0)
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError caught: {e}")