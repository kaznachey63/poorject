# calculator/test_calculator.py
"""Tests for the simple calculator module."""

import math
import pytest

from calculator.calculator import add, sub

# Helper for type error messages
def _type_error_match(param_name):
    return f"{param_name} must be int or float"

# Normal cases
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (-5, -3, -8),
        (0, 0, 0),
        (10, -4, 6),
        (3.5, 2.1, 5.6),
        (-2.2, 5.0, 2.8),
        (0.0, 5, 5.0),
        (True, 2, 3),  # bool treated as int
    ],
)
def test_add_normal(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (-5, -3, -2),
        (0, 0, 0),
        (10, -4, 14),
        (3.5, 2.1, 1.4),
        (-2.2, 5.0, -7.2),
        (0.0, 5, -5.0),
        (True, 2, -1),
    ],
)
def test_sub_normal(a, b, expected):
    assert sub(a, b) == expected

# Edge cases: large ints, extreme floats
def test_large_ints():
    a = 10 ** 100
    b = 10 ** 101
    assert add(a, b) == a + b
    assert sub(b, a) == b - a

def test_extreme_floats():
    a = 1e-308
    b = 1e308
    assert add(a, b) == a + b
    assert sub(b, a) == b - a

def test_special_floats():
    inf = float("inf")
    ninf = float("-inf")
    nan = float("nan")

    assert math.isinf(add(inf, 1))
    assert math.isinf(add(-inf, -1))
    assert math.isnan(add(nan, 1))

    assert math.isinf(sub(inf, 1))
    assert math.isinf(sub(-inf, -1))
    assert math.isnan(sub(nan, 1))

# Type errors
@pytest.mark.parametrize(
    "func, a, b, bad_param",
    [
        (add, None, 1, "a"),
        (add, 1, "x", "b"),
        (add, [], {}, "a"),
        (sub, {}, 2, "a"),
        (sub, 2, [], "b"),
        (sub, "s", "t", "a"),
    ],
)
def test_type_errors(func, a, b, bad_param):
    with pytest.raises(TypeError) as exc:
        func(a, b)
    # message should start with expected prefix
    assert str(exc.value).startswith(_type_error_match(bad_param))

# Ensure no side effects – numbers are immutable, just a basic sanity check
def test_no_mutation():
    a = 5
    b = 10
    a_copy = a
    b_copy = b
    _ = add(a, b)
    _ = sub(a, b)
    assert a == a_copy and b == b_copy
