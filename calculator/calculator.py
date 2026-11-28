"""Простой калькулятор с базовыми арифметическими операциями."""

from __future__ import annotations

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Возвращает сумму a и b."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Возвращает разность a - b."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Возвращает произведение a * b."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Возвращает частное a / b.

    Raises:
        ZeroDivisionError: если b == 0.
    """
    if b == 0:
        raise ZeroDivisionError("деление на ноль невозможно")
    return a / b


if __name__ == "__main__":
    print("add(2, 3)      =", add(2, 3))
    print("subtract(5, 2) =", subtract(5, 2))
    print("multiply(4, 3) =", multiply(4, 3))
    print("divide(10, 2)  =", divide(10, 2))