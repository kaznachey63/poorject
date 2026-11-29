# SPEC: Calculator Module

## Functions to implement in `calculator/calculator.py`

### `add(a, b) -> float`
- Складывает два числа.
- Поддерживает `int` и `float`.
- Возвращает `float` (или `int`, если результат целый — на усмотрение).
- **Edge cases:**
  - `NaN`, `inf`, `-inf` — вернуть как есть (стандарт IEEE 754).
  - Очень большие числа — без переполнения (Python `float` справится).

### `sub(a, b) -> float`
- Вычитает `b` из `a`.
- Те же требования к типам и edge cases, что и у `add`.

---

## Tests in `calculator/test_calculator.py` (pytest)

### Обычные случаи
| Функция | a | b | Ожидаемый результат |
|---------|---|---|---------------------|
| add | 2 | 3 | 5 |
| add | -1 | 1 | 0 |
| add | 1.5 | 2.5 | 4.0 |
| sub | 5 | 3 | 2 |
| sub | 0 | 5 | -5 |
| sub | 2.5 | 1.0 | 1.5 |

### Крайние случаи
| Функция | a | b | Ожидаемый результат |
|---------|---|---|---------------------|
| add | 0 | 0 | 0 |
| add | 1e308 | 1e308 | inf |
| add | float('nan') | 1 | nan |
| add | float('inf') | float('-inf') | nan |
| sub | 0 | 0 | 0 |
| sub | float('inf') | float('inf') | nan |
| sub | 1e-308 | 1e-308 | 0.0 (underflow к 0) |

### Дополнительно
- Проверить, что типы `int`/`float` не ломают логику.
- Использовать `pytest.approx` для сравнения float.
- Для `nan` проверять через `math.isnan(result)`.