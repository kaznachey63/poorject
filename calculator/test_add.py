#!/usr/bin/env python3
"""Quick test for the add function."""
import sys
sys.path.insert(0, 'calculator')
from calculator import add

# Test with integers
result1 = add(2, 3)
assert result1 == 5, f"Expected 5, got {result1}"
print(f"add(2, 3) = {result1} ✓")

# Test with floats
result2 = add(1.5, 2.5)
assert result2 == 4.0, f"Expected 4.0, got {result2}"
print(f"add(1.5, 2.5) = {result2} ✓")

# Test with mixed int/float
result3 = add(2, 3.5)
assert result3 == 5.5, f"Expected 5.5, got {result3}"
print(f"add(2, 3.5) = {result3} ✓")

# Test with negative numbers
result4 = add(-1, -1)
assert result4 == -2, f"Expected -2, got {result4}"
print(f"add(-1, -1) = {result4} ✓")

# Test with zero
result5 = add(0, 0)
assert result5 == 0, f"Expected 0, got {result5}"
print(f"add(0, 0) = {result5} ✓")

print("\nAll tests passed!")