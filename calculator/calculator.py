"""Simple calculator module with add and sub functions.

Provides basic arithmetic operations for numeric types.
"""

from decimal import Decimal
from fractions import Fraction
from numbers import Number
from typing import Any


def _is_numeric(value: Any) -> bool:
    """Check if value is a numeric type (int, float, complex, Decimal, Fraction)."""
    return isinstance(value, (int, float, complex, Decimal, Fraction))


def _validate_numeric(a: Any, b: Any, operation: str) -> None:
    """Validate that both arguments are numeric types."""
    if not _is_numeric(a) or not _is_numeric(b):
        raise TypeError(
            f"Unsupported operand type(s) for {operation}: "
            f"'{type(a).__name__}' and '{type(b).__name__}'"
        )


def add(a: Any, b: Any) -> Any:
    """Return the sum of *a* and *b*.

    Parameters
    ----------
    a, b : numeric types
        Operands to be added. Supported types: int, float, complex, Decimal, Fraction.

    Returns
    -------
    Any
        Result of ``a + b``.

    Raises
    ------
    TypeError
        If ``a`` or ``b`` are not supported numeric types.
    """
    _validate_numeric(a, b, '+')
    return a + b


def sub(a: Any, b: Any) -> Any:
    """Return the difference ``a - b``.

    Parameters
    ----------
    a, b : numeric types
        Operands where *b* is subtracted from *a*. Supported types: int, float, complex, Decimal, Fraction.

    Returns
    -------
    Any
        Result of ``a - b``.

    Raises
    ------
    TypeError
        If ``a`` or ``b`` are not supported numeric types.
    """
    _validate_numeric(a, b, '-')
    return a - b