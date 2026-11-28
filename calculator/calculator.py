"""Калькулятор: базовая арифметика, проценты, статистика, факториал и т.д.

Модуль не зависит от сторонних библиотек и полностью покрывает типовые
операции, которые ожидаются от учебного/практического калькулятора.

Все ошибки ввода и математически неопределённые операции поднимаются как
:class:`CalculatorError`, который совместим и с ``ValueError``, и с
``ZeroDivisionError`` — это позволяет ловить его любым из привычных способов.
"""

from __future__ import annotations

import argparse
import ast
import math
import operator
import sys
from numbers import Real
from typing import Any, Callable, Iterable, List, Optional, Sequence, Union

__all__ = [
    "CalculatorError",
    "Calculator",
    "PI",
    "E",
    "TAU",
    # базовая арифметика
    "add",
    "subtract",
    "multiply",
    "divide",
    "modulo",
    "floor_divide",
    "negate",
    "reciprocal",
    "power",
    "exponent",
    "sqrt",
    "cbrt",
    "nth_root",
    "absolute",
    "sign",
    "clamp",
    "round_number",
    # проценты
    "percentage",
    "percentage_of",
    "percent_of",
    "percentage_change",
    "percent_change",
    "add_percentage",
    "subtract_percentage",
    "discount",
    # статистика
    "average",
    "mean",
    "avg",
    "median",
    "mode",
    "data_range",
    "variance",
    "pvariance",
    "stdev",
    "pstdev",
    "sum_values",
    "minimum",
    "maximum",
    "count_values",
    "geometric_mean",
    "harmonic_mean",
    "weighted_average",
    # факториал и числа
    "factorial",
    "double_factorial",
    "permutations",
    "combinations",
    "gcd",
    "lcm",
    "is_prime",
    "divisors",
    "fibonacci",
    "is_even",
    "is_odd",
    # тригонометрия и логарифмы
    "sin",
    "cos",
    "tan",
    "asin",
    "acos",
    "atan",
    "atan2",
    "sinh",
    "cosh",
    "tanh",
    "radians",
    "degrees",
    "log",
    "ln",
    "log2",
    "log10",
    "exp",
    # геометрия
    "circle_area",
    "circle_circumference",
    "rectangle_area",
    "triangle_area",
    "sphere_volume",
    "cylinder_volume",
    "hypotenuse",
    "distance",
    # прочее
    "evaluate",
    "main",
]

PI: float = math.pi
E: float = math.e
TAU: float = math.tau

Number = Union[int, float]


class CalculatorError(ValueError, ZeroDivisionError):
    """Ошибка калькулятора: неверный ввод или неопределённая операция.

    Наследуется одновременно от ``ValueError`` и ``ZeroDivisionError``,
    поэтому ``except ValueError`` и ``except ZeroDivisionError`` обе ловят её.
    """


