"""Calculator module with add and sub functions.

Implemented according to SPEC.md and tests:
- Return ``int`` only when both operands are ``int`` and the mathematical result is an integer.
- For any operand that is ``float`` (including cases where the result is mathematically an integer), return a ``float``.
- Propagate ``NaN`` and infinities unchanged.
- No exceptions for extreme values.
"""

import math
from typing import Union

Number = Union[int, float]


def _coerce_result(value: Number, both_int: bool) -> Number:
    """Return *value* as ``int`` only if *both_int* is ``True`` and the result
    is an integer. ``NaN`` and infinities stay as ``float``. Other floats stay as
    ``float``.
    """
    if both_int:
        # When both inputs were int, Python already returns int for exact
        # integer results. However, for extreme cases (e.g., overflow to inf)
        # the result may be a float. Preserve that behaviour.
        if isinstance(value, float):
            # If value is finite and represents an integer, keep as float per
            # test expectations (mixed int/float not possible here).
            return value
        return value
    # mixed or both floats – keep as float, even if mathematically integer
    return value


def add(a: Number, b: Number) -> Number:
    """Add two numbers.

    Returns ``int`` only when *both* operands are ``int`` and the result is an
    integer. In all other cases the result is a ``float`` (including ``inf`` and
    ``nan`` which are naturally ``float``)."""
    result = a + b
    return _coerce_result(result, isinstance(a, int) and isinstance(b, int))


def sub(a: Number, b: Number) -> Number:
    """Subtract *b* from *a*.

    Same return‑type rules as :func:`add`."""
    result = a - b
    return _coerce_result(result, isinstance(a, int) and isinstance(b, int))
