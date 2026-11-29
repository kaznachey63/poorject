# calculator/calculator.py
"""Basic calculator module implementing add and sub functions.

The functions accept numeric types (int, float, Decimal) and any object that
supports the corresponding operator. If the operation is not supported a
TypeError is raised.
"""

from __future__ import annotations

from decimal import Decimal
from numbers import Number
from typing import Any


def _validate_operands(a: Any, b: Any) -> None:
    """Validate that *a* and *b* are numeric types.

    Accepts ``int``, ``float`` and ``Decimal`` (or subclasses). Raises
    ``TypeError`` for anything else.
    """
    if not isinstance(a, (Number, Decimal)):
        raise TypeError(f"Unsupported operand type for add/sub: {type(a)!r}")
    if not isinstance(b, (Number, Decimal)):
        raise TypeError(f"Unsupported operand type for add/sub: {type(b)!r}")


def add(a: Any, b: Any) -> Any:
    """Return ``a + b``.

    Parameters
    ----------
    a, b: numeric types (int, float, Decimal) or any object that implements
        ``__add__`` with a compatible type.

    Raises
    ------
    TypeError
        If either operand is of an unsupported type or the operation fails.
    """
    _validate_operands(a, b)
    try:
        return a + b
    except Exception as exc:
        raise TypeError("Addition not supported for given operand types") from exc


def sub(a: Any, b: Any) -> Any:
    """Return ``a - b``.

    Parameters
    ----------
    a, b: numeric types (int, float, Decimal) or any object that implements
        ``__sub__`` with a compatible type.

    Raises
    ------
    TypeError
        If either operand is of an unsupported type or the operation fails.
    """
    _validate_operands(a, b)
    try:
        return a - b
    except Exception as exc:
        raise TypeError("Subtraction not supported for given operand types") from exc
