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
    # Addition
    print(f"add(5, 3) = {add(5, 3)}")
    print(f"add(2.5, 3.5) = {add(2.5, 3.5)}")

    # Subtraction
    print(f"subtract(5, 3) = {subtract(5, 3)}")
    print(f"subtract(5.5, 2.5) = {subtract(5.5, 2.5)}")

    # Multiplication
    print(f"multiply(5, 3) = {multiply(5, 3)}")
    print(f"multiply(2.5, 4.0) = {multiply(2.5, 4.0)}")

    # Division
    print(f"divide(10, 3) = {divide(10, 3)}")
    print(f"divide(10.0, 2.0) = {divide(10.0, 2.0)}")

    # Division by zero error
    try:
        divide(5, 0)
    except ZeroDivisionError as e:
        print(f"divide(5, 0) raised ZeroDivisionError: {e}")