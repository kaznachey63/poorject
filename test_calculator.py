"""Quick tests for calculator.py"""
import sys
sys.path.insert(0, "calculator")
from calculator import add, subtract, multiply, divide

# Test integers
assert add(2, 3) == 5, "add int failed"
assert subtract(5, 3) == 2, "subtract int failed"
assert multiply(2, 3) == 6, "multiply int failed"
assert divide(6, 3) == 2, "divide int failed"

# Test floats
assert add(2.5, 3.5) == 6.0, "add float failed"
assert subtract(5.5, 2.5) == 3.0, "subtract float failed"
assert multiply(2.5, 3.5) == 8.75, "multiply float failed"
assert divide(6.0, 3.0) == 2.0, "divide float failed"

# Test division by zero
try:
    divide(1, 0)
    assert False, "should have raised ZeroDivisionError"
except ZeroDivisionError:
    pass  # expected

print("All tests passed!")