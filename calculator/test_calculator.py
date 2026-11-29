"""Tests for calculator module."""

import pytest
from decimal import Decimal
from fractions import Fraction
from calculator.calculator import add, sub


# =============================================================================
# Basic cases
# =============================================================================

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (-5, -3, -8),
    (100, 200, 300),
])
def test_add_int(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (1.5, 2.5, 4.0),
    (0.1, 0.2, 0.3),
    (-1.5, 1.5, 0.0),
    (3.14, 2.86, 6.0),
])
def test_add_float(a, b, expected):
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a, b, expected", [
    (5, 2, 3),
    (0, 0, 0),
    (-5, -3, -2),
    (10, 20, -10),
    (-10, -5, -5),
])
def test_sub_int(a, b, expected):
    assert sub(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (5.5, 2.2, 3.3),
    (0.1, 0.2, -0.1),
    (-1.5, 1.5, -3.0),
    (3.14, 2.14, 1.0),
])
def test_sub_float(a, b, expected):
    assert sub(a, b) == pytest.approx(expected)


# =============================================================================
# Zero cases
# =============================================================================

def test_add_zero():
    assert add(5, 0) == 5
    assert add(0, 5) == 5
    assert add(0.0, 0.0) == 0.0


def test_sub_zero():
    assert sub(5, 0) == 5
    assert sub(0, 5) == -5
    assert sub(0.0, 0.0) == 0.0


# =============================================================================
# Edge cases: large numbers
# =============================================================================

def test_add_large_numbers():
    assert add(10**18, 10**18) == 2 * 10**18
    assert add(-10**18, 10**18) == 0


def test_sub_large_numbers():
    assert sub(10**18, 10**18) == 0
    assert sub(10**18, -10**18) == 2 * 10**18


# =============================================================================
# Edge cases: float precision
# =============================================================================

def test_add_float_precision():
    # Classic floating point issue
    result = add(0.1, 0.2)
    assert result == pytest.approx(0.3, rel=1e-9)


def test_sub_float_precision():
    result = sub(0.3, 0.1)
    assert result == pytest.approx(0.2, rel=1e-9)


def test_add_very_small_floats():
    result = add(1e-15, 2e-15)
    assert result == pytest.approx(3e-15, rel=1e-9)


# =============================================================================
# Edge cases: Decimal
# =============================================================================

def test_add_decimal():
    a = Decimal("0.1")
    b = Decimal("0.2")
    result = add(a, b)
    assert result == Decimal("0.3")


def test_sub_decimal():
    a = Decimal("0.3")
    b = Decimal("0.1")
    result = sub(a, b)
    assert result == Decimal("0.2")


def test_add_decimal_precision():
    a = Decimal("1.123456789")
    b = Decimal("2.987654321")
    result = add(a, b)
    assert result == Decimal("4.111111110")


# =============================================================================
# Edge cases: Fraction
# =============================================================================

def test_add_fraction():
    a = Fraction(1, 3)
    b = Fraction(1, 6)
    result = add(a, b)
    assert result == Fraction(1, 2)


def test_sub_fraction():
    a = Fraction(3, 4)
    b = Fraction(1, 4)
    result = sub(a, b)
    assert result == Fraction(1, 2)


def test_add_fraction_complex():
    a = Fraction(22, 7)
    b = Fraction(1, 7)
    result = add(a, b)
    assert result == Fraction(23, 7)


# =============================================================================
# Edge cases: mixed types
# =============================================================================

def test_add_int_float():
    result = add(1, 2.5)
    assert result == 3.5


def test_add_float_int():
    result = add(2.5, 1)
    assert result == 3.5


def test_add_int_decimal():
    result = add(1, Decimal("2.5"))
    assert result == Decimal("3.5")


def test_add_decimal_int():
    result = add(Decimal("2.5"), 1)
    assert result == Decimal("3.5")


def test_add_int_fraction():
    result = add(1, Fraction(1, 2))
    assert result == Fraction(3, 2)


