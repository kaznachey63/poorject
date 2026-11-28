import pytest
from calculator import add, subtract, multiply, divide


class TestAdd:
    """Тесты для функции add."""

    def test_add_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        assert add(-5, -3) == -8

    def test_add_positive_and_negative(self):
        assert add(10, -4) == 6

    def test_add_zero(self):
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0

    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0
        assert add(0.1, 0.2) == pytest.approx(0.3)


class TestSubtract:
    """Тесты для функции subtract."""

    def test_subtract_positive_numbers(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_numbers(self):
        assert subtract(-5, -3) == -2

    def test_subtract_positive_and_negative(self):
        assert subtract(5, -3) == 8

    def test_subtract_zero(self):
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert subtract(0, 0) == 0

    def test_subtract_floats(self):
        assert subtract(5.5, 2.2) == pytest.approx(3.3)


class TestMultiply:
    """Тесты для функции multiply."""

    def test_multiply_positive_numbers(self):
        assert multiply(4, 5) == 20

    def test_multiply_negative_numbers(self):
        assert multiply(-3, -4) == 12

    def test_multiply_positive_and_negative(self):
        assert multiply(6, -2) == -12

    def test_multiply_by_zero(self):
        assert multiply(100, 0) == 0
        assert multiply(0, 100) == 0
        assert multiply(0, 0) == 0

    def test_multiply_floats(self):
        assert multiply(2.5, 4) == 10.0
        assert multiply(0.5, 0.5) == pytest.approx(0.25)


class TestDivide:
    """Тесты для функции divide."""

    def test_divide_positive_numbers(self):
        assert divide(20, 4) == 5

    def test_divide_negative_numbers(self):
        assert divide(-15, -3) == 5

    def test_divide_positive_and_negative(self):
        assert divide(10, -2) == -5

    def test_divide_result_is_float(self):
        assert divide(7, 2) == 3.5
        assert divide(10, 4) == 2.5

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)
        with pytest.raises(ZeroDivisionError):
            divide(-5, 0)
        with pytest.raises(ZeroDivisionError):
            divide(0, 0)

    def test_divide_floats(self):
        assert divide(7.5, 2.5) == 3.0
        assert divide(1, 3) == pytest.approx(0.333333, rel=1e-5)