import sys
sys.path.insert(0, 'calculator')
from calculator import multiply

# Test with integers
result_int = multiply(3, 5)
assert result_int == 15, f"Expected 15, got {result_int}"
print(f"multiply(3, 5) = {result_int} ✓")

# Test with floats
result_float = multiply(2.5, 4.0)
assert result_float == 10.0, f"Expected 10.0, got {result_float}"
print(f"multiply(2.5, 4.0) = {result_float} ✓")

# Test with negative numbers
result_neg = multiply(-3, 5)
assert result_neg == -15, f"Expected -15, got {result_neg}"
print(f"multiply(-3, 5) = {result_neg} ✓")

# Test with zero
result_zero = multiply(0, 100)
assert result_zero == 0, f"Expected 0, got {result_zero}"
print(f"multiply(0, 100) = {result_zero} ✓")

# Test with float and int mix
result_mix = multiply(3.5, 2)
assert result_mix == 7.0, f"Expected 7.0, got {result_mix}"
print(f"multiply(3.5, 2) = {result_mix} ✓")

print("\nAll tests passed!")