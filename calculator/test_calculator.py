import pytest
from calculator import add, sub

@pytest.mark.parametrize(
    "a,b,expected",
    [
        (1, 2, 3),                # simple positives
        (0, 0, 0),                # zeros
        (-5, -7, -12),            # both negatives
        (10, -3, 7),              # mixed signs
        (12345678901234567890, 1, 12345678901234567891),  # large int
        (3.5, 2.2, 5.7),          # floats
        (1, 2.5, 3.5),            # int + float
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize(
    "a,b,expected",
    [
        (5, 3, 2),                # simple positives
        (0, 0, 0),                # zeros
        (-5, -7, 2),              # both negatives
        (10, -3, 13),             # mixed signs
        (12345678901234567890, 1, 12345678901234567889),  # large int
        (5.5, 2.2, 3.3),          # floats
        (1, 2.5, -1.5),           # int - float
    ]
)
def test_sub(a, b, expected):
    assert sub(a, b) == expected

@pytest.mark.parametrize(
    "func,a,b",
    [
        (add, "a", 1),
        (add, 1, "b"),
        (sub, None, 2),
        (sub, 2, None),
        (add, [1], 2),
        (sub, 2, {"x": 1}),
    ]
)
def test_invalid_types(func, a, b):
    with pytest.raises(TypeError):
        func(a, b)