# ---------------------------------------------------------------------------
# Вспомогательные функции
# ---------------------------------------------------------------------------
def _number(value: Any, name: str = "value") -> Number:
    """Проверить, что ``value`` — конечное вещественное число."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = value
    try:
        finite = math.isfinite(float(result))
    except (OverflowError, ValueError):
        finite = False
    if not finite:
        raise ValueError(f"{name} must be a finite number, got {result!r}")
    return result


def _as_int(value: Any, name: str = "value") -> int:
    """Привести число к ``int``, требуя целочисленности."""
    number = _number(value, name)
    if isinstance(number, int):
        return int(number)
    if float(number).is_integer():
        return int(number)
    raise TypeError(f"{name} must be an integer, got {value!r}")


def _sequence(values: Any, name: str = "values") -> List[Number]:
    """Проверить и нормализовать последовательность чисел."""
    if isinstance(values, (str, bytes)) or values is None:
        raise TypeError(f"{name} must be an iterable of numbers, got {type(values).__name__}")
    try:
        items = list(values)
    except TypeError as exc:  # не итерируемый объект
        raise TypeError(f"{name} must be an iterable of numbers") from exc
    return [_number(item, f"{name}[{index}]") for index, item in enumerate(items)]


def _non_empty(values: Any, name: str = "values") -> List[Number]:
    """Вернуть непустой список чисел или поднять ошибку."""
    items = _sequence(values, name)
    if not items:
        raise ValueError(
            f"{name} is empty: an empty sequence is undefined, at least one value is required"
        )
    return items


# ---------------------------------------------------------------------------
# Базовая арифметика
# ---------------------------------------------------------------------------
def add(a: Number, b: Number) -> Number:
    """Сложение ``a + b``."""
    return _number(a, "a") + _number(b, "b")


def subtract(a: Number, b: Number) -> Number:
    """Вычитание ``a - b``."""
    return _number(a, "a") - _number(b, "b")


def multiply(a: Number, b: Number) -> Number:
    """Умножение ``a * b``."""
    return _number(a, "a") * _number(b, "b")


def divide(a: Number, b: Number) -> float:
    """Деление ``a / b``. Деление на ноль не определено."""
    a = _number(a, "a")
    b = _number(b, "b")
    if b == 0:
        raise CalculatorError(
            "division by zero is undefined: divisor (b) must not be zero"
        )
    return float(a) / float(b)


def modulo(a: Number, b: Number) -> Number:
    """Остаток от деления ``a % b``."""
    a = _number(a, "a")
    b = _number(b, "b")
    if b == 0:
        raise CalculatorError("modulo by zero is undefined: divisor (b) must not be zero")
    return a % b


def floor_divide(a: Number, b: Number) -> Number:
    """Целочисленное деление ``a // b``."""
    a = _number(a, "a")
    b = _number(b, "b")
    if b == 0:
        raise CalculatorError(
            "floor division by zero is undefined: divisor (b) must not be zero"
        )
    return a // b


def negate(a: Number) -> Number:
    """Смена знака: ``-a``."""
    return -_number(a, "a")


def reciprocal(a: Number) -> float:
    """Обратное число ``1 / a``."""
    a = _number(a, "a")
    if a == 0:
        raise CalculatorError("reciprocal of zero is undefined: division by zero")
    return 1.0 / float(a)


def power(base: Number, exponent: Number) -> Number:
    """Возведение в степень ``base ** exponent``."""
    base = _number(base, "base")
    exponent = _number(exponent, "exponent")
    if base == 0 and exponent < 0:
        raise CalculatorError("zero cannot be raised to a negative power: division by zero")
    try:
        result = base ** exponent
    except (OverflowError, ZeroDivisionError) as exc:
        raise CalculatorError(f"power is undefined for {base!r} ** {exponent!r}") from exc
    if isinstance(result, complex):
        raise CalculatorError(
            f"power is undefined in real numbers for {base!r} ** {exponent!r}"
        )
    return result


#: Псевдонимы для возведения в степень.
exponent = power
pow = power  # noqa: A001 — осознанное перекрытие имени


def sqrt(value: Number) -> float:
    """Квадратный корень. Для отрицательных чисел не определён."""
    value = _number(value, "value")
    if value < 0:
        raise CalculatorError(
            f"square root of a negative number is undefined: value must be >= 0, got {value!r}"
        )
    return math.sqrt(float(value))


def cbrt(value: Number) -> float:
    """Кубический корень (определён и для отрицательных чисел)."""
    value = _number(value, "value")
    return math.copysign(abs(float(value)) ** (1.0 / 3.0), value)


def nth_root(value: Number, degree: Number = 2) -> float:
    """Корень степени ``degree``."""
    value = _number(value, "value")
    degree = _number(degree, "degree")
    if degree == 0:
        raise CalculatorError("degree of the root must not be zero")
    if value < 0 and float(degree).is_integer() and int(degree) % 2 == 0:
        raise CalculatorError(
            "even root of a negative number is undefined in real numbers"
        )
    return math.copysign(abs(float(value)) ** (1.0 / float(degree)), value)


def absolute(value: Number) -> Number:
    """Модуль числа ``|value|``."""
    return abs(_number(value, "value"))


def sign(value: Number) -> int:
    """Знак числа: ``-1``, ``0`` или ``1``."""
    value = _number(value, "value")
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


def clamp(value: Number, low: Number, high: Number) -> Number:
    """Ограничить ``value`` диапазоном ``[low, high]``."""
    value = _number(value, "value")
    low = _number(low, "low")
    high = _number(high, "high")
    if low > high:
        raise ValueError(f"low must not be greater than high: {low!r} > {high!r}")
    return max(low, min(high, value))


def round_number(value: Number, digits: int = 0) -> Number:
    """Округление до ``digits`` знаков после запятой."""
    value = _number(value, "value")
    digits = _as_int(digits, "digits")
    return round(value, digits)


# ---------------------------------------------------------------------------
# Проценты
# ---------------------------------------------------------------------------
def percentage(part: Number, total: Number) -> float:
    """Какой процент составляет ``part`` от ``total``.

    ``percentage(25, 200) == 12.5``. Нулевой ``total`` не допускается.
    """
    part = _number(part, "part")
    total = _number(total, "total")
    if total == 0:
        raise CalculatorError(
            "percentage is undefined: total must not be zero (division by zero)"
        )
    return float(part) / float(total) * 100.0


percentage_of = percentage
percent_of = percentage


def percentage_change(old: Number, new: Number) -> float:
    """Изменение в процентах от ``old`` к ``new``."""
    old = _number(old, "old")
    new = _number(new, "new")
    if old == 0:
        raise CalculatorError(
            "percentage change is undefined: old value must not be zero (division by zero)"
        )
    return (float(new) - float(old)) / abs(float(old)) * 100.0


percent_change = percentage_change


def add_percentage(value: Number, percent: Number) -> float:
    """Увеличить ``value`` на ``percent`` процентов."""
    value = _number(value, "value")
    percent = _number(percent, "percent")
    return float(value) * (1.0 + float(percent) / 100.0)


def subtract_percentage(value: Number, percent: Number) -> float:
    """Уменьшить ``value`` на ``percent`` процентов."""
    value = _number(value, "value")
    percent = _number(percent, "percent")
    return float(value) * (1.0 - float(percent) / 100.0)


def discount(price: Number, percent: Number) -> float:
    """Цена со скидкой ``percent`` процентов."""
    return subtract_percentage(price, percent)


# ---------------------------------------------------------------------------
# Статистика
# ---------------------------------------------------------------------------
def average(values: Iterable[Number]) -> float:
    """Среднее арифметическое. Пустая последовательность не допускается."""
    items = _non_empty(values)
    return math.fsum(float(item) for item in items) / len(items)


mean = average
avg = average


def median(values: Iterable[Number]) -> float:
    """Медиана последовательности."""
    items = sorted(_non_empty(values))
    size = len(items)
    middle = size // 2
    if size % 2:
        return float(items[middle])
    return (float(items[middle - 1]) + float(items[middle])) / 2.0


def mode(values: Iterable[Number]) -> Number:
    """Наиболее часто встречающееся значение (первое при равенстве частот)."""
    items = _non_empty(values)
    counts: dict = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    best = max(counts.values())
    for item in items:  # сохраняем порядок первого появления
        if counts[item] == best:
            return item
    return items[0]  # недостижимо, но keeps类型 простой


def data_range(values: Iterable[Number]) -> Number:
    """Размах: разница между максимумом и минимумом."""
    items = _non_empty(values)
    return max(items) - min(items)


def pvariance(values: Iterable[Number]) -> float:
    """Дисперсия по генеральной совокупности."""
    items = _non_empty(values)
    avg = average(items)
    return math.fsum((float(item) - avg) ** 2 for item in items) / len(items)


def variance(values: Iterable[Number]) -> float:
    """Выборочная дисперсия (нужно минимум два значения)."""
    items = _non_empty(values)
    if len(items) < 2:
        raise ValueError(
            "sample variance is undefined: at least two values are required, got one"
        )
    avg = average(items)
    return math.fsum((float(item) - avg) ** 2 for item in items) / (len(items) - 1)


def pstdev(values: Iterable[Number]) -> float:
    """Стандартное отклонение по генеральной совокупности."""
    return math.sqrt(pvariance(values))


def stdev(values: Iterable[Number]) -> float:
    """Выборочное стандартное отклонение."""
    return math.sqrt(variance(values))


def sum_values(values: Iterable[Number]) -> Number:
    """Сумма значений (0 для пустой последовательности)."""
    items = _sequence(values)
    return math.fsum(float(item) for item in items) if items else 0