def test_add_fraction_int():
    result = add(Fraction(1, 2), 1)
    assert result == Fraction(3, 2)


def test_sub_int_float():
    result = sub(5, 2.5)
    assert result == 2.5


def test_sub_float_int():
    result = sub(5.0, 2)
    assert result == 3.0


def test_sub_decimal_int():
    result = sub(Decimal("5.0"), 2)
    assert result == Decimal("3.0")


def test_sub_int_fraction():
    result = sub(1, Fraction(1, 2))
    assert result == Fraction(1, 2)


# =============================================================================
# Error cases: TypeError
# =============================================================================

@pytest.mark.parametrize("a, b", [
    ("1", 2),
    (1, "2"),
    ("hello", "world"),
    (None, 1),
    (1, None),
    (None, None),
    ([1, 2], 3),
    (1, [4, 5]),
    ({}, 1),
    (1, {}),
    ({"a": 1}, {"b": 2}),
])
def test_add_type_error(a, b):
    with pytest.raises(TypeError):
        add(a, b)


@pytest.mark.parametrize("a, b", [
    ("5", 2),
    (5, "2"),
    ("hello", "world"),
    (None, 1),
    (1, None),
    (None, None),
    ([1, 2], 3),
    (1, [4, 5]),
    ({}, 1),
    (1, {}),
    ({"a": 1}, {"b": 2}),
])
def test_sub_type_error(a, b):
    with pytest.raises(TypeError):
        sub(a, b)


# =============================================================================
# Properties: commutativity
# =============================================================================

@pytest.mark.parametrize("a, b", [
    (1, 2),
    (1.5, 2.5),
    (-5, 3),
    (0, 100),
    (Decimal("1.1"), Decimal("2.2")),
    (Fraction(1, 3), Fraction(1, 6)),
])
def test_add_commutativity(a, b):
    assert add(a, b) == add(b, a)


# Note: sub is NOT commutative, but we can test anti-commutativity property
@pytest.mark.parametrize("a, b", [
    (5, 3),
    (5.5, 2.2),
    (-5, 3),
    (Decimal("5.0"), Decimal("3.0")),
    (Fraction(3, 4), Fraction(1, 4)),
])
def test_sub_anti_commutativity(a, b):
    assert sub(a, b) == -sub(b, a)


# =============================================================================
# Properties: add/sub relationship
# =============================================================================

@pytest.mark.parametrize("a, b", [
    (10, 3),
    (10.5, 3.2),
    (-5, 2),
    (Decimal("10.0"), Decimal("3.0")),
    (Fraction(10, 3), Fraction(1, 3)),
])
def test_add_sub_inverse(a, b):
    # add(a, b) - b == a
    result = sub(add(a, b), b)
    assert result == pytest.approx(a) if isinstance(a, float) else result == a


@pytest.mark.parametrize("a, b", [
    (10, 3),
    (10.5, 3.2),
    (-5, 2),
    (Decimal("10.0"), Decimal("3.0")),
    (Fraction(10, 3), Fraction(1, 3)),
])
def test_sub_add_inverse(a, b):
    # sub(a, b) + b == a
    result = add(sub(a, b), b)
    assert result == pytest.approx(a) if isinstance(a, float) else result == a


# =============================================================================
# Properties: associativity of add
# =============================================================================

@pytest.mark.parametrize("a, b, c", [
    (1, 2, 3),
    (1.5, 2.5, 3.5),
    (-1, 0, 1),
    (Decimal("1.1"), Decimal("2.2"), Decimal("3.3")),
    (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)),
])
def test_add_associativity(a, b, c):
    assert add(add(a, b), c) == add(a, add(b, c))


# =============================================================================
# Edge: bool is subclass of int in Python
# =============================================================================

def test_add_bool():
    assert add(True, False) == 1
    assert add(True, True) == 2
    assert add(False, False) == 0


def test_sub_bool():
    assert sub(True, False) == 1
    assert sub(True, True) == 0
    assert sub(False, True) == -1