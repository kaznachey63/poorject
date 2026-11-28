import pytest
from calculator import Calculator


class TestCalculator:
    """Тесты для класса Calculator."""

    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора."""
        return Calculator()

    # Тесты сложения
    def test_add_positive_numbers(self, calc):
        """Тест сложения двух положительных чисел."""
        assert calc.add(2, 3) == 5

    def test_add_negative_numbers(self, calc):
        """Тест сложения двух отрицательных чисел."""
        assert calc.add(-2, -3) == -5

    def test_add_positive_and_negative(self, calc):
        """Тест сложения положительного и отрицательного числа."""
        assert calc.add(5, -3) == 2

    def test_add_zero(self, calc):
        """Тест сложения с нулём."""
        assert calc.add(0, 5) == 5
        assert calc.add(5, 0) == 5
        assert calc.add(0, 0) == 0

    def test_add_floats(self, calc):
        """Тест сложения чисел с плавающей точкой."""
        assert calc.add(1.5, 2.5) == 4.0
        assert abs(calc.add(0.1, 0.2) - 0.3) < 1e-10

    # Тесты вычитания
    def test_subtract_positive_numbers(self, calc):
        """Тест вычитания положительных чисел."""
        assert calc.subtract(5, 3) == 2

    def test_subtract_negative_numbers(self, calc):
        """Тест вычитания отрицательных чисел."""
        assert calc.subtract(-5, -3) == -2

    def test_subtract_zero(self, calc):
        """Тест вычитания нуля."""
        assert calc.subtract(5, 0) == 5
        assert calc.subtract(0, 5) == -5

    def test_subtract_floats(self, calc):
        """Тест вычитания чисел с плавающей точкой."""
        assert calc.subtract(5.5, 2.2) == 3.3

    # Тесты умножения
    def test_multiply_positive_numbers(self, calc):
        """Тест умножения положительных чисел."""
        assert calc.multiply(3, 4) == 12

    def test_multiply_negative_numbers(self, calc):
        """Тест умножения отрицательных чисел."""
        assert calc.multiply(-3, -4) == 12

    def test_multiply_positive_and_negative(self, calc):
        """Тест умножения положительного и отрицательного числа."""
        assert calc.multiply(3, -4) == -12

    def test_multiply_by_zero(self, calc):
        """Тест умножения на ноль."""
        assert calc.multiply(5, 0) == 0
        assert calc.multiply(0, 5) == 0
        assert calc.multiply(0, 0) == 0

    def test_multiply_by_one(self, calc):
        """Тест умножения на единицу."""
        assert calc.multiply(5, 1) == 5
        assert calc.multiply(1, 5) == 5

    def test_multiply_floats(self, calc):
        """Тест умножения чисел с плавающей точкой."""
        assert calc.multiply(1.5, 2.0) == 3.0

    # Тесты деления
    def test_divide_positive_numbers(self, calc):
        """Тест деления положительных чисел."""
        assert calc.divide(10, 2) == 5

    def test_divide_negative_numbers(self, calc):
        """Тест деления отрицательных чисел."""
        assert calc.divide(-10, -2) == 5

    def test_divide_positive_and_negative(self, calc):
        """Тест деления положительного на отрицательное."""
        assert calc.divide(10, -2) == -5

    def test_divide_floats(self, calc):
        """Тест деления чисел с плавающей точкой."""
        assert calc.divide(7.5, 2.5) == 3.0

    def test_divide_by_zero_raises_error(self, calc):
        """Тест деления на ноль выбрасывает исключение."""
        with pytest.raises(ZeroDivisionError):
            calc.divide(5, 0)

    def test_divide_zero_by_number(self, calc):
        """Тест деления нуля на число."""
        assert calc.divide(0, 5) == 0

    # Параметризованные тесты
    @pytest.mark.parametrize("a, b, expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
        (1.5, 2.5, 4.0),
    ])
    def test_add_parametrized(self, calc, a, b, expected):
        """Параметризованный тест сложения."""
        assert calc.add(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (10, 5, 5),
        (0, 0, 0),
        (-5, -3, -2),
        (5, 10, -5),
        (7.5, 2.5, 5.0),
    ])
    def test_subtract_parametrized(self, calc, a, b, expected):
        """Параметризованный тест вычитания."""
        assert calc.subtract(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (3, 4, 12),
        (0, 5, 0),
        (-3, 4, -12),
        (-3, -4, 12),
        (2.5, 4, 10.0),
    ])
    def test_multiply_parametrized(self, calc, a, b, expected):
        """Параметризованный тест умножения."""
        assert calc.multiply(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5),
        (-10, 2, -5),
        (10, -2, -5),
        (-10, -2, 5),
        (7.5, 2.5, 3.0),
    ])
    def test_divide_parametrized(self, calc, a, b, expected):
        """Параметризованный тест деления."""
        assert calc.divide(a, b) == expected

    # Тесты граничных значений
    def test_large_numbers(self, calc):
        """Тест работы с большими числами."""
        assert calc.add(10**10, 10**10) == 2 * 10**10
        assert calc.multiply(10**5, 10**5) == 10**10

    def test_small_numbers(self, calc):
        """Тест работы с очень маленькими числами."""
        assert abs(calc.add(1e-10, 1e-10) - 2e-10) < 1e-15

    # Тесты типов (если калькулятор должен работать с разными типами)
    def test_add_integers_returns_int(self, calc):
        """Тест что сложение целых возвращает целое."""
        result = calc.add(2, 3)
        assert isinstance(result, int)
        assert result == 5

    def test_divide_integers_returns_float(self, calc):
        """Тест что деление целых возвращает float."""
        result = calc.divide(10, 4)
        assert isinstance(result, float)
        assert result == 2.5


class TestCalculatorEdgeCases:
    """Дополнительные тесты граничных случаев."""

    @pytest.fixture
    def calc(self):
        return Calculator()

    def test_chained_operations(self, calc):
        """Тест цепочки операций."""
        # (5 + 3) * 2 - 4 / 2 = 14
        result = calc.subtract(calc.multiply(calc.add(5, 3), 2), calc.divide(4, 2))
        assert result == 14

    def test_precision(self, calc):
        """Тест точности вычислений."""
        # Известная проблема с плавающей точкой
        result = calc.add(0.1, 0.2)
        assert abs(result - 0.3) < 1e-10


# Запуск тестов:
# pytest calculator/test_calculator.py -v
# pytest calculator/test_calculator.py --cov=calculator --cov-report=term-missing