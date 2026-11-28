"""Pytest-тесты для модуля calculator.

Запуск:
    pytest calculator/test_calculator.py -v
    pytest --cov=calculator calculator/

Допущение: модуль calculator/calculator.py экспортирует функции
add, subtract, multiply, divide, power, sqrt, modulo, percentage,
average, factorial. Если реальный API отличается — правьте только
блок импорта и соответствующие тест-классы.
"""

import math

import pytest

try:  # импорт как пакета (pytest из корня проекта)
    from calculator import calculator as calc
except ImportError:  # запуск из каталога calculator/
    import calculator as calc


# --------------------------------------------------------------------------- #
# Фикстуры
# --------------------------------------------------------------------------- #
@pytest.fixture
def numbers():
    """Базовый набор операндов для параметризованных тестов."""
    return [(2, 3), (0, 0), (-5, 5), (2.5, 0.5), (10**6, 1)]


# --------------------------------------------------------------------------- #
# add
# --------------------------------------------------------------------------- #
class TestAdd:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (2, 3, 5),
            (-1, 1, 0),
            (-5, -7, -12),
            (0, 0, 0),
            (2.5, 0.5, 3.0),
            (10**9, 10**9, 2 * 10**9),
        ],
    )
    def test_add(self, a, b, expected):
        assert calc.add(a, b) == pytest.approx(expected)

    def test_add_is_commutative(self, numbers):
        for a, b in numbers:
            assert calc.add(a, b) == pytest.approx(calc.add(b, a))

    def test_add_identity(self):
        assert calc.add(42, 0) == 42

    def test_add_returns_number(self):
        assert isinstance(calc.add(1, 2), (int, float))


# --------------------------------------------------------------------------- #
# subtract
# --------------------------------------------------------------------------- #
class TestSubtract:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (5, 3, 2),
            (3, 5, -2),
            (0, 0, 0),
            (-5, -5, 0),
            (2.5, 0.5, 2.0),
        ],
    )
    def test_subtract(self, a, b, expected):
        assert calc.subtract(a, b) == pytest.approx(expected)

    def test_subtract_self_is_zero(self, numbers):
        for a, _ in numbers:
            assert calc.subtract(a, a) == pytest.approx(0)

    def test_subtract_is_inverse_of_add(self, numbers):
        for a, b in numbers:
            assert calc.subtract(calc.add(a, b), b) == pytest.approx(a)


# --------------------------------------------------------------------------- #
# multiply
# --------------------------------------------------------------------------- #
class TestMultiply:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (2, 3, 6),
            (-2, 3, -6),
            (-2, -3, 6),
            (0, 12345, 0),
            (1, 7, 7),
            (0.5, 4, 2.0),
        ],
    )
    def test_multiply(self, a, b, expected):
        assert calc.multiply(a, b) == pytest.approx(expected)

    def test_multiply_by_zero(self, numbers):
        for a, _ in numbers:
            assert calc.multiply(a, 0) == 0

    def test_multiply_is_commutative(self, numbers):
        for a, b in numbers:
            assert calc.multiply(a, b) == pytest.approx(calc.multiply(b, a))

    def test_multiply_sign_rules(self):
        assert calc.multiply(-1, -1) == 1
        assert calc.multiply(-1, 1) == -1


# --------------------------------------------------------------------------- #
# divide
# --------------------------------------------------------------------------- #
class TestDivide:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (6, 3, 2),
            (7, 2, 3.5),
            (-6, 3, -2),
            (-6, -3, 2),
            (0, 5, 0),
            (1, 3, 1 / 3),
        ],
    )
    def test_divide(self, a, b, expected):
        assert calc.divide(a, b) == pytest.approx(expected)

    def test_divide_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError):
            calc.divide(5, 0)

    def test_divide_by_zero_float_raises(self):
        with pytest.raises(ZeroDivisionError):
            calc.divide(5.0, 0.0)

    def test_divide_is_inverse_of_multiply(self, numbers):
        for a, b in numbers:
            if b != 0:
                assert calc.divide(calc.multiply(a, b), b) == pytest.approx(a)


