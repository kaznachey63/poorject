"""Simple calculator module with basic arithmetic operations."""

from typing import Union


class Calculator:
    """A simple calculator class that performs basic arithmetic operations."""

    def __init__(self, precision: int = 10):
        """
        Initialize the calculator with a given precision.

        Args:
            precision: Number of decimal places for rounding results.
        """
        self.precision = precision

    def add(self, a: float, b: float) -> float:
        """
        Add two numbers.

        Args:
            a: First number.
            b: Second number.

        Returns:
            Sum of a and b, rounded to configured precision.
        """
        return round(a + b, self.precision)

    def subtract(self, a: float, b: float) -> float:
        """
        Subtract b from a.

        Args:
            a: Minuend.
            b: Subtrahend.

        Returns:
            Difference of a and b, rounded to configured precision.
        """
        return round(a - b, self.precision)

    def multiply(self, a: float, b: float) -> float:
        """
        Multiply two numbers.

        Args:
            a: First factor.
            b: Second factor.

        Returns:
            Product of a and b, rounded to configured precision.
        """
        return round(a * b, self.precision)

    def divide(self, a: float, b: float) -> float:
        """
        Divide a by b.

        Args:
            a: Dividend.
            b: Divisor.

        Returns:
            Quotient of a and b, rounded to configured precision.

        Raises:
            ZeroDivisionError: If b is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        return round(a / b, self.precision)

    def power(self, a: float, b: float) -> float:
        """
        Raise a to the power of b.

        Args:
            a: Base.
            b: Exponent.

        Returns:
            a raised to the power of b, rounded to configured precision.
        """
        return round(a ** b, self.precision)

    def sqrt(self, a: float) -> float:
        """
        Calculate the square root of a number.

        Args:
            a: Number to calculate square root of.

        Returns:
            Square root of a, rounded to configured precision.

        Raises:
            ValueError: If a is negative.
        """
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return round(a ** 0.5, self.precision)


# Default calculator instance with default precision
_default_calculator = Calculator()


def add(a: float, b: float) -> float:
    """Add two numbers using the default calculator."""
    return _default_calculator.add(a, b)


def subtract(a: float, b: float) -> float:
    """Subtract b from a using the default calculator."""
    return _default_calculator.subtract(a, b)


def multiply(a: float, b: float) -> float:
    """Multiply two numbers using the default calculator."""
    return _default_calculator.multiply(a, b)


def divide(a: float, b: float) -> float:
    """Divide a by b using the default calculator."""
    return _default_calculator.divide(a, b)


def power(a: float, b: float) -> float:
    """Raise a to the power of b using the default calculator."""
    return _default_calculator.power(a, b)


def sqrt(a: float) -> float:
    """Calculate the square root of a number using the default calculator."""
    return _default_calculator.sqrt(a)