def minimum(values: Iterable[Number]) -> Number:
    """Минимум последовательности."""
    return min(_non_empty(values))


def maximum(values: Iterable[Number]) -> Number:
    """Максимум последовательности."""
    return max(_non_empty(values))


def count_values(values: Iterable[Number]) -> int:
    """Количество значений."""
    return len(_sequence(values))


def geometric_mean(values: Iterable[Number]) -> float:
    """Среднее геометрическое (все значения должны быть положительными)."""
    items = _non_empty(values)
    if any(item <= 0 for item in items):
        raise ValueError(
            "geometric mean is undefined: all values must be positive (greater than zero)"
        )
    return math.exp(math.fsum(math.log(float(item)) for item in items) / len(items))


def harmonic_mean(values: Iterable[Number]) -> float:
    """Среднее гармоническое (все значения должны быть ненулевыми)."""
    items = _non_empty(values)
    if any(item == 0 for item in items):
        raise CalculatorError(
            "harmonic mean is undefined: values must not be zero (division by zero)"
        )
    return len(items) / math.fsum(1.0 / float(item) for item in items)


def weighted_average(values: Iterable[Number], weights: Iterable[Number]) -> float:
    """Среднее взвешенное."""
    items = _non_empty(values, "values")
    w = _sequence(weights, "weights")
    if len(items) != len(w):
        raise ValueError(
            f"values and weights must have the same length: {len(items)} != {len(w)}"
        )
    total_weight = math.fsum(float(item) for item in w)
    if total_weight == 0:
        raise CalculatorError(
            "weighted average is undefined: sum of weights must not be zero"
        )
    return math.fsum(float(v) * float(k) for v, k in zip(items, w)) / total_weight


# ---------------------------------------------------------------------------
# Факториал, комбинаторика, целочисленные функции
# ---------------------------------------------------------------------------
def factorial(n: Number) -> int:
    """Факториал ``n!``. Отрицательные и нецелые значения не допускаются."""
    value = _as_int(n, "n")
    if value < 0:
        raise ValueError(
            f"factorial is undefined for negative numbers: n must be >= 0, got {value}"
        )
    return math.factorial(value)


def double_factorial(n: Number) -> int:
    """Двойной факториал ``n!!``."""
    value = _as_int(n, "n")
    if value < 0:
        raise ValueError(
            f"double factorial is undefined for negative numbers: n must be >= 0, got {value}"
        )
    result = 1
    for item in range(value, 0, -2):
        result *= item
    return result


def permutations(n: Number, k: Number) -> int:
    """Число размещений ``A(n, k) = n! / (n - k)!``."""
    n = _as_int(n, "n")
    k = _as_int(k, "k")
    if n < 0 or k < 0:
        raise ValueError(f"permutations require non-negative values, got n={n}, k={k}")
    if k > n:
        return 0
    return math.factorial(n) // math.factorial(n - k)


def combinations(n: Number, k: Number) -> int:
    """Число сочетаний ``C(n, k)``."""
    n = _as_int(n, "n")
    k = _as_int(k, "k")
    if n < 0 or k < 0:
        raise ValueError(f"combinations require non-negative values, got n={n}, k={k}")
    if k > n:
        return 0
    return math.comb(n, k)


def gcd(a: Number, b: Number) -> int:
    """Наибольший общий делитель."""
    return math.gcd(_as_int(a, "a"), _as_int(b, "b"))


def lcm(a: Number, b: Number) -> int:
    """Наименьшее общее кратное."""
    return math.lcm(_as_int(a, "a"), _as_int(b, "b"))


