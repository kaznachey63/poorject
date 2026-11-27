import pytest
from calculator.calculator import add, subtract, multiply, divide


def test_add_integers():
    assert add(2, 3) == 5


def test_add_floats():
    assert add(2.5, 3.5) == 6.0


def test_subtract_integers():
    assert subtract(5, 3) == 2


def test_subtract_floats():
    assert subtract(5.5, 2.1) == 3.4


def test_multiply_integers():
    assert multiply(2, 3) == 6


def test_multiply_floats():
    assert multiply(2.5, 4.0) == 10.0


def test_divide_integers():
    assert divide(6, 3) == 2


def test_divide_floats():
    assert divide(5.0, 2.0) == 2.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)