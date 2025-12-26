"""Tests for the math module."""
import pytest

from Package.math import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
)

def test_add_numbers():
    """Test addition function."""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0.1, 0.2) == pytest.approx(0.3)

def test_subtract_numbers():
    """Test subtraction function."""
    assert subtract_numbers(5, 3) == 2
    assert subtract_numbers(1, 1) == 0
    assert subtract_numbers(-1, -1) == 0

def test_multiply_numbers():
    """Test multiplication function."""
    assert multiply_numbers(2, 3) == 6
    assert multiply_numbers(-2, 3) == -6
    assert multiply_numbers(0, 5) == 0

def test_divide_numbers():
    """Test division function."""
    assert divide_numbers(6, 2) == 3
    assert divide_numbers(-6, 2) == -3
    assert divide_numbers(5, 2) == 2.5

def test_divide_by_zero():
    """Test division by zero raises error."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide_numbers(1, 0)

# Test aliases
def test_aliases():
    """Test backward compatibility aliases."""
    from Package.math import addition, subtraction, multiplication, division
    
    assert addition(2, 3) == add_numbers(2, 3)
    assert subtraction(5, 3) == subtract_numbers(5, 3)
    assert multiplication(2, 3) == multiply_numbers(2, 3)
    assert division(6, 2) == divide_numbers(6, 2)