def is_prime(n: Number) -> bool:
    """Проверка на простоту."""
    value = _as_int(n, "n")
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def divisors(n: Number) -> List[int]:
    """Список положительных делителей числа."""
    value = _as_int(n, "n")
    if value == 0:
        raise ValueError("divisors of zero are undefined: every number divides zero")
    value = abs(value)
    result = set()
    for candidate in range(1, math.isqrt(value) + 1):
        if value % candidate == 0:
            result.add(candidate)
            result.add(value // candidate)
    return sorted(result)


def fibonacci(n: Number) -> int:
    """``n``-е число Фибоначчи (F(0) = 0, F(1) = 1)."""
    value = _as_int(n, "n")
    if value < 0:
        raise ValueError(
            f"fibonacci is undefined for negative numbers: n must be >= 0, got {value}"
        )
    previous, current = 0, 1
    for _ in range(value):
        previous, current = current, previous + current
    return previous


def is_even(n: Number) -> bool:
    """Чётное ли число."""
    return _as_int(n, "n") % 2 == 0


def is_odd(n: Number) -> bool:
    """Нечётное ли число."""
    return _as_int(n, "n") % 2 != 0


# ---------------------------------------------------------------------------
# Тригонометрия, логарифмы, показательные функции
# ---------------------------------------------------------------------------
def sin(value: Number) -> float:
    """Синус (радианы)."""
    return math.sin(float(_number(value, "value")))


def cos(value: Number) -> float:
    """Косинус (радианы)."""
    return math.cos(float(_number(value, "value")))


def tan(value: Number) -> float:
    """Тангенс (радианы)."""
    return math.tan(float(_number(value, "value")))


def asin(value: Number) -> float:
    """Арксинус."""
    value = _number(value, "value")
    if not -1.0 <= float(value) <= 1.0:
        raise ValueError(
            f"arcsin is undefined outside [-1, 1]: value must be in range, got {value!r}"
        )
    return math.asin(float(value))


def acos(value: Number) -> float:
    """Арккосинус."""
    value = _number(value, "value")
    if not -1.0 <= float(value) <= 1.0:
        raise ValueError(
            f"arccos is undefined outside [-1, 1]: value must be in range, got {value!r}"
        )
    return math.acos(float(value))


def atan(value: Number) -> float:
    """Арктангенс."""
    return math.atan(float(_number(value, "value")))


def atan2(y: Number, x: Number) -> float:
    """Арктангенс ``y / x`` с учётом квадранта."""
    y = _number(y, "y")
    x = _number(x, "x")
    if y == 0 and x == 0:
        raise ValueError("atan2 is undefined at the origin: y and x must not both be zero")
    return math.atan2(float(y), float(x))


def sinh(value: Number) -> float:
    """Гиперболический синус."""
    return math.sinh(float(_number(value, "value")))


def cosh(value: Number) -> float:
    """Гиперболический косинус."""
    return math.cosh(float(_number(value, "value")))


def tanh(value: Number) -> float:
    """Гиперболический тангенс."""
    return math.tanh(float(_number(value, "value")))


def radians(degrees_value: Number) -> float:
    """Перевод градусов в радианы."""
    return math.radians(float(_number(degrees_value, "degrees")))


def degrees(radians_value: Number) -> float:
    """Перевод радиан в градусы."""
    return math.degrees(float(_number(radians_value, "radians")))


def log(value: Number, base: Optional[Number] = None) -> float:
    """Логарифм по основанию ``base`` (по умолчанию натуральный)."""
    value = _number(value, "value")
    if value <= 0:
        raise ValueError(
            f"logarithm is undefined for non-positive numbers: value must be > 0, got {value!r}"
        )
    if base is None:
        return math.log(float(value))
    base = _number(base, "base")
    if base <= 0 or base == 1:
        raise ValueError(
            f"logarithm base must be positive and not equal to 1, got {base!r}"
        )
    return math.log(float(value), float(base))


def ln(value: Number) -> float:
    """Натуральный логарифм."""
    return log(value)


def log2(value: Number) -> float:
    """Логарифм по основанию 2."""
    return log(value, 2)


def log10(value: Number) -> float:
    """Логарифм по основанию 10."""
    return log(value, 10)


def exp(value: Number) -> float:
    """Экспонента ``e ** value``."""
    value = _number(value, "value")
    try:
        return math.exp(float(value))
    except OverflowError as exc:
        raise CalculatorError(f"exp is undefined (overflow) for {value!r}") from exc


# ---------------------------------------------------------------------------
# Геометрия
# ---------------------------------------------------------------------------
def circle_area(radius: Number) -> float:
    """Площадь круга."""
    radius = _number(radius, "radius")
    if radius < 0:
        raise ValueError(f"radius must not be negative, got {radius!r}")
    return PI * float(radius) ** 2


def circle_circumference(radius: Number) -> float:
    """Длина окружности."""
    radius = _number(radius, "radius")
    if radius < 0:
        raise ValueError(f"radius must not be negative, got {radius!r}")
    return 2.0 * PI * float(radius)


def rectangle_area(width: Number, height: Number) -> Number:
    """Площадь прямоугольника."""
    return _number(width, "width") * _number(height, "height")


def triangle_area(base: Number, height: Number) -> float:
    """Площадь треугольника."""
    return float(_number(base, "base")) * float(_number(height, "height")) / 2.0


def sphere_volume(radius: Number) -> float:
    """Объём шара."""
    radius = _number(radius, "radius")
    if radius < 0:
        raise ValueError(f"radius must not be negative, got {radius!r}")
    return 4.0 / 3.0 * PI * float(radius) ** 3


def cylinder_volume(radius: Number, height: Number) -> float:
    """Объём цилиндра."""
    return circle_area(radius) * float(_number(height, "height"))


def hypotenuse(a: Number, b: Number) -> float:
    """Гипотенуза по двум катетам."""
    return math.hypot(float(_number(a, "a")), float(_number(b, "b")))


def distance(x1: Number, y1: Number, x2: Number, y2: Number) -> float:
    """Расстояние между точками ``(x1, y1)`` и ``(x2, y2)``."""
    return math.hypot(
        float(_number(x2, "x2")) - float(_number(x1, "x1")),
        float(_number(y2, "y2")) - float(_number(y1, "y1")),
    )


# ---------------------------------------------------------------------------
# Безопасное вычисление выражений
# ---------------------------------------------------------------------------
_ALLOWED_OPERATORS: dict = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

_ALLOWED_FUNCTIONS: dict = {
    "abs": absolute,
    "add": add,
    "average": average,
    "combinations": combinations,
    "cos": cos,
    "degrees": degrees,
    "divide": divide,
    "exp": exp,
    "factorial": factorial,
    "gcd": gcd,
    "lcm": lcm,
    "ln": ln,
    "log": log,
    "log10": log10,
    "log2": log2,
    "max": maximum,
    "mean": average,
    "min": minimum,
    "multiply": multiply,
    "percentage": percentage,
    "permutations": permutations,
    "power": power,
    "radians": radians,
    "sin": sin,
    "sqrt": sqrt,
    "subtract": subtract,
    "tan": tan,
}

_ALLOWED_NAMES: dict = {"pi": PI, "e": E, "tau": TAU}


def _eval_node(node: ast.AST) -> Number:
    """Рекурсивно вычислить узел AST из белого списка."""
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise CalculatorError(f"unsupported constant in expression: {node.value!r}")
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](
            _eval_node(node.left), _eval_node(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_eval_node(node.operand))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        function = _ALLOWED_FUNCTIONS.get(node.func.id)
        if function is None:
            raise CalculatorError(f"function is not allowed in expressions: {node.func.id}")
        if node.keywords:
            raise CalculatorError("keyword arguments are not allowed in expressions")
        return function(*[_eval_node(arg) for arg in node.args])
    if isinstance(node, ast.Name) and node.id in _ALLOWED_NAMES:
        return _ALLOWED_NAMES[node.id]
    raise CalculatorError(f"unsupported syntax in expression: {type(node).__name__}")


def evaluate(expression: str) -> Number:
    """Безопасно вычислить арифметическое выражение, например ``"2 + 3 * 4"``."""
    if not isinstance(expression, str):
        raise TypeError(f"expression must be a string, got {type(expression).__name__}")
    text = expression.strip()
    if not text:
        raise ValueError("expression is empty: an empty string cannot be evaluated")
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError as exc:
        raise CalculatorError(f"invalid expression {expression!r}: {exc.msg}") from exc
    return _eval_node(tree)


# ---------------------------------------------------------------------------
# Класс-обёртка
# ---------------------------------------------------------------------------
class Calculator:
    """Объектно-ориентированная обёртка над функциями модуля."""

    PI = PI
    E = E
    TAU = TAU

    add = staticmethod(add)
    subtract = staticmethod(subtract)
    multiply = staticmethod(multiply)
    divide = staticmethod(divide)
    modulo = staticmethod(modulo)
    floor_divide = staticmethod(floor_divide)
    negate = staticmethod(negate)
    reciprocal = staticmethod(reciprocal)
    power = staticmethod(power)
    sqrt = staticmethod(sqrt)
    cbrt = staticmethod(cbrt)
    nth_root = staticmethod(nth_root)
    absolute = staticmethod(absolute)
    sign = staticmethod(sign)
    clamp = staticmethod(clamp)
    round = staticmethod(round_number)

    percentage = staticmethod(percentage)
    percentage_change = staticmethod(percentage_change)
    add_percentage = staticmethod(add_percentage)
    subtract_percentage = staticmethod(subtract_percentage)
    discount = staticmethod(discount)

    average = staticmethod(average)
    mean = staticmethod(average)
    median = staticmethod(median)
    mode = staticmethod(mode)
    variance = staticmethod(variance)
    stdev = staticmethod(stdev)
    minimum = staticmethod(minimum)
    maximum = staticmethod(maximum)

    factorial = staticmethod(factorial)
    double_factorial = staticmethod(double_factorial)
    permutations = staticmethod(permutations)
    combinations = staticmethod(combinations)
    gcd = staticmethod(gcd)
    lcm = staticmethod(lcm)
    is_prime = staticmethod(is_prime)
    divisors = staticmethod(divisors)
    fibonacci = staticmethod(fibonacci)
    is_even = staticmethod(is_even)
    is_odd = staticmethod(is_odd)

    sin = staticmethod(sin)
    cos = staticmethod(cos)
    tan = staticmethod(tan)
    log = staticmethod(log)
    ln = staticmethod(ln)
    log2 = staticmethod(log2)
    log10 = staticmethod(log10)
    exp = staticmethod(exp)
    radians = staticmethod(radians)
    degrees = staticmethod(degrees)

    circle_area = staticmethod(circle_area)
    circle_circumference = staticmethod(circle_circumference)
    rectangle_area = staticmethod(rectangle_area)
    triangle_area = staticmethod(triangle_area)
    sphere_volume = staticmethod(sphere_volume)
    cylinder_volume = staticmethod(cylinder_volume)
    hypotenuse = staticmethod(hypotenuse)
    distance = staticmethod(distance)

    evaluate = staticmethod(evaluate)

    def calculate(self, operation: str, *args: Any) -> Number:
        """Вызвать операцию по имени."""
        function: Optional[Callable[..., Any]] = getattr(self, str(operation), None)
        if function is None or not callable(function) or str(operation).startswith("_"):
            raise CalculatorError(f"unknown operation: {operation!r}")
        return function(*args)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="calculator", description="Калькулятор командной строки"
    )
    subparsers = parser.add_subparsers(dest="command")

    binary = [("add", add), ("sub", subtract), ("mul", multiply), ("div", divide),
              ("pow", power), ("mod", modulo)]
    for name, function in binary:
        sub = subparsers.add_parser(name, help=function.__doc__ or name)
        sub.add_argument("a", type=float)
        sub.add_argument("b", type=float)

    sub = subparsers.add_parser("sqrt", help="Квадратный корень")
    sub.add_argument("value", type=float)

    sub = subparsers.add_parser("percentage", help="Процент от числа")
    sub.add_argument("part", type=float)
    sub.add_argument("total", type=float)

    sub = subparsers.add_parser("average", help="Среднее арифметическое")
    sub.add_argument("values", type=float, nargs="+")

    sub = subparsers.add_parser("factorial", help="Факториал")
    sub.add_argument("n", type=int)

    sub = subparsers.add_parser("calc", help="Вычислить выражение")
    sub.add_argument("expression")

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Точка входа CLI. Возвращает код завершения."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    handlers: dict = {
        "add": lambda: add(args.a, args.b),
        "sub": lambda: subtract(args.a, args.b),
        "mul": lambda: multiply(args.a, args.b),
        "div": lambda: divide(args.a, args.b),
        "pow": lambda: power(args.a, args.b),
        "mod": lambda: modulo(args.a, args.b),
        "sqrt": lambda: sqrt(args.value),
        "percentage": lambda: percentage(args.part, args.total),
        "average": lambda: average(args.values),
        "factorial": lambda: factorial(args.n),
        "calc": lambda: evaluate(args.expression),
    }

    try:
        print(handlers[args.command]())
    except (CalculatorError, TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())