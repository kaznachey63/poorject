"""Pytest tests for calculator module."""

import math
import pytest
from calculator.calculator import add, sub


# --- Обычные случаи ---

def test_add_integers():
    assert add(2, 3) == 5


def test_add_negative_and_positive():
    assert add(-1, 1) == 0


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_sub_integers():
    assert sub(5, 3) == 2


def test_sub_zero_minus_positive():
    assert sub(0, 5) == -5


def test_sub_floats():
    assert sub(2.5, 1.0) == 1.5


# --- Крайние случаи ---

def test_add_zero_zero():
    assert add(0, 0) == 0


def test_add_large_numbers_overflow():
    result = add(1e308, 1e308)
    assert result == float('inf')


def test_add_nan():
    result = add(float('nan'), 1)
    assert math.isnan(result)


def test_add_inf_minus_inf():
    result = add(float('inf'), float('-inf'))
    assert math.isnan(result)


def test_sub_zero_zero():
    assert sub(0, 0) == 0


def test_sub_inf_minus_inf():
    result = sub(float('inf'), float('inf'))
    assert math.isnan(result)


def test_sub_underflow_to_zero():
    result = sub(1e-308, 1e-308)
    # underflow к 0.0
    assert result == 0.0


# --- Дополнительные проверки типов ---

def test_add_int_float_mix():
    result = add(2, 3.0)
    assert result == 5.0


def test_sub_int_float_mix():
    result = sub(5.0, 3)
    assert result == 2.0


def test_add_returns_int_when_whole():
    # В Python int + int = int
    result = add(2, 3)
    assert isinstance(result, int)
    assert result == 5


def test_sub_returns_int_when_whole():
    result = sub(5, 3)
    assert isinstance(result, int)
    assert result == 2