# calculator/test_calculator.py
"""Tests for the calculator module's add and sub functions.

Covers typical usage with ints, floats, Decimals, mixed types, edge cases
(like large numbers, zero, negatives) and error handling for unsupported
operands or unsupported operations.
"""

import pytest
from decimal import Decimal

from calculator import add, sub


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),                     # int + int
        (0, 0, 0),                     # zeros
        (-5, 3, -2),                    # negative int
        (1_000_000_000_000, 2, 1_000_000_000_002),  # large int
        (1.5, 2.5, 4.0),               # float + float
        (-1.2, 0.2, -1.0),             # negative float
        (Decimal('1.1'), Decimal('2.2'), Decimal('3.3')),
        (Decimal('5'), 2, Decimal('7')),
        (2, Decimal('3.5'), Decimal('5.5')),
    ],
)
def test_add_typical(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),                     # int - int
        (0, 0, 0),                     # zeros
        (-5, -3, -2),                  # negatives
        (1_000_000_000_000, 2, 999_999_999_998),
        (5.5, 2.2, 3.3),               # float - float
        (-1.5, 0.5, -2.0),             # negative float result
        (Decimal('5.5'), Decimal('2.2'), Decimal('3.3')),
        (Decimal('10'), 4, Decimal('6')),
        (7, Decimal('2.5'), Decimal('4.5')),
    ],
)
def test_sub_typical(a, b, expected):
    assert sub(a, b) == expected


# Error cases: unsupported operand types should raise TypeError
@pytest.mark.parametrize(
    "func, a, b",
    [
        (add, "1", 2),
        (add, 1, "2"),
        (add, None, 0),
        (sub, "a", "b"),
        (sub, [], 1),
    ],
)
def test_type_error_unsupported_operands(func, a, b):
    with pytest.raises(TypeError):
        func(a, b)


# Edge case: object that passes the Number check but does not support the operator
class BadNumber:
    # Inherit from numbers.Number to pass the isinstance check
    pass

# Monkey‑patch isinstance check by making BadNumber subclass of Number via registration
import numbers
numbers.Number.register(BadNumber)

def test_add_unsupported_operation():
    # BadNumber instance passes validation but addition will fail inside add()
    with pytest.raises(TypeError):
        add(BadNumber(), BadNumber())

def test_sub_unsupported_operation():
    with pytest.raises(TypeError):
        sub(BadNumber(), BadNumber())
