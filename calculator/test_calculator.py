def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


import pytest


def test_add_integers():
    assert add(2, 3) == 5


def test_add_floats():
    assert add(2.5, 3.5) == 6.0


def test_add_mixed():
    assert add(2, 3.5) == 5.5


def test_subtract_integers():
    assert subtract(5, 3) == 2


def test_subtract_floats():
    assert subtract(5.5, 2.5) == 3.0


def test_subtract_mixed():
    assert subtract(5, 2.5) == 2.5


def test_multiply_integers():
    assert multiply(2, 3) == 6


def test_multiply_floats():
    assert multiply(2.5, 2.0) == 5.0


def test_multiply_mixed():
    assert multiply(2, 3.5) == 7.0


def test_divide_integers():
    assert divide(6, 2) == 3.0


def test_divide_float():
    assert divide(5, 2) == 2.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)