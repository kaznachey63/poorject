"""Tests for calculator module."""

import pytest
from calculator import add, subtract, multiply, divide


class TestAdd:
    """Tests for add function."""

    def test_add_integers(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(-5, -3) == -8

    def test_add_floats(self):
        assert add(2.5, 3.1) == pytest.approx(5.6)
        assert add(-1.5, 1.5) == pytest.approx(0.0)
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_add_zero(self):
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0


class TestSubtract:
    """Tests for subtract function."""

    def test_subtract_integers(self):
        assert subtract(5, 3) == 2
        assert subtract(-1, -1) == 0
        assert subtract(-5, 3) == -8

    def test_subtract_floats(self):
        assert subtract(5.5, 2.2) == pytest.approx(3.3)
        assert subtract(-1.5, 1.5) == pytest.approx(-3.0)
        assert subtract(0.3, 0.1) == pytest.approx(0.2)

    def test_subtract_zero(self):
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert subtract(0, 0) == 0


class TestMultiply:
    """Tests for multiply function."""

    def test_multiply_integers(self):
        assert multiply(4, 3) == 12
        assert multiply(-2, 3) == -6
        assert multiply(-4, -5) == 20

    def test_multiply_floats(self):
        assert multiply(2.5, 4.0) == pytest.approx(10.0)
        assert multiply(-1.5, 2.0) == pytest.approx(-3.0)
        assert multiply(0.1, 0.2) == pytest.approx(0.02)

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0
        assert multiply(0, 5) == 0
        assert multiply(0, 0) == 0

    def test_multiply_by_one(self):
        assert multiply(5, 1) == 5
        assert multiply(1, 5) == 5
        assert multiply(-3, 1) == -3


class TestDivide:
    """Tests for divide function."""

    def test_divide_integers(self):
        assert divide(10, 2) == 5
        assert divide(-6, 2) == -3
        assert divide(-10, -2) == 5

    def test_divide_floats(self):
        assert divide(7.5, 2.5) == pytest.approx(3.0)
        assert divide(-3.0, 2.0) == pytest.approx(-1.5)
        assert divide(1.0, 3.0) == pytest.approx(1.0 / 3.0)

    def test_divide_zero_dividend(self):
        assert divide(0, 5) == 0
        assert divide(0, -3) == 0
        assert divide(0, 2.5) == pytest.approx(0.0)

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed"):
            divide(1, 0)

        with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed"):
            divide(-5, 0)

        with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed"):
            divide(0, 0)

        with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed"):
            divide(1.5, 0.0)


class TestEdgeCases:
    """Edge cases and precision tests."""

    def test_large_numbers(self):
        assert add(1e10, 1e10) == 2e10
        assert multiply(1e5, 1e5) == 1e10
        assert divide(1e10, 1e5) == 1e5

    def test_small_numbers(self):
        assert add(1e-10, 1e-10) == pytest.approx(2e-10)
        assert multiply(1e-5, 1e-5) == pytest.approx(1e-10)

    def test_precision(self):
        # Classic floating point precision issues
        assert add(0.1, 0.2) == pytest.approx(0.3, rel=1e-9)
        assert multiply(0.1, 0.2) == pytest.approx(0.02, rel=1e-9)
        assert divide(0.3, 0.1) == pytest.approx(3.0, rel=1e-9)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])