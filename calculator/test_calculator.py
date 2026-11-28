"""Tests for calculator module.

Covers all four operations with int and float, edge cases, and division by zero.
"""

import pytest
from calculator import add, subtract, multiply, divide


class TestAdd:
    """Tests for add function."""

    @pytest.mark.parametrize("a, b, expected", [
        # Integers
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (-5, -3, -8),
        (100, 200, 300),
        # Floats
        (1.5, 2.5, 4.0),
        (0.1, 0.2, 0.3),
        (-1.5, 1.5, 0.0),
        (3.14, 2.86, 6.0),
        # Mixed int/float
        (1, 2.5, 3.5),
        (2.5, 1, 3.5),
        # Large numbers
        (1e10, 2e10, 3e10),
        # Very small numbers
        (1e-10, 2e-10, 3e-10),
    ])
    def test_add(self, a, b, expected):
        result = add(a, b)
        if isinstance(expected, float):
            assert result == pytest.approx(expected)
        else:
            assert result == expected


class TestSubtract:
    """Tests for subtract function."""

    @pytest.mark.parametrize("a, b, expected", [
        # Integers
        (5, 3, 2),
        (0, 0, 0),
        (-5, -3, -2),
        (3, 5, -2),
        (100, 50, 50),
        # Floats
        (5.5, 2.5, 3.0),
        (0.3, 0.1, 0.2),
        (-2.5, -1.5, -1.0),
        (3.14, 1.14, 2.0),
        # Mixed int/float
        (5, 2.5, 2.5),
        (5.5, 2, 3.5),
        # Large numbers
        (3e10, 1e10, 2e10),
        # Very small numbers
        (3e-10, 1e-10, 2e-10),
    ])
    def test_subtract(self, a, b, expected):
        result = subtract(a, b)
        if isinstance(expected, float):
            assert result == pytest.approx(expected)
        else:
            assert result == expected


class TestMultiply:
    """Tests for multiply function."""

    @pytest.mark.parametrize("a, b, expected", [
        # Integers
        (3, 4, 12),
        (0, 5, 0),
        (-3, 4, -12),
        (-3, -4, 12),
        (1, 100, 100),
        # Floats
        (2.5, 4.0, 10.0),
        (0.5, 0.5, 0.25),
        (-1.5, 2.0, -3.0),
        (-1.5, -2.0, 3.0),
        # Mixed int/float
        (3, 2.5, 7.5),
        (2.5, 4, 10.0),
        # Large numbers
        (1e5, 2e5, 2e10),
        # Very small numbers
        (1e-5, 2e-5, 2e-10),
        # Multiply by zero (float zero)
        (5.0, 0.0, 0.0),
        (0.0, 5.0, 0.0),
    ])
    def test_multiply(self, a, b, expected):
        result = multiply(a, b)
        if isinstance(expected, float):
            assert result == pytest.approx(expected)
        else:
            assert result == expected


class TestDivide:
    """Tests for divide function."""

    @pytest.mark.parametrize("a, b, expected", [
        # Integers
        (8, 2, 4),
        (7, 2, 3.5),
        (-8, 2, -4),
        (8, -2, -4),
        (-8, -2, 4),
        (0, 5, 0),
        # Floats
        (10.0, 2.0, 5.0),
        (7.5, 2.5, 3.0),
        (-10.0, 2.0, -5.0),
        (0.3, 0.1, 3.0),
        # Mixed int/float
        (10, 2.5, 4.0),
        (10.0, 2, 5.0),
        # Large numbers
        (1e10, 2e5, 5e4),
        # Very small numbers
        (1e-5, 2e-5, 0.5),
        # Division resulting in float
        (1, 2, 0.5),
        (5, 2, 2.5),
    ])
    def test_divide(self, a, b, expected):
        result = divide(a, b)
        assert result == pytest.approx(expected)

    def test_divide_by_zero_int(self):
        """Dividing integer by zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError):
            divide(1, 0)

    def test_divide_by_zero_float(self):
        """Dividing by float zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError):
            divide(1.0, 0.0)

    def test_divide_by_zero_negative_zero(self):
        """Dividing by -0.0 raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError):
            divide(1, -0.0)

    def test_zero_divided_by_zero(self):
        """0 / 0 raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError):
            divide(0, 0)

    def test_zero_divided_by_float_zero(self):
        """0.0 / 0.0 raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError):
            divide(0.0, 0.0)


class TestEdgeCases:
    """Edge cases and type behavior tests."""

    def test_add_returns_float_when_any_float(self):
        """Adding int and float returns float."""
        result = add(1, 2.0)
        assert isinstance(result, float)
        assert result == 3.0

    def test_subtract_returns_float_when_any_float(self):
        """Subtracting with float returns float."""
        result = subtract(5, 2.0)
        assert isinstance(result, float)
        assert result == 3.0

    def test_multiply_returns_float_when_any_float(self):
        """Multiplying with float returns float."""
        result = multiply(3, 2.0)
        assert isinstance(result, float)
        assert result == 6.0

    def test_divide_always_returns_float(self):
        """Division always returns float in Python 3."""
        result = divide(8, 2)
        assert isinstance(result, float)
        assert result == 4.0

    def test_very_large_numbers(self):
        """Operations with very large numbers."""
        large = 1e308
        assert add(large, 0) == large
        assert multiply(large, 1) == large
        assert divide(large, 1) == large

    def test_very_small_numbers(self):
        """Operations with very small numbers (subnormal)."""
        small = 1e-320
        assert add(small, 0) == small
        assert multiply(small, 1) == small
        assert divide(small, 1) == small


class TestCommutativity:
    """Test commutative properties where applicable."""

    @pytest.mark.parametrize("a, b", [
        (2, 3),
        (2.5, 3.5),
        (-2, 5),
        (-2.5, 5.5),
    ])
    def test_add_commutative(self, a, b):
        assert add(a, b) == add(b, a)

    @pytest.mark.parametrize("a, b", [
        (2, 3),
        (2.5, 3.5),
        (-2, 5),
        (-2.5, 5.5),
    ])
    def test_multiply_commutative(self, a, b):
        assert multiply(a, b) == multiply(b, a)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])