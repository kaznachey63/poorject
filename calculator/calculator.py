# calculator/calculator.py
"""Simple calculator module.

Provides two functions:
- `add(a, b)`: returns the sum of ``a`` and ``b``.
- `sub(a, b)`: returns the difference ``a - b``.

Both functions accept ``int`` and ``float`` (including ``bool`` which is a subclass of ``int``).
If any argument is not a number, a ``TypeError`` with a clear message is raised.
"""

from __future__ import annotations

from typing import Union

Number = Union[int, float]


def _validate_number(value, name: str) -> Number:
    """Validate that *value* is an ``int`` or ``float``.

    ``bool`` passes because it is a subclass of ``int``.
    Raises ``TypeError`` with a descriptive message if validation fails.
    """
    if isinstance(value, (int, float)):
        return value
    raise TypeError(f"{name} must be int or float, got {type(value).__name__}")


def add(a, b) -> Number:
    """Return the sum of *a* and *b*.

    Parameters
    ----------
    a, b : int or float
        Operands to be added.

    Returns
    -------
    int or float
        The arithmetic sum.

    Raises
    ------
    TypeError
        If either argument is not a number.
    """
    a_val = _validate_number(a, "a")
    b_val = _validate_number(b, "b")
    return a_val + b_val


def sub(a, b) -> Number:
    """Return the difference ``a - b``.

    Parameters
    ----------
    a, b : int or float
        Operands.

    Returns
    -------
    int or float
        The arithmetic difference.

    Raises
    ------
    TypeError
        If either argument is not a number.
    """
    a_val = _validate_number(a, "a")
    b_val = _validate_number(b, "b")
    return a_val - b_val