# --------------------------------------------------------------------------- #
# power
# --------------------------------------------------------------------------- #
class TestPower:
    @pytest.mark.parametrize(
        "base, exp, expected",
        [
            (2, 3, 8),
            (2, 0, 1),
            (0, 5, 0),
            (2, -1, 0.5),
            (9, 0.5, 3),
            (-2, 3, -8),
            (5, 1, 5),
        ],
    )
    def test_power(self, base, exp, expected):
        assert calc.power(base, exp) == pytest.approx(expected)

    def test_power_matches_builtin(self):
        for base in (-3, 0, 2, 7):
            for exp in (0, 1, 2, 5):
                assert calc.power(base, exp) == pytest.approx(base**exp)

    def test_power_negative_base_fractional_exponent(self):
        with pytest.raises((ValueError, TypeError, ZeroDivisionError)):
            calc.power(-4, 0.5)


# --------------------------------------------------------------------------- #
# sqrt
# --------------------------------------------------------------------------- #
class TestSqrt:
    @pytest.mark.parametrize(
        "value, expected",
        [(0, 0), (1, 1), (4, 2), (9, 3), (2, math.sqrt(2)), (1e6, 1000)],
    )
    def test_sqrt(self, value, expected):
        assert calc.sqrt(value) == pytest.approx(expected)

    def test_sqrt_negative_raises(self):
        with pytest.raises(ValueError):
            calc.sqrt(-1)

    def test_sqrt_squared_is_identity(self, numbers):
        for a, _ in numbers:
            if a >= 0:
                assert calc.sqrt(a * a) == pytest.approx(abs(a))

    def test_sqrt_matches_math(self):
        for value in (0.25, 2, 10, 12345.678):
            assert calc.sqrt(value) == pytest.approx(math.sqrt(value))


# --------------------------------------------------------------------------- #
# modulo
# --------------------------------------------------------------------------- #
class TestModulo:
    @pytest.mark.parametrize(
        "a, b, expected",
        [(7, 3, 1), (6, 3, 0), (-7, 3, 2), (7, -3, -2), (10, 5, 0)],
    )
    def test_modulo(self, a, b, expected):
        assert calc.modulo(a, b) == pytest.approx(expected)

    def test_modulo_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError):
            calc.modulo(5, 0)

    def test_modulo_matches_builtin(self):
        for a in range(-5, 6):
            for b in (1, 2, 3, 4):
                assert calc.modulo(a, b) == a % b


# --------------------------------------------------------------------------- #
# percentage
# --------------------------------------------------------------------------- #
class TestPercentage:
    @pytest.mark.parametrize(
        "value, total, expected",
        [(50, 100, 50.0), (25, 200, 12.5), (0, 100, 0.0), (100, 100, 100.0)],
    )
    def test_percentage(self, value, total, expected):
        assert calc.percentage(value, total) == pytest.approx(expected)

    def test_percentage_zero_total_raises(self):
        with pytest.raises(ZeroDivisionError):
            calc.percentage(10, 0)


# --------------------------------------------------------------------------- #
# average
# --------------------------------------------------------------------------- #
class TestAverage:
    @pytest.mark.parametrize(
        "values, expected",
        [
            ([1, 2, 3], 2.0),
            ([5], 5.0),
            ([-2, 2], 0.0),
            ([1.5, 2.5], 2.0),
        ],
    )
    def test_average(self, values, expected):
        assert calc.average(values) == pytest.approx(expected)

    def test_average_empty_raises(self):
        with pytest.raises((ValueError, ZeroDivisionError, IndexError)):
            calc.average([])


# --------------------------------------------------------------------------- #
# factorial
# --------------------------------------------------------------------------- #
class TestFactorial:
    @pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
    def test_factorial(self, n, expected):
        assert calc.factorial(n) == expected

    def test_factorial_negative_raises(self):
        with pytest.raises(ValueError):
            calc.factorial(-1)

    def test_factorial_matches_math(self):
        for n in range(0, 8):
            assert calc.factorial(n) == math.factorial(n)


# --------------------------------------------------------------------------- #
# Интеграционные проверки
# --------------------------------------------------------------------------- #
def test_expression_workflow():
    """(2 + 3) * 4 / 2 - 1 == 9"""
    result = calc.subtract(calc.divide(calc.multiply(calc.add(2, 3), 4), 2), 1)
    assert result == pytest.approx(9)


def test_type_hints_are_numeric():
    assert calc.add(1, 2) + calc.subtract(5, 3) == pytest.approx(5)