"""Простой калькулятор: add, subtract, multiply, divide."""

from __future__ import annotations

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Сложение."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Вычитание."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Умножение."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Деление. Деление на ноль вызывает ZeroDivisionError."""
    if b == 0:
        raise ZeroDivisionError("деление на ноль невозможно")
    return a / b


__all__ = ["add", "subtract", "multiply", "divide"]


if __name__ == "__main__":
    x, y = 12, 4
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")
    print(f"{x} / {y} = {divide(x, y)}")