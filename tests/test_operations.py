import pytest
from src.operations import add, subtract, multiply, divide, square_root, power

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(-1, -1) == -2

def test_subtract():
    assert subtract(3, 2) == 1
    assert subtract(2, 3) == -1
    assert subtract(0, 0) == 0

def test_multiply():
    """Test the multiply function."""
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0

def test_divide():
    """Test the divide function."""
    assert divide(6, 3) == 2
    assert divide(5, 2) == 2.5
    assert divide(-6, 2) == -3

def test_divide_by_zero():
    """Test that dividing by zero raises an exception."""
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

def test_square_root():
    """Test the square root function."""
    assert square_root(4) == 2
    assert square_root(9) == 3
    assert square_root(2) == pytest.approx(1.414, 0.001)

def test_square_root_negative():
    """Test that square root of negative number raises ValueError."""
    with pytest.raises(ValueError):
        square_root(-1)

def test_power():
    """Test the power function."""
    assert power(2, 3) == 8
    assert power(5, 2) == 25
    assert power(4, 0.5) == 2
