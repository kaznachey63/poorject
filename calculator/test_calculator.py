"""Тесты для модуля calculator.calculator (pytest-стиль).

Запуск:
    pytest calculator/test_calculator.py
    # или без pytest:
    python calculator/test_calculator.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from calculator.calculator import add, subtract, multiply, divide  # noqa: E402


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0.1, 0.2) == 0.30000000000000004


def test_add_floats():
    assert abs(add(0.1, 0.2) - 0.3) < 1e-9


def test_subtract():
    assert subtract(5, 2) == 3
    assert subtract(0, 4) == -4
    assert subtract(-3, -3) == 0


def test_multiply():
    assert multiply(4, 3) == 12
    assert multiply(-2, 3) == -6
    assert multiply(0, 100) == 0


def test_multiply_by_one():
    assert multiply(7, 1) == 7


def test_divide():
    assert divide(10, 2) == 5
    assert divide(-9, 3) == -3
    assert abs(divide(1, 3) - 1 / 3) < 1e-12


def test_divide_by_zero():
    try:
        divide(1, 0)
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("ожидался ZeroDivisionError")


def _run_without_pytest():
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for test in tests:
        try:
            test()
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc!r}")
        else:
            print(f"ok   {test.__name__}")
    print(f"\n{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(_run_without_pytest